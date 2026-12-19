from Modules.basicOutputs import handle_unknow_device
from Modules.domoTools import lastSeenUpdate
from Modules.errorCodes import DisplayStatusCode
from Modules.tools import (DeviceExist, loggingMessages, timeStamped,
                           zigpy_plugin_sanity_check)
from Modules.associated_devices import (notify_associated_devices_no_list,
                                        notify_associated_devices_scan)
from Modules.zb_tables_management import store_NwkAddr_Associated_Devices
from Z4D_decoders.z4d_decoder_helpers import \
    Network_Address_response_request_next_index


def Decode8040(self, Devices, MsgData, MsgLQI):
    self.log.logging('Input', 'Debug', 'Decode8040 - payload %s' % MsgData, MsgData[20:24])
    MsgSequenceNumber = MsgData[:2]
    MsgDataStatus = MsgData[2:4]
    MsgIEEE = MsgData[4:20]
    self.log.logging('Input', 'Debug', 'Decode8040 - Reception of Network Address response %s with status %s' % (MsgIEEE, MsgDataStatus), MsgData[20:24])
    if MsgDataStatus != '00':
        # An answer, not a silence: INV_REQUESTTYPE is what a stack with no
        # support for the extended response replies. An Associated Devices
        # collection waiting on this node has to hear it, or it waits out the
        # node's whole budget and files it as a timeout. Nothing else changes --
        # the frame still carries no data for the rest of this decoder.
        notify_associated_devices_no_list(self, MsgIEEE, 'ZDP status %s' % MsgDataStatus)
        return
    MsgShortAddress = MsgData[20:24]
    extendedResponse = False
    
    if len(MsgData) > 26:
        extendedResponse = True
        MsgNumAssocDevices = int(MsgData[24:26], 16)
        MsgStartIndex = int(MsgData[26:28], 16)
        MsgDeviceList = MsgData[28:]
        
    self.log.logging('Input', 'Debug', 'Network Address response, [%s] Status: %s Ieee: %s NwkId: %s' % (MsgSequenceNumber, DisplayStatusCode(MsgDataStatus), MsgIEEE, MsgShortAddress), MsgShortAddress)

    if not extendedResponse:
        # A single device response: the address and nothing after it. Same
        # reason as the status check above -- the node answered, it just has no
        # list to give, and a collection waiting on it must not call that a
        # timeout.
        notify_associated_devices_no_list(self, MsgIEEE, 'no associated device list', nwkid=MsgShortAddress)

    if extendedResponse:
        self.log.logging('Input', 'Debug', '                        , Nb Associated Devices: %s Idx: %s Device List: %s' % (MsgNumAssocDevices, MsgStartIndex, MsgDeviceList), MsgShortAddress)

        # An Associated Devices collection, if one is running, is fed every page
        # as it arrives -- including the pages of a node whose record the checks
        # below will not match, which is why this sits ahead of them.
        notify_associated_devices_scan(self, MsgShortAddress, MsgNumAssocDevices, MsgStartIndex, MsgDeviceList)

        if MsgStartIndex + len(MsgDeviceList) // 4 != MsgNumAssocDevices:
            self.log.logging('Input', 'Debug', 'Decode 8040 - Receive an IEEE: %s with a NwkId: %s but would need to continue to get all associated devices' % (MsgIEEE, MsgShortAddress), MsgShortAddress)
            Network_Address_response_request_next_index(self, MsgShortAddress, MsgIEEE, MsgStartIndex, len(MsgDeviceList) // 4)

    if MsgShortAddress in self.ListOfDevices and 'IEEE' in self.ListOfDevices[MsgShortAddress] and (self.ListOfDevices[MsgShortAddress]['IEEE'] == MsgIEEE):
        self.log.logging('Input', 'Debug', 'Decode 8041 - Receive an IEEE: %s with a NwkId: %s' % (MsgIEEE, MsgShortAddress), MsgShortAddress)

        if extendedResponse:
            store_NwkAddr_Associated_Devices(self, MsgShortAddress, MsgStartIndex, MsgDeviceList)

        timeStamped(self, MsgShortAddress, 32833)
        loggingMessages(self, '8040', MsgShortAddress, MsgIEEE, MsgLQI, MsgSequenceNumber)
        lastSeenUpdate(self, Devices, NwkId=MsgShortAddress)
        return

    if MsgIEEE in self.IEEE2NWK:
        self.log.logging('Input', 'Log', 'Decode 8040 - Receive an IEEE: %s with a NwkId: %s, will try to reconnect' % (MsgIEEE, MsgShortAddress), MsgShortAddress)

        if not DeviceExist(self, Devices, MsgShortAddress, MsgIEEE):

            if not zigpy_plugin_sanity_check(self, MsgShortAddress):
                handle_unknow_device(self, MsgShortAddress)
            self.log.logging('Input', 'Debug', 'Decode 8040 - Not able to reconnect (unknown device)', MsgShortAddress)
            return

        if extendedResponse:
            store_NwkAddr_Associated_Devices(self, MsgShortAddress, MsgStartIndex, MsgDeviceList)

        timeStamped(self, MsgShortAddress, 32833)
        loggingMessages(self, '8040', MsgShortAddress, MsgIEEE, MsgLQI, MsgSequenceNumber)
        lastSeenUpdate(self, Devices, NwkId=MsgShortAddress)

    self.log.logging('Input', 'Error', 'Decode 8040 - Receive an IEEE: %s with a NwkId: %s, seems not known by the plugin' % (MsgIEEE, MsgShortAddress), MsgShortAddress)