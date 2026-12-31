import time

from Modules.basicInputs import read_attribute_response
from Modules.basicOutputs import handle_unknow_device
from Modules.domoTools import lastSeenUpdate
from Modules.keepAlive import keep_alive_read_attribute_request
from Modules.livolo import livolo_read_attribute_request
from Modules.schneider_wiser import wiser_read_attribute_request
from Modules.tools import (timeStamped, updLQI, updSQN,
                           zigpy_plugin_sanity_check)
from Modules.schneider_wiser import schneider_multiple_read_attribute_request
from Modules.timeServer import timeserver_multiple_read_attribute_request



def Decode0100(self, Devices, MsgData, MsgLQI):
    """
    Decodes the 0100 message data and performs necessary actions based on the message content.

    Parameters:
    - Devices: A dictionary of devices.
    - MsgData: The message data to be decoded.
    - MsgLQI: The link quality indicator of the message.
    """

    # Extract message components
    MsgSqn = MsgData[:2]
    MsgSrcAddr = MsgData[2:6]
    MsgSrcEp = MsgData[6:8]
    MsgDstEp = MsgData[8:10]

    # Update LQI and timestamp for the source address
    updLQI(self, MsgSrcAddr, MsgLQI)
    timeStamped(self, MsgSrcAddr, 256)
    lastSeenUpdate(self, Devices, NwkId=MsgSrcAddr)

    # Check if the source address is in the list of devices
    if MsgSrcAddr not in self.ListOfDevices:
        if not zigpy_plugin_sanity_check(self, MsgSrcAddr):
            handle_unknow_device(self, MsgSrcAddr)
        return

    model_name = self.ListOfDevices[MsgSrcAddr].get('Model', '')
    manufacturer_name = self.ListOfDevices[MsgSrcAddr].get('Manufacturer Name', '')
    # Handle Livolo specific devices
    if (model_name == 'TI0001') or (manufacturer_name == 'LIVOLO'):
        self.log.logging('Input', 'Debug', 'Decode0100 - (Livolo) Read Attribute Request %s/%s Data %s' % (MsgSrcAddr, MsgSrcEp, MsgData), MsgSrcAddr)
        livolo_read_attribute_request(self, Devices, MsgSrcAddr, MsgSrcEp, MsgData[30:32])
        return

    # Extract additional message components
    MsgClusterId = MsgData[10:14]
    MsgDirection = MsgData[14:16]
    MsgManufSpec = MsgData[16:18]
    MsgManufCode = MsgData[18:22]
    nbAttribute = MsgData[22:24]

    # Log the decoded message details
    self.log.logging('Input', 'Debug', 'Decode0100 - Mode: %s NwkId: %s SrcEP: %s DstEp: %s ClusterId: %s Direction: %s ManufSpec: %s ManufCode: %s nbAttribute: %s' %
                     (MsgSqn, MsgSrcAddr, MsgSrcEp, MsgDstEp, MsgClusterId, MsgDirection, MsgManufSpec, MsgManufCode, nbAttribute), MsgSrcAddr)

    # Update sequence number for the source address
    updSQN(self, MsgSrcAddr, MsgSqn)

    # Retrieve manufacturer details
    manuf = self.ListOfDevices[MsgSrcAddr].get('Manufacturer', '')
    manuf_name = self.ListOfDevices[MsgSrcAddr].get('Manufacturer Name', '')

    if MsgClusterId == '0201' and (manuf == '105e' or manuf_name in ('Schneider', 'Schneider Electric')) and int(nbAttribute) > 1:
        self.log.logging(['Input', 'Schneider'], 'Debug', 'Decode0100 - specific ---- schneider_multiple_read_attribute_request', MsgSrcAddr)
        schneider_multiple_read_attribute_request(self, Devices, MsgSrcAddr, MsgSrcEp, MsgDstEp, MsgSqn, MsgClusterId, MsgManufSpec, MsgManufCode, MsgData[24:], nbAttribute)  
        return
    
    if MsgClusterId == '000a':
        self.log.logging(['Input', 'TimeServer'], 'Debug', 'Decode0100 - Time Server Cluster %s/%s nbAttribute: %s' % (MsgSrcAddr, MsgSrcEp, nbAttribute), MsgSrcAddr)
        timeserver_multiple_read_attribute_request(self, Devices, MsgSrcAddr, MsgSrcEp, MsgDstEp, MsgSqn, MsgClusterId, MsgManufSpec, MsgManufCode, MsgData[24:], nbAttribute)  
        return

    if MsgClusterId == '0025':
        self.log.logging(['Input', 'KeepAlive'], 'Debug', 'Decode0100 - Keep-Alive Cluster %s/%s model: %s Sqn: %s ManufSpec: %s ManufCode: %s attributes: %s' % (
            MsgSrcAddr, MsgSrcEp, model_name, MsgSqn, MsgManufSpec, MsgManufCode, MsgData[24:]), MsgSrcAddr)

    if MsgClusterId == '0025' and MsgManufSpec == '00':
        keep_alive_read_attribute_request(self, MsgSrcAddr, MsgSrcEp, MsgSqn, MsgClusterId, MsgData[24:])
        return

    # Iterate over attributes in the message data
    for idx in range(24, len(MsgData), 4):
        Attribute = MsgData[idx:idx + 4]

        # Handle different cluster IDs and attributes
        if MsgClusterId == '0201' and (manuf == '105e' or manuf_name in ('Schneider', 'Schneider Electric')):
            wiser_read_attribute_request(self, Devices, MsgSrcAddr, MsgSrcEp, MsgSqn, MsgClusterId, Attribute)
            self.log.logging('Schneider', 'Debug', 'Decode0100 - Sqn: %s NwkId: %s SrcEP: %s DstEp: %s ClusterId: %s Direction: %s ManufSpec: %s ManufCode: %s nbAttribute: %s' %
                             (MsgSqn, MsgSrcAddr, MsgSrcEp, MsgDstEp, MsgClusterId, MsgDirection, MsgManufSpec, MsgManufCode, nbAttribute), MsgSrcAddr)

        # Identify Legrand from the request itself first: the manufacturer code is in the
        # frame, while 'Manufacturer Name' is read from Basic attribute 0004 and may not
        # be stored yet. A remote asking for its operating time seconds after joining,
        # before attribute 0004 came back, used to fall through to the default branch and
        # get no answer at all. 'Manufacturer' carries the code and 'Manufacturer Name'
        # the name, as the Schneider branches above do.
        elif MsgClusterId == '0000' and Attribute == 'f000' and (MsgManufCode == '1021' or manuf == '1021' or manuf_name == 'Legrand'):
            self.log.logging('Legrand', 'Debug', 'Decode0100 - Sqn: %s NwkId: %s SrcEP: %s DstEp: %s ClusterId: %s Direction: %s ManufSpec: %s ManufCode: %s nbAttribute: %s' %
                             (MsgSqn, MsgSrcAddr, MsgSrcEp, MsgDstEp, MsgClusterId, MsgDirection, MsgManufSpec, MsgManufCode, nbAttribute), MsgSrcAddr)
            if self.pluginconf.pluginConf['LegrandCompatibilityMode']:
                operation_time = int(time.time() - self.statistics._start)
                self.log.logging('Legrand', 'Debug', '------> Operation time: %s' % operation_time, MsgSrcAddr)
                read_attribute_response(self, MsgSrcAddr, MsgSrcEp, MsgSqn, MsgClusterId, '00', '23', Attribute, '%08x' % operation_time, manuf_code=MsgManufCode)

        elif MsgClusterId == '0000' and Attribute == '0000':
            read_attribute_response(self, MsgSrcAddr, MsgSrcEp, MsgSqn, MsgClusterId, '00', '20', Attribute, '%02x' % 3, manuf_code=MsgManufCode)

        else:
            self.log.logging('Input', 'Log', 'Decode0100 - Read Attribute Request %s/%s Cluster %s Attribute %s' %
                             (MsgSrcAddr, MsgSrcEp, MsgClusterId, Attribute), MsgSrcAddr)
