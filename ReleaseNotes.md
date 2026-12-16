# Release Notes

Please use the Wiki <https://zigbeefordomoticz.github.io/wiki/en-eng/> and feel free to contribute.
And if you have any questions, problem please use first the Domoticz forum.

- French channel : <https://easydomoticz.com/forum/viewtopic.php?f=8&t=7099>
- English channel : <https://www.domoticz.com/forum/viewtopic.php?f=28&t=24789>

If you want to contribue , please let us know , we are looking for help in various areas:

- certifying new ZigBee devices
- improving the plugin
- increasing the level of documentation for end user
- improving the plugin WebUI

Release Numbering

- Odd numbers --> Stable/9.1 (stable branch)
- Even numbers  --> Beta/9.2 (dev branch)

## December 2026 - stable9 9.1.012 (2026.18)

Pull requests in this release: #2380, #2381, #2382, #2383, #2384, #2386, #2387, #2388, #2390, #2391, #2392, #2393, #2394, #2395, #2396, #2397, #2398, #2399, #2400, #2401, #2402

Contributors: @pipiche38 (24 commits); field reports from @GMLinky (#2389), @Skyteam01800 (z4d-certified-devices#201, #2380) and manjh (Domoticz forum, Innr SP 240, #2398)

**Upgrade from the WebUI: Admin › Plugin › Upgrade, then Restart.** The zigpy radio libraries change in this release (#2399). With a `git pull` alone the Python modules stay at their old version, and the plugin does not start.

- [Feature] - WebUI: System / Light / Dark theme, chosen in the header and kept per browser; every screen, the tables, the charts and the mesh graph follow it (#2384, UI #443, #459)
- [Feature] - WebUI: the shipped WebUI is refreshed up to Domoticz-Zigbee-UI `beta` `44c7f9a` (#2384): Angular 22 (UI #455), auto-refresh toggle in the header (UI #460), *Firmware* line in the device details (UI #488), old addresses with their own colour in the mesh graph (UI #489, with #2397), readable JSON viewer colours (UI #468), *Remove device* only for a device without widgets (UI #467), the menu bar pairing switch no longer closes a newer pairing (UI #490)
- [Feature] - Green Power on Z-Stack (ZNP): the coordinator joins the Green Power group `0x0B84` at startup, so the presses of a Green Power device relayed by a proxy router reach the plugin (#2388); the Green Power settings, debug category and pairing page are offered on Z-Stack too (#2402). A router with a Green Power proxy is needed
- [Feature] - Sonoff TP-WGZBA: device Params for the relay and the dry contact (normally open / normally closed), temperature calibration, radar on/off and radar sensitivity (#2381)
- [Feature] - Topology scan: an address that only a routing table names carries `routes_only`; broadcast and reserved addresses (`fffe`) are no longer nodes (#2397)
- [Issue] - Pairing: devices that join through one chosen router are listed in Admin › Provisioning (#2400); a known device that left and is paired again is listed too (#2401)
- [Issue] - ZLinky: a provisioned ZLinky keeps its Linky-mode model, `Param` and TIC data when it reports `ZLinky_TIC` (#2386); each scheduled read has its own guard, so the daily read of the meter address and subscribed power runs (#2387)
- [Issue] - Chameleon MWA1-TIC: TIC mode shown in standard mode, labels renamed by the certified configuration no longer listed (#2393); attributes stored empty are read again, unsupported ones no longer read every 5 minutes (#2394)
- [Issue] - zigpy: UTCTime (`0xE2`) attribute values are no longer byte-reversed, read or written (#2392)
- [Issue] - Basic cluster: a device of another brand whose IEEE prefix is in the Tuya list (Innr SP 240, for example) also gets the attributes of its certified configuration, firmware version included (#2398)
- [Issue] - Plugin upgrade: a failed upgrade from the WebUI is one Error `UPG0001` with the lines that explain it, not one Error per output line (#2383)
- [Issue] - Plugin log: the file is opened again when it was removed by hand (#2396); the Tools screen no longer raises a traceback when it is missing (#2395)
- [Issue] - Thermostats: the `ThermoMode` widget shows the mode the device reports; Heat was shown as Cool, Cool as Auto, and Auto never updated the widget (#2380)
- [Issue] - domoMaj: cluster types are matched by token, not by substring (#2390, issue #2389); the Error "value is not provided in str" names the attribute, with the codes `DMAJ0001` / `DMAJ0002` (#2391)
- [Technical] - Bump zigpy 2.4.1 → 2.5.2, bellows 1.2.1 → 1.3.0, zigpy-znp 1.1.1 → 1.1.2, zigpy-deconz 1.1.1 → 1.1.2 (#2399). Z-Stack builds from 20230507: child aging is on. EZSP v8 and later: `EzspAllowUnsecuredRejoins` no longer changes anything, its policy is the library default
- [Technical] - WebServer: the lazy chunks of the esbuild WebUI are cached as immutable (#2382); `WEBUI_CSP` follows the new `index.html`, still Report-Only (#2384)

## December 2026 - stable9 9.1.011 (2026.17)

Pull requests in this release: #2268, #2269, #2270, #2271, #2272, #2273, #2274, #2275, #2276, #2277, #2278, #2279, #2281, #2282, #2283, #2284, #2285, #2286, #2287, #2288, #2291, #2292, #2293, #2294, #2295, #2296, #2297, #2298, #2299, #2300, #2301, #2302, #2303, #2304, #2305, #2306, #2307, #2308, #2309, #2310, #2311, #2312, #2314, #2315, #2316, #2317, #2318, #2319, #2320, #2321, #2322, #2323, #2339, #2340, #2341, #2342, #2343, #2344, #2345, #2346, #2347, #2348, #2350, #2352, #2353, #2354, #2355, #2358, #2359, #2360, #2361, #2362, #2363, #2366, #2367, #2368, #2369, #2370, #2372, #2374, #2375, #2376, #2377, #2378

Contributors: @pipiche38 (122 commits), @jmuchemb (1 commit, #2301); field reports from @Bartras (#2357) and @GMLinky (#2371)

- [Feature] - Reporting: *Send reporting again* sends the reporting configuration to battery devices too (#2305); new REST command `cfgrpt-read/<nwkid>` reads how a device really reports (#2306); a reporting configuration saved from the WebUI keeps the manufacturer code of its attributes (#2307)
- [Feature] - Sonoff: new device Param `SONOFF_HUMI_CALIBRATION` (`fc11/0x2004`) (#2369); BASIC-ZB1GSP overload protection settings: current, voltage and power limits, each with an on/off flag (#2374)
- [Feature] - Eurotronic Spirit (SPZB0001): the setpoint is written to the standard Occupied Heating Setpoint `0x0012`; device Param `EurotronicSetpointAttribute` = `4003` keeps the previous manufacturer write (#2279)
- [Feature] - Keep-Alive cluster (0x0025): the reads devices do on the coordinator are answered, APS encrypted; new debug flag `KeepAlive` (#2342)
- [Feature] - Aberrant values: a streak of out-of-range temperatures is reported once, an Error `ERRV0001` the first time for a device, then a Warning, with the device named; new device Param `eraticTempRange` (`[min, max]`) (#2378)
- [Feature] - Stack restart: the state of the devices is read once the Zigbee stack is back (#2322); a Warning names each command lost while the stack restarted (#2341)
- [Feature] - `enableZclDuplicatecheck` (off by default) filters the copies of a ZCL frame and still sends their Default Response (#2343)
- [Feature] - `GET /zdevice-raw` serves the ZDeviceID / ProfileID a device configuration declares, as `DeviceConfIdentity` (#2268)
- [Feature] - WebServer: each WebUI file is compressed once and kept in memory (#2310); `listen()` backlog raised from 5 to `SOMAXCONN` (#2375); the TLS handshake runs on the client thread with a timeout, so a client that never completes it no longer blocks the WebUI (#2376)
- [Feature] - Domoticz custom menu: the *Zigbee* entry opens a working WebUI address (port only, `/z4d/` behind a reverse proxy, `https://` when the WebUI has a certificate) (#2285); `z4d.caddyfile` example updated to the current WebUI paths, with a login on every path (#2286)
- [Feature] - WebUI: the shipped WebUI is refreshed up to Domoticz-Zigbee-UI `beta` `5847e6b` (#2288): configured ZDeviceID in Mesh and device details (UI #388), Binding / Reporting *Save* and *Read reporting* (UI #396–#398), consistent status on every page (UI #399), key figures and filters on Management, Settings and Tools (UI #401, #410, #412), Command and Binding / Reporting moved to Admin (UI #411), copy buttons over plain HTTP (UI #413), Wi-Fi channels on the interference and coordinator pages (UI #415–#417), status bar no longer covering the page (UI #418), no third-party logos (UI #419), new ZLinky / TICMeter / Chameleon views (UI #428, #429, #432, #433), CASA.ia IR codes (UI #430), Tools › Errors *Pairing open* (UI #434), translations and fixes (UI #390, #395, #400, #402–#405, #414, #424, #431)
- [Issue] - Stopping the plugin during a manual topology or interference scan no longer hangs `onStop` (SIGABRT by systemd) (#2269)
- [Issue] - Recreate widgets: carried out again from the WebUI and by `change-model`, accepted and dropped since 9.1.007 (#2311); a widget bound to another endpoint is never reused (#2283); widgets only on the endpoints that had some at the pairing (#2321)
- [Issue] - Green Power: a device type given on the WebUI creates its widgets (#2312); *Recreate widgets* works for Green Power devices (#2320)
- [Issue] - Device removal: deCONZ `remove_ieee` hands the removal to zigpy (#2296); removing a router leaves its children on the network (#2297); WebUI *Remove device* asks the device to leave, refused while it has widgets (#2298); `DELETE /zdevice` dropped (#2295)
- [Issue] - Pairing: a device whose Model Name arrives before its Manufacturer Name gets its variant configuration, e.g. TS011F-din (#2358, issue #2357); the requests queued for a device being paired are no longer dropped after one failed send (#2346)
- [Issue] - IAS: `Decode8046` acts on responses to our own `0x0500` requests only, on every endpoint (#2340, issue #2328); an endpoint is enrolled when the device reports ZoneState `0x01` (#2348)
- [Issue] - Node Descriptor Response for the coordinator sent in Zigbee field order, with the coordinator's own manufacturer code (#2350, issue #2349)
- [Issue] - Configure reporting: Extended Color Lights (`010d`) match the default reporting table whatever the case (#2339, issue #2335)
- [Issue] - Main powered devices: an announced end device stays an End Device (#2273); `mainPoweredDevice()` no longer rewrites the device record (#2274)
- [Issue] - zigpy: a frame whose source is an IEEE address reaches the plugin with the NWK address (#2282); `zigpy_request` returns `Status.FAILURE` without an application instead of raising (#2362, issue #2325); the Write Attributes Response status is the real one (#2281)
- [Issue] - Coordinator link: one Error per outage, not one per pending request (#2314); the Error says which recovery starts (#2319); an unexpected connection error starts the recovery too (#2323); a missing coordinator port is one Error per start attempt, with no backup (#2359, issue #2327)
- [Issue] - OTA: one firmware file per hardware version range, the device gets the highest that fits (#2360, issue #2334 items 1, 2, 4); only the firmware still to download is listed online (#2304); `OTAUpgrade` keys stored as strings, so the JSON export no longer fails (#2372, issue #2371)
- [Issue] - Eurotronic Spirit (SPZB0001): `0x4003` reports no longer crash on a raw `0x0012` value (#2278)
- [Issue] - Tuya TS0601: `SamplingInterval` limited to a multiple of 5 between 5 and 1200 s (#2299), and sent again until the sensor reports it (#2300)
- [Issue] - Sonoff: negative and decimal `SONOFF_TEMP_CALIBRATION` offsets reach the device (#2368); comfort humidity min/max attribute ids no longer swapped (#2370); `fc11/0x0010` fault code read as uint32 (#2377)
- [Issue] - API base url with a path (Domoticz `-webroot`) (#2301); extra spaces and slashes ignored (#2302)
- [Issue] - Error history: plugin version kept and 7 days retention applied (#2292); the device of an error recorded again (#2293); eight Error logs no longer copy the device database or a whole entry (#2294)
- [Issue] - Logs: the logging thread survives a line it cannot process (#2291); the network key is masked (#2317); no warning for the coordinator in zigpy's device table (#2318); "Controller not ready" is a Warning (#2303); Default Responses no longer reported as "not processed" (#2277); a repeated Leave indication is handled once (#2363); a DNS failure during an Internet outage is a Log line, not two Errors (#2366); the unknown destination Error names the device and request (#2315); requests dropped while a device is not reachable are logged (#2347)
- [Issue] - Plugin upgrade: no `git pull` outside a git checkout (#2270); a failed `git pull` is reported (#2308); `git pull --prune` (#2309)
- [Issue] - WebServer: the widget index is no longer read while it is rebuilt (`KeyError` on `zgroup-list-available-device`) (#2275); `change-model` needs both `NWKID` and `Model` (#2287)
- [Issue] - ZLinky: the contract type is sent in standard TIC mode (#2367); Chameleon: the TIC summary is read under the MWA1-TIC key names (#2354); TICMeter: `UpTime` sent as a string (#2355)
- [Technical] - REST request bodies parsed as JSON objects instead of `eval()` (#2284)
- [Technical] - zigpy send: the retry loop, which never retried, removed (#2316)
- [Technical] - Plugin identity names the git branch on a non-stable checkout (#2361)
- [Technical] - Plugin analytics: network size `Empty` (#2271); visit-scope dimensions 18–22 (#2272) and 23–26 (#2344); hardware platform `Container` / `No device tree` (#2345)
- [Technical] - OTA Image Notify frame control comment fixed (#2276)
- [Technical] - CI: actions bumped, read-only token, security scan on workflow changes (#2353); stale workflow exemptions (#2352)

## November 2026 - stable9 9.1.010 (2026.16)

Pull requests in this release: #2154, #2218, #2220, #2221, #2222, #2223, #2224, #2225, #2226, #2227, #2228, #2229, #2230, #2231, #2232, #2233, #2234, #2237, #2238, #2239, #2240, #2241, #2242, #2243, #2244, #2245, #2247, #2248, #2249, #2250, #2251, #2252, #2253, #2254, #2255, #2256, #2257, #2258, #2259, #2260, #2261, #2262, #2263, #2265, #2266

Contributors: @pipiche38 (86 commits)

- [Feature] - Green Power with zigpy (EZSP, deCONZ): Green Power devices are commissioned by zigpy while `GreenPowerEnable` (Available services → Features, off by default, #2266) is set and the network is open, their frames go to zigpy only, the commissioned devices are kept in a `GreenPowerDevices` store and restored into zigpy at startup, and they get On/Off switch widgets from their certified JSON or a built-in fallback; a device goes with its last widget (#2154)
- [Feature] - Green Power in the WebUI: devices in Provisioning and in the raw data (#2231); pairing feed for Admin › Provisioning, `GET /zgp-pairing` (#2233); the device type is picked before pairing, from `Conf/ZGPmodel/` (#2234), with a 4-button switch type whose commands are keyed on their payload (#2253) and 3-switch and single-rocker types for the same switches (#2257); set the type of, or remove, a Green Power device without widgets, `/zgp-device` (#2255)
- [Feature] - Green Power: no Green Power setting, debug category or page on a ZNP coordinator, which cannot receive Green Power frames (zigpy/zigpy#1955); `GET /plugin` gives `GreenPowerSupported` (#2238)
- [Feature] - Native Zigbee scenes (cluster 0x0005, issue #2194), behind `enableNativeScenes` (off by default, restart needed): ZCL layer and `Scene` debug category (#2221); scene management with a `Z4D_Scenes` store, group scan, chosen scene ID, captured member state (#2222); REST API `/scenes…` (#2223); a Domoticz Selector Switch on unit 2 of the group recalls the scenes and goes back to Off when the devices leave the scene (#2226); scenes per device against its table size, and a scene comment (#2227); a scene on part of its group (#2228); window coverings in scenes (#2230)
- [Feature] - Group Management: a new group can ask for its group id, `requestedGroupId` (#2225); `/plugin-health` tells a Group Management still starting (`GroupStatus: "Starting"`) from one not enabled (#2229)
- [Feature] - ZLinky: support the EDF Zen Fixe "H PLEINE-CREUSE" option tarifaire (easydomoticz t=14468) (#2232)
- [Feature] - Settings: presentation metadata for the redesigned WebUI Settings page (`Group`, `Unit`, `Min`, `Max`, `Step`, `DependsOn`, `Danger`, `OneShot`); `GET /settings` forwards it and `PUT /settings` refuses a number outside `Min`/`Max`. Moved to Advanced: `TradfriKelvinStep`, `pingViaGroup`, `MonitorLoopLatency`, `numDeviceListVersion`, `CheckSSLCertificateValidity`; hidden: `Bug566`, `numEnergyReports`, `reenforcementWiser`; `Ping` not offered on zigpy; `HealthTimeOut` accepts 0 (#2239)
- [Feature] - Settings: `ReadAttributeChunk` defaults to 3 (was 10) for every install that never set it, so a device with many attributes gets more, smaller Read Attributes requests; `ReadAttributeChunk`, `ReadAttributeChunkWhenPairing` and `ConfigureReportingChunk` accept 1 to 7 (#2241)
- [Feature] - Last Seen: new `WidgetTouch` debug category tracing each widget touch; a widget with an empty or unreadable LastUpdate, or a device back from TimedOut, is touched instead of keeping a stale Last Seen (#2244)
- [Feature] - WebUI: the shipped WebUI is refreshed up to Domoticz-Zigbee-UI `beta` `0894ba9` (#2237): native scenes (UI #353), Group Management "starting" (UI #355), Green Power pages, pairing card, device types and device details (UI #358, #360–#365, #381–#383), Admin › Firmware updates (UI #366), small screens (UI #367), the redesigned Settings page (UI #368), last seen and last battery report in Device details (UI #370), Tools › Debug "Restore defaults" (UI #385), fixed wiki links (UI #386)
- [Issue] - Startup: a device entry with no IEEE is removed at load with an Error (`DATABASE-NOIEEE-01`) instead of stopping `onStart` before the radio starts, seen as "Hard time getting Coordinator Version" on a ZBDongle-E (easydomoticz t=14838) (#2258); while the coordinator does not answer, the plugin restart through the Domoticz API is tried once, then every 300 s instead of every second, and a failed call says why (#2259)
- [Issue] - Metering: 0702 Unit / Multiplier / Divisor are no longer read again after every metering report when the model overrides only the Summation pair or the device answers 0x86, seen on a TS011F plug (#2245)
- [Issue] - OTA: image blocks to LEDVANCE (`0x1189`) devices are capped at 40 bytes; the firmware rejects larger blocks with MALFORMED_COMMAND (zigpy/zigpy#1965) (#2247)
- [Issue] - OTA: a firmware available in the online index is listed once per image type, no longer twice after a restart (#2242); `GET /ota-firmware-available` traces at Debug, not Status (#2243)
- [Issue] - Database: `resetOTAUpdate` switches itself off after one start, like `resetReadAttributes` and `resetConfigureReporting` (#2240)
- [Issue] - The transport statistics written at each stop go to `Reports/Transport-stats.json`, no longer to `ReportsTransport-stats.json` in the plugin folder; an existing one can be deleted (#2249)
- [Issue] - Logging: `DomoticzDB_Stats` and `ZigpyTransport_Stats` default to 0, so the `DomoticzDB stats` / `ZigpyTransport stats` lines are no longer written every 5 minutes; they can be turned back on (Advanced, no restart) (#2260)
- [Issue] - Settings: "Use the coordinator in raw mode" (`ControllerInRawMode`) is no longer offered under Experimental parameters: the plugin sets it at each start from the coordinator type, and switching it off on a zigpy coordinator made the plugin build ZiGate frames until the next restart (#2265)
- [Issue] - Threads: `DomoticzAPI_<HardwareID>`, `VersionCheck_<HardwareID>` (#2261) and `ZigbeeWebUIClient_<HardwareID>` (#2263), so several plugin instances can be told apart; the `ThreadCommunication` / `ThreadForwarder` debug filters match the threads the plugin really starts, before they dropped every debug line (#2262)
- [Technical] - Bump zigpy 2.3.0 → 2.4.1, bellows 1.1.0 → 1.2.1, zigpy-deconz 1.0.0 → 1.1.1 (#2218)
- [Technical] - Group Management logs carry the group id, and its Errors a code and a context (#2224)
- [Technical] - Plugin analytics: the coordinator firmware family falls back to the Coordinator Model (Mode1) instead of `UNK` (#2250); an opt-in change made outside the WebUI is reported once at the next start, switching off sends one last `Opt-Out` event (#2251); a replaced coordinator is reported once (#2252); visit-scope copies of the main dimensions, no new data (#2254)
- [Technical] - `.gitignore`: the Green Power and scene store files in `Data/` (#2248)
- [Technical] - `CLAUDE.md` imports `AGENTS.md` instead of restating it (#2220)

## November 2026 - stable9 9.1.009 (2026.15)

Pull requests in this release: #2163, #2166, #2168, #2170, #2171, #2172, #2173, #2174, #2175, #2176, #2177, #2178, #2179, #2180, #2181, #2182, #2183, #2184, #2185, #2186, #2187, #2188, #2189, #2190, #2191, #2192, #2193, #2195, #2196, #2197, #2199, #2200, #2201, #2202, #2203, #2204, #2205, #2206, #2207, #2208, #2209, #2210, #2211, #2214, #2215, #2216, #2217

Contributors: @pipiche38 (98 commits), @badzz (1 commit, #2195)

- [Feature] - WebUI: the shipped WebUI is refreshed up to Domoticz-Zigbee-UI #350 (#2188): Admin → Firmware in four columns (brands, firmware, matching devices, transfers) with live progress, speed and time left, per-device result, cancel and stalled state; Dashboard key figures and "Needs attention" with JSON export; Device Management as a table with filters, search and sort, a parameter editor and a details window (configuration notes, Blakadder line, Rolling LQI / RSSI charts, messages received); Network as one page with key figures and an interference heatmap; Management with Devices and Groups tabs; Admin, Settings and Tools reworked
- [Feature] - OTA: firmware updates are queued. Every device picked in the WebUI is queued, three devices are upgraded at a time plus one battery device asking on its own, and a queued device stays authorized for 24 h (#2174); each transfer slows down while several run (#2175)
- [Feature] - OTA: `PUT /ota-firmware-update` reports per device whether the update started or was rejected, and why (#2173); a device known to run the file's version already, or a newer one, is rejected at once unless Force Update is set (#2182)
- [Feature] - OTA: cancel a firmware update from the WebUI, `DELETE /ota-firmware-update/<NwkId>` (#2187); a transfer whose device stops asking for 300 s becomes Stalled, gives its slot back, resumes when the device asks again, and times out only after 24 h (#2192)
- [Feature] - OTA: `/plugin-health` gives the bytes, start and outcome of each request, and keeps the last ten finished ones, for the WebUI progress (#2185); the speed of a resumed download is measured from where it really starts (#2189)
- [Feature] - OTA: a firmware file copied into `OTAFirmware/<brand>/` shows up in Admin → Firmware without a restart (#2186)
- [Feature] - OTA: a device with two images (e.g. NodOn SIN-4-FP-21) keeps the version of each image (#2210), and its messages about the other image leave the running transfer alone (#2209)
- [Feature] - OTA: Schneider Wiser Heat legacy devices (`EH-ZB-*`) get only the firmware files Schneider's `OTADEF.xml` lists for their model, and those files go to no other device (#2216); `ota-firmware-device-list` reports them per device as `ExcludedFiles` (#2217)
- [Feature] - On/Off: device-side auto-off. With the device Param `OnOffOnTimeDelay` set, every On is sent as On With Timed Off (0x0006 / 0x42), so the relay switches itself off even if Domoticz or the plugin is down; `OnOffOffWaitTime` is the guard time after an Off. Devices whose configuration sets `TuyaOnOffCountdown` get the Tuya countdown (On, then 0x42 in seconds, max 12 h). zigpy coordinators only (#2195)
- [Feature] - Device Management details: `/zdevice-raw/<nwkid>` carries the model's configuration notes (`_comment`, `_description`, `_blakadder`, …) (#2206), and the ZDO / ZCL frames received from each device since the plugin start are counted, `ReceivedZDO` / `ReceivedZCL` (#2208)
- [Feature] - Statistics: each `/plugin-stat` trend point carries the messages received / sent since the previous point and its time (#2197)
- [Issue] - OTA: fix the defects found by an OTA review against ZCL rev 8 and zigpy: header parsing, hardware version check, page and block transfer, image identification, authorization bookkeeping, "firmware available" cleanup, online index and firmware page device list; every OTA Error now carries an error code and context, with unit tests for the OTA server and its REST endpoints (#2171, #2172)
- [Issue] - OTA: read the optional fields of an Image Block Request by their Field Control bits, so a client sending its IEEE no longer loses its Minimum Block Period (#2176); send the unicast Image Notify as payload type 0, jitter 100 (#2177); look up the image of an Image Page Request by manufacturer code too (#2180)
- [Issue] - OTA logging: no warning at every Image Page Request (#2178); progress once per 5% step (#2179); a suitable local firmware is reported once at Status level (#2181); Status lines say which device is active and which is queued (#2183); a hardware version refusal is logged once per device and image (#2190); OTA0003 names the firmware file (#2191); one Debug line per block instead of four (#2193)
- [Issue] - EZSP: TX power is applied in dBm as bellows does; a configured TX power no longer forces `CONFIG_TX_POWER_MODE = 0x3`, and a change from the WebUI reaches the radio without a restart (#2166)
- [Issue] - Coordinator restore: the NWK frame counter margin grows with the backup's age, `10 000 + 10 × age in seconds`, instead of zigpy's fixed `+10 000` (#2163)
- [Issue] - Health: the `HealthTimeOut` default is now 6 hours (21600 s) instead of 21200 s; an explicit value and the per-device Param are kept (#2196)
- [Issue] - zigpy (EZSP, deCONZ): `RollingRSSI` records the RSSI of the packet being decoded, no longer that of an older packet (#2211)
- [Issue] - Device Management save: only devices whose `Param` changed are touched, and the others keep their Health (#2202); a mistyped `Param` keeps the stored one (#2205); `GET /zdevice-name` sends `"{}"` for a device without `Param` (#2204)
- [Issue] - REST: `PUT /device-param` no longer `eval()`s its body (#2203); `GET /plugin` no longer returns `Mode5`, `Username` and `Password` (#2215, issue #2212); `PUT /dev-command` takes a JSON number `Value` as decimal, level 60 was applied as 96 (#2214, issue #2213)
- [Issue] - REST: `GET /coordinator` answers while the radio starts instead of logging a `KeyError` (#2199); `GET /zdevice-raw/<nwkid>` no longer fails on a device's `RollingLQI` (#2207)
- [Issue] - Decoding: a non-numeric ZCL value no longer crashes the range check, it is dropped (#2200); a decoder exception is logged with the nwkid and an `INPT0001` context (#2201)
- [Technical] - Remove the old ZiGate / PiZiGate tools: `Tools/JennicModuleProgrammer`, `Tools/Fedora`, `PiZigate.service`, `pi-zigate.sh`, `VERSION-7.1.md` (#2170)
- [Technical] - `OTAFirmware/LEGRAND/README.md` says where the official Legrand firmware is published (#2184)
- [Technical] - Release notes 9.1.008: link the TX power wiki page (#2168)

## October 2026 - stable9 9.1.008 (2026.14)

Pull requests in this release: #2081, #2082, #2083, #2084, #2090, #2091, #2094, #2095, #2097, #2098, #2099, #2100, #2101, #2103, #2104, #2107, #2108, #2109, #2112, #2114, #2115, #2118, #2120, #2121, #2122, #2123, #2124, #2125, #2126, #2127, #2128, #2129, #2130, #2131, #2132, #2134, #2135, #2136, #2141, #2142, #2143, #2144, #2145, #2146, #2147, #2148, #2149, #2150, #2152, #2153, #2157, #2158, #2159, #2160, #2161, #2162, #2164, #2165

Contributors: @pipiche38 (110 commits)

- [Feature] - WebUI: upgrade Angular from 17 to 21, clearing the 23 runtime security advisories open against `@angular/*` (#2104)
- [Feature] - WebUI: first version of the mesh topology view (Domoticz-Zigbee-UI #269, #291, #292) (#2118)
- [Feature] - Topology: new `/topology-scan` REST API exposing the relationship, routes and node identity of each stored scan, listing only the active backend's scans (#2106, #2107, #2120); `/plugin-health` now reports a zigpy topology scan as in progress (#2121)
- [Feature] - Topology: a zigpy topology scan can also collect the Associated Devices table, behind the new setting `ZigpyTopologyAssociatedDevices` (default off) (#2123); `GET /topology-scan-associated-devices` runs that collection on its own (#2124); a node that answers without a list is reported `not_supported` instead of `timeout` (#2125)
- [Feature] - Health: the silence after which a device is flagged as not seen is now configurable, plugin wide with the new setting `HealthTimeOut` (default 21200 s, the former hardcoded value) and per device with the device Param `HealthTimeOut` (#2084)
- [Feature] - New `Button_4` switch selector (Off / Click / Double Click / Triple Click / Long Click) for remotes reporting four press types on one attribute, first used by the Sonoff SNZB-01M (#2130)
- [Feature] - Report the running git revision next to the plugin version, in the `plugin` REST payload and the startup log lines, and stamp each error-history session with it (#2098, #2100)
- [Issue] - zigpy: the default TX power (0) now means "keep the radio's own TX power" instead of forcing 0 dBm at every start, plus EZSP boost mode; exactly 0 dBm is no longer selectable, use ±1 (#2135). On EZSP, a coordinator an older version left at 0 dBm is set once to bellows' default of 8 dBm: its range increases, and end devices may pick other parents (#2165). See [Change the coordinator transmit power](https://zigbeefordomoticz.github.io/wiki/en-eng/HowTo_Change-TX-Power.html)
- [Issue] - Topology (zigpy): a scan no longer skips almost every router, zigpy now gets the node descriptor the plugin already has (#2110, #2112), and devices recorded as gone are no longer pre-loaded and interrogated (#2115). A scan therefore takes minutes, not seconds
- [Issue] - Topology (zigpy): rebuild the neighbours table on every scan instead of keeping the first scan's readings (#2109); report a node that was asked and never answered as `timeout` instead of dropping it (#2111, #2114); read a route's many-to-one flag from its own field (#2108)
- [Issue] - Topology (TopologyV2): collect the coordinator's associated devices too (#2122)
- [Issue] - Refuse a Domoticz command to a device that has left the network (`Status` Leave or Removed), with one Error line naming the widget and what to do (#2131)
- [Issue] - Groups: a Legrand multi-gang remote records each gang's group on its own endpoint (#2096, #2097); a Legrand remote's groups are rebuilt at load from the device record (#2092, #2103); the group WebUI no longer hides main-powered devices (#2093, #2101)
- [Issue] - Groups: remotes are left out of the group widget negotiation, and a group with nothing drivable gets an On/Off widget instead of a colour one; coordinator-only `RGB_CW_WW_Z` group widgets migrate to On/Off (#2095)
- [Issue] - Groups: the group list and settings use the more recent of the json file and the Domoticz record, and with `useDomoticzDb` off the groups load from the json file again (#2157)
- [Issue] - Legrand: answer a remote's operating-time request whenever the request identifies itself as Legrand, not only once `Manufacturer Name` is stored (#2099)
- [Issue] - Green Power: the proxy endpoint no longer overwrites a device's ProfileID / ZDeviceID; affected devices are repaired at start, and colour lights then get their colour reporting configured (#2119, #2148)
- [Issue] - Time cluster server: answer as ZCL r8 specifies, with exact DST start and end, TimeZone without DST and StandardTime filled in; fix two crashes that left devices with no time at all (#2153)
- [Issue] - ZCL Default Response: send it in the direction opposite to the command it answers, and no longer on top of a Zone Enroll Response or a Poll Control Check-in Response; new debug category `zclDefaultResponse` (#2160)
- [Issue] - Configure Reporting fallback: declare BatteryVoltage / BatteryPercentageRemaining (0x0001) as uint8 (#2085, #2141), and Pressure (0x0403) / Flow (0x0404) MeasuredValue as int16 / uint16, with `Conf/ZclDefinitions/0404.json` corrected (#2151, #2152)
- [Issue] - Fill the certified device Params at start-up as pairing does: an early exit stopped the fill, and the polling Params were overwritten with a hidden default that turned polling off. Only missing Params are filled (#2134)
- [Issue] - Profalux: keep a model that has its own device configuration instead of renaming it, so the MAI-ZTM22C remote uses its own (#2136)
- [Issue] - Sonoff 66666: fix the model matrix entries that matched no device configuration (#2090), and let `Conf/Local-Devices` override the hardcoded model matrix for every model (#2091)
- [Issue] - Tuya: the `SmartRelayStatus01`–`04` device Params now write the power-on behaviour for the valid modes (#2137, #2142)
- [Issue] - Coordinator backup: the daily backup is now always full, like the shutdown backup, instead of alternating with light backups in the rotation; the `BackupFullDevices` setting is removed (#2162)
- [Issue] - WebUI server hardening: no file access outside `www/` and the plugin logs, the session cookie is no longer echoed or logged, a cache policy that no longer leaves the WebUI stale after an upgrade, no CORS `*`, about 1 s faster answers, and a report-only Content-Security-Policy (#2159)
- [Issue] - Plugin upgrade: an unrelated APT repository failure no longer aborts the V2 upgrade (#2082); a venv enabled through `PATH` only is detected, which moves the official Docker image from the V1 to the V2 upgrade (#2127); only a directory that really is a venv is cleaned up (#2128); the Python version is passed on to the upgrade script again (#2145); the missing `check_python_and_branch.py` is no longer called (#2146)
- [Issue] - Docker `customstart.sh`: never stop the container on a failure, and never mark `FIRSTRUN` before the plugin's modules are installed (#2129)
- [Issue] - `repair_clustertype.py`: ask to stop Domoticz before `--apply`, as restarting the plugin silently undid the repair (#2144)
- [Issue] - Send the periodic Matomo analytics snapshot only when internet is available (#2133, #2132)
- [Technical] - Health: the undetermined state has one name, `unknown`, instead of an empty string in most places (#2083)
- [Technical] - Skip the groups list write when nothing changed (#2094)
- [Technical] - New `PersistedDocument` engine and `PluginStore` for plugin records kept outside `ListOfDevices`; no store is declared yet (#2158)
- [Technical] - Register the Namron device parameters, empty for now (#2138, #2147)
- [Technical] - Stop passing the `autoBackup` flag to zigpy as the backup period, which zigpy never read (#2164)
- [Technical] - Close CodeQL alerts #1 and #5 on the WebUI server, no behaviour change (#2161)
- [Technical] - Remove a stray `ManufSpecificCluster` key from `Conf/ZclDefinitions/fc11.json` (#2126)
- [Technical] - Remove the Livolo bind at device announcement that could never run (#2140, #2143)
- [Technical] - Issue templates: Domoticz-Zigbee issues are for identified bugs only (#2149); fix the Claude issue triage workflow (#2150); document the release-notes PR list and contributors (#2081)

## October 2026 - stable9 9.1.007 (2026.13)

Pull requests in this release: #2051, #2052, #2053, #2058, #2060, #2061, #2063, #2064, #2066, #2067, #2068, #2069, #2070, #2071, #2072, #2073, #2074, #2075, #2076, #2079

Contributors: @pipiche38 (36 commits), @shger21 (2 commits, #2079), @GMLinky (#2055, #2056, #2057 carried into #2058, #2062 into #2064)

- [Feature] - Linky: new device Params `LINKY_IDX_HC` / `LINKY_IDX_HP` to tell which of 0x0702/0x0100 (EASF01) and 0x0702/0x0102 (EASF02) counts HC and HP on the meter, and `LINKY_HPHC_ORDER` (HC_HP / HP_HC) to choose which one is shown in Usage1 (T1) of the P1Meter widgets; applies to the ZLinky Tempo colour endpoints too (#2050, #2051)
- [Feature] - P1Meter: new opt-in device Param `P1METER_IMPORT_EXPORT` turning a `P1Meter` widget into a single tariff import/export meter for standard ZCL energy meters with solar export - delivered energy in Usage1, received energy in Return1, and a negative instant power shown as production (#2060)
- [Feature] - OTA: add Innr support (manufacturer code 0x1166, firmware folder `OTAFirmware/INNR`) (#2065, #2066)
- [Issue] - OTA: a manufacturer code shared by several vendors now has one generic entry owning it, so a LiXee or Lumi device is no longer told to store its firmware in the `EUROTRONICS` folder; the former per-vendor folders keep being scanned, so firmware already dropped there is not lost (#2068)
- [Issue] - Fix a Zigbee transport start on an empty or erased coordinator forming the network *and* restoring a backup instead of one or the other, and fall back to the zigpy database backup when no plugin backup exists (#2053)
- [Issue] - Fix the JSON export of the device list failing on the `RollingLQI` deque, which also stopped the txt and Domoticz flushes that run after it; load only `*.json` files from `Conf/Local-Devices`; decode a 0x0b04 / 0x0702 multiplier or divisor stored as a hex string as hex (#2058)
- [Issue] - Fix the device Param `OnOffOnTimeDelay` writing OffWaitTime (0x4002) instead of OnTime (0x4001), which left OnTime impossible to set (#2064)
- [Issue] - Fix a regression introduced in 9.1.006: a ZCL Array (0x48) announcing 0 elements was sized from that count even when payload followed, dropping every 0x0300/0xf003 report of a Tuya TS0505B bulb with a `decoding_error`. 9.1.005 and earlier were unaffected (#2074)
- [Issue] - Fix the error-history file (`PluginZigbee_log_error_history_NN.json`) being destroyed by a device attribute `json.dumps()` cannot serialize - in practice any Error logged with a NwkId, because the device entry carries a `RollingLQI` deque (#2069)
- [Issue] - Widget creation: recoverable failures are now retried at most twice instead of every 5 minutes for the whole plugin session, and the plugin says once what actually unblocks it - retrying cannot clear the cause, every refusal Domoticz reports needs a user action (#2072)
- [Issue] - Fix the `Z4D Status` and `Z4D Notifications` admin widgets being lost for the whole plugin session when Domoticz refuses to create them; they are now retried, and the refusal is reported once with a context naming the widget (#2073)
- [Issue] - Stop the WebUI `recreateWidget` and `change_ModelName` REST endpoints from calling the Domoticz plugin API from the WebServer's own thread, where failures are silent; they now queue the widget (re)creation for the heartbeat to carry out (#2071)
- [Issue] - Device Management: the `device-param` REST error paths now return JSON instead of a Python `set` rendered through `str()`, and no longer raise TypeError instead of reporting the error (#2076)
- [Issue] - Danfoss: repair the external room sensor range check, which could never fire, and drop a bogus sensor reading from the room average before it reaches the device (#2077, #2079)
- [Issue] - P1Meter: resolve the HC/HP attribute mapping for every P1Meter widget type, not only on the Linky branch, so an import/export P1Meter carrying `LINKY_COLOR_SENSOR` no longer raises NameError on the Linky colour check (#2051, #2060)
- [Technical] - Bump zigpy 2.1.0 -> 2.3.0, zigpy-znp 1.1.0 -> 1.1.1, bellows 1.0.1 -> 1.1.0 (#2052)
- [Technical] - Widget-creation failures now name the device, its Model and the widget being created, in the Domoticz log and in the error history (#2070)
- [Technical] - A `zclDecoder` `decoding_error` now reports the device Model and the offset decoding actually stopped at, instead of a NwkId and a field that was always null; covers the three foundation decoders, not only Report Attributes (#2075)
- [Technical] - CI: the "Validate changed JSON files" check now validates the changed JSON files; it silently checked nothing on pull requests and aborted on pushes to a non-default branch (#2061)
- [Technical] - Document the "one PR = one feature or one bug fix" rule in AGENTS.md and CLAUDE.md (#2063)
- [Technical] - Fix the `.gitignore` exceptions meant to keep the `OTAFirmware/*/` folder markers and READMEs tracked; neither matched the filenames actually in the tree (#2067)

## September 2026 - stable9 9.1.006 (2026.12)

Pull requests in this release: #2037, #2038, #2048

Contributors: @pipiche38 (25 commits)

- [Feature] - Sonoff SWV-ZFE/ZFU smart water valve: full support - manual irrigation settings (duration, capacity, duration with interval), valve alarm settings, water flow unit, irrigation plans, and live Status text, Flow (L/min), daily Volume and Water Counter widgets derived from the irrigation status reports (#2048)
- [Feature] - New generic widget types `TextStatus` (Text) and `WaterVolume` (Custom sensor, L); `UpdDomoDeviceWithCluster` can now feed several widgets from one attribute (#2048)
- [Issue] - Fix ZCL Array (0x48) decoding swallowing the attributes that follow it in a multi-attribute frame (#2048)
- [Issue] - Device Management: accept device Params saved in Python-literal form (True/False/None) (#2048)
- [Issue] - Fix latent correctness issues in ZCL attribute processing (equal-bounds Range check, unguarded ValidValuesDomoDevices eval, wrong cluster id in EvalExp error logs) (#2037)
- [Technical] - Log an error when a device configuration contains an unrecognized widget Type instead of silently dropping it (#2038)
- [Technical] - Extract ZCL attribute/cluster JSON parameter keys into named constants (#2037)

## September 2026 - stable9 9.1.005 (2026.11)

Pull requests in this release: #2030, #2031, #2032, #2033, #2034, #2035, #2036

Contributors: @pipiche38 (11 commits)

- [Issue] - Fix TypeError when radio backend reports lqi as a float (#1999, #2030)
- [Issue] - Fix Network Topology / Network Energy scan failing on zigpy coordinators (#2033)
- [Issue] - Prevent plugin crash on a fresh install: don't rotate a file that doesn't exist yet (#2034)
- [Technical] - Fix Python module requirements check to correctly parse constraints.txt using packaging specifiers (#2035)
- [Technical] - OTA: display Manuf/Type/Version as hex in log messages (#2031)
- [Technical] - Bump bellows 1.0.0 -> 1.0.1 (#2032)
- [Technical] - Disable the ZiGate firmware-update DNS TXT record check; the upstream DNS record has been removed and ZiGate is no longer actively supported (#2036)

## August 2026 - stable9 9.1.004 (2026.10)

Pull requests in this release: #2022

Contributors: @pipiche38 (4 commits)

- [Issue] - Fix: drop spurious OnOff Report Attributes from Tuya remote buttons (#2022)

## August 2026 - stable9 9.1.003 (2026.9)

Pull requests in this release: #2009, #2011, #2012, #2013, #2014, #2015, #2016, #2019, #2021, #2023, #2025, #2028, #2029

Contributors: @pipiche38 (23 commits)

- [Issue] - Fix ZLinky totalisateur crash on non-numeric index value (#2029)
- [Issue] - Fix domo_update_api: pass UpdateOptions=True so widget Options persist (#2028)
- [Issue] - Fix Unit.Update(): forward SuppressTriggers, persist properties (#2025)
- [Issue] - Fix: send Default Response for Report Attributes (0x0A) commands (#2021)
- [Issue] - Fix: widget update dropped for FakeEp (virtual) endpoints (#2019)
- [Technical] - Upgrade zigpy radio backend libraries to latest versions (#2015, #2016)
- [Issue] - Guard topology poll against app being None during radio restart (#2014)
- [Issue] - Fix TypeError: deque not JSON serializable in non-optimized-device-configuration REST API (#2013)
- [Feature] - Add Tuya e001 Power-On Behavior write handler (EP01-04) (#2012)
- [Issue] - Quiet the benign startup KeyError storm from get_device() self-lookups (#2011, #2010)
- [Issue] - Fix swallowed stderr and string-based Debian version check in plugin upgrade (#2009)

## August 2026 - stable9 9.1.002 (2026.8)

Pull requests in this release: #2004, #2005, #2006, #2007

Contributors: @pipiche38 (8 commits)

- [Issue] - Fix infinite Configure Reporting mismatch loop; give up permanently after 2 consecutive mismatches instead of retrying forever (#1999)
- [Issue] - Fix TypeError: 'float' object cannot be interpreted as an integer on PowerFactor/FanSpeed widget updates; coerce nValue at the Domoticz API boundary (#2003)
- [Issue] - Fix TypeError at ZNP startup building the 0x8010 firmware version frame for CC2531 boards reporting "Z-Stack Home"/"Z-Stack 3.0.x" firmware (#2005)
- [Issue] - Fix AttributeError on repeated onHeartbeat during ErasePDM restart (#2007)

## July 2026 - stable9 9.1.001 (2026.7)

Pull requests in this release: #1863, #1924, #1925, #1931, #1932, #1934, #1935, #1940, #1941, #1962, #1963, #1964, #1966, #1976, #1979, #1983, #1984, #1988, #1989, #1990, #1991, #1992, #1993, #1995, #1998

Contributors: @pipiche38 (181 commits)

- [Technical] - Enable Domoticz 'Extended Framework' (DomoticzEx) as the plugin's primary framework, replacing the legacy Domoticz API (#1863, #1931)
- [Technical] - ZigpyTransport - new HA-grade supervisor for the zigpy thread, with watchdog retry tolerance and automatic recovery (#1935)
- [Technical] - ZigpyTransport - split zigpyThread.py into dedicated radioStart.py, supervisor.py, workerLoop.py and zigpySend.py modules
- [Technical] - Introduce ThreadSafeDeviceDict to protect ListOfDevices, IEEE2NWK and ListOfDomoticzWidget from concurrent access (#1932)
- [Technical] - Refactor Modules/tools.py into logical dedicated modules (tools_datastruct, tools_device_lifecycle, tools_device_lookup, tools_domoticz, tools_fcf, tools_files, tools_mac_capa, tools_model, tools_primitives, tools_sqn) (#1962)
- [Technical] - Serial link - detect a broken line via OSError (not only SerialException) and trigger reconnection; add a startup serial port check with retry loop (#1950, #1951)
- [Technical] - Give zigpy up to 30s to shutdown gracefully; add a dedicated "Zigbee transport stopped" status message (#1950)
- [Technical] - Make DNS / plugin version-check access non-blocking, delegated to a dedicated worker thread (#1966)
- [Technical] - Bump internal plugin database schema to version 4
- [Technical] - Upgrade to latest zigpy / zigpy-znp libraries
- [Technical] - Refactor Group management and widget creation/reuse logic; during pairing, reuse existing matching Domoticz widgets instead of duplicating them; prevent concurrent database writes (#1976, #1979, #1984, #1985, #1990, #1991)
- [Technical] - Widget creation now reports precise failure status (NoUnit/NoHardware) and retries recoverable failures automatically (#1992)
- [Technical] - Normalize plugin Status log messages to a consistent voice (#1993)
- [Technical] - Increase Matomo statistics update interval from 9h to 6h (#1983)
- [Technical] - Extensive new unit test coverage: ZigpyTransport (supervisor/radioStart/workerLoop/zigpySend), Z4D_decoders, group widget selection

- [Hardware] - New Tools/replace_device.py - first version of a tool to replace a physical device while preserving its Domoticz history (#1989)
- [Hardware] - New Tools/repair_clustertype.py; protect provisioned ClusterType from being wiped on Model-Name re-announcement (#1988)
- [Hardware] - ZLinky - update STGE management, normalize OP_TARIF handling (HC SEM ET HC WE) and request attributes when OP_TARIF is unknown
- [Hardware] - Tuya - refactor cluster 0xef00 decoding; multi-gang/multi-widget devices now pick the datapoint matching the command's originating endpoint (#1996, #1997)
- [Hardware] - Danfoss - refactor eTRV handling and add new OEM variant (#1924)
- [Hardware] - Fix ColorControl widget Subtype selection

- [Issue] - Make OTA compatible with DomoticzEx (#1968)
- [Issue] - Fix OTA JSON load issue (#1995)
- [Issue] - Fix OTA heartbeat issue, with dedicated unit tests (#1974)
- [Issue] - Prevent requesting a cfg report when Min/Max eq to 0x0000 (#1998)

## Contributors before 9.1

Everyone whose work is in the plugin's history from the initial commit (November 2017) to
the stable9 branch point (`Release stable8.8.1007`, June 2026) — 10817 commits across
stable8, stable7 and earlier. Per-release lists start at 9.1.001 above.

@pipiche38 (10224 commits), @zaraki673 (261), @SylvainPer (96), @badzz (96), @deennoo (24),
@Smanar (11), @GMLinky (10), @thiklop (9), @cclauss (7), @thertp (5), @jp-keros (4),
@Adi3000 (2), @lboue (2), @Maverick81-SR (2), @pitchoun38 (2), @rlacha (2), @shger21 (2),
@Grunnpi (1), @Hedda (1), @Krakinou (1), @lacha07 (1), @perdro6996 (1), @rbroeders (1),
@sbhc68 (1).

Credited through `Co-Authored-By:` trailers, without a commit of their own: @Git-Bruno,
Bert Huijben, ben33880.

Counts merge the several `user.name` and email aliases each person committed under, and
each handle was resolved against GitHub rather than read off the commit name. The
`zigbeefordomoticz` organisation account (51 commits) and automated accounts are not
listed.

---

## June 2026 - stable8.1.007 ( 2026.6)

- [Issue] - do not run plugin_stats when on Zigate 
- [Hardware] - Refactor handling of Tuya datapoints with cluster 0xef00

## Jun 2026 - stable8.1.006 (2026.5)

- [Issue] - Hotfix to prevent lost of device in the DeviceList-xx.txt file. (issue#1977)
- [Issue] - Hotx fix to prevent extensive logs from zigpy/asyncio layer

## May 2026 - stable8.1.005 (2026.4)

- [Technical] - Fix memory leaks (zigpy based)
- [Technical] - CPython race condition in asyncio.wait_for + Semaphore.acquire() (primary cause)
- [Technical] - DomoticzDB circular reference and thread-safety issues
- [Technical] - Fix crash in timeout_widget_api() Extended API
- [Technical] - Add _device_caches_lock (threading.Lock) to protect_device_caches list from concurrent access
- [Technical] - Fix sentinel handling
- [Technical] - Add _prune_stale_devices() called after every full getdevices refresh
- [Technical] - rebuild IEEE2NWK when loading from Domoticz
- [Technical] - Code refactoring of packet_received()
- [Technical] - Prevent binding non-existing Endpoints

## Apr. 2026 - stable8.1.004 (2026.3)

- [Issue] - Hotfix for #1943, problem occuring with Zigate (not supported anymore)

## Apr. 2026 - stable8.1.003 (2026.2)

- [Device] - Adding Universal smart IR remote control functionality for Moes UFO-R11. Provides learning IR Code capability and Sending IR Code.

## Apr. 2026 - stable8.1.002 ( 2026.1)

- [Technical] - Better handling of python3 venv, and relying on VIRUAL_ENV
- [Technical] - Improving 'docker' support
- [Technical] - Store plugin databases, groups, coordinator backup and plugin conf in Domoticz.
- [Technical] - Backup script provided in Tools. Backing up ( Data, Conf as well as domoticz.db )
- [Technical] - Adding ZCL Cluster 0x0005
- [Technical] - Enabling use of latest dnspython.
- [Technical] - Upgrading zigpy libs
- [Technical] - Enabling storage/retreival plugin database to/from Domoticz
- [Technical] - Minimum python3 version is now 3.11 or above
- [Technical] - refactoring of the Plugin Admin and Status widgets
- [Technical] - Tx power management correctly managed and transmitted to the dongle
- [Technical] - Use official pypi zigpy-blz library
- [Technical] - Enable async loop latency monitoring
- [Technical] - New parameter "ZigpyAutoTopology" to enable zigpy automatic topology
- [Technical] - refactoring of zigpy thread (and how commands are sent)
- [Technical] - Review the way device leave message is handled.
- [Technical] - Refactor logging thread, and performance optimisation.

- [Technical] - Discontinue support of Zigate flash tools

## Dec. 2025 - Stable8.1.001

- Technical version ISO Stable7 7.1.026, to prepare DomoticzEx and other features

## Dec. 2025 - Stable7.1.026 ( 2025.7)

- [Issue] - Fix OTA not working for Legrand and Philips Hue.
- [Issue] - Ikea Remote, fix issue where On/Off where not detected after a long press.
- [Issue] - Fix issue on Schneider Wiser (Legacy) Thermostat

- [Technical] - Dedicate python standalone tool to read OTA firmware ( Tools/read_ota_headers.py )
- [Technical] - During OTA, manage the Minimum Block Delay

- [Hardware] - Dedicated widget for ICASA ICZB-KPD185
- [Hardware] - ZLinky - manage zlinky zen contract  (@maverick81)
- [Hardware] - Provide support to Ikea Rodret Remote

## Oct. 2025 - Stable7.1.025 ( 2025.8)

- [Issue] - Fixing issue generating a Domoticz crash at shutdown (#1874)
- [Issue] - Make Ikea functions more robust (#1881)
- [Issue] - Make DNS functions more robust (#1871)
- [Issue] - Mkae web_server rest_api on empty dict more robust (#1870)

## Oct. 2025 - Stable7.1.024 ( 2025.7)

- [Technical] - Major bug fixing in regards to Zigbee send default response. Could impact mainy devices and especially IAS
- [Technical] - Latest zigpy libs version

- [Hardware] - Integrating Develco/Frient Intelligent Keypad
- [Hardware] - Integrate Chameleon ERL, Somfy Linky TIC

## Sept. 2025 - Stable7.1.023 ( 2025.6 )

- [Hardware] - Enhancement of ZLinky support (more color mode)
- [Hardware] - Reporting Board name and Manuf Name for the recent Sonoff USB Silicon Labs dongles

- [Technical] - Upgrade to more recent zigpy libs.
- [Technical] - Support seting of Baudrates and Flow control (via the Domoticz HW menu)
- [Technical] - Support of Bouffalo Lab Zigbee (BLZ) radios via zigpy layer

## May 2025 - Stable7.1.022 ( 2025.5)

- [Hardware] - Full integration of GammaTroniques TICMeter
- [Hardware] - Improvement of ZLinky integration
- [Hardware] - Improvement for various Hardware (Gledopto - GL-SD-003P), Tuya Smart Vibration Sensor,
               Wiser2 Thermostat, Sonoff Radio Power Turbo mode function,
- [Hardware] - Tuya Water Level sensor
- [Hardware] - Ready for Chameleon/Somfy Linky sensor

- [Technical] - Upgrade upstream libs (zigpy eco-system)
- [Technical] - Manage Shutter Calibration per End Point

## March 2025 - stable7.1.021b (2025.4)

- [Hardware] - Enable a SwitchOn on SetLevel for "GL-SD-003P" model

## March 2025 - stable7.1.021 (2025.3)

- [Technical] - Open OTA for Xiaomi
- [Technical] - Improve docker script
- [Technical] - More resilient to zigpy failure
- [Technical] - Improve plugin resiliance when connection with coordintaor is lost.
- [Technical] - Support network based coordinator over Etherneth such as SMLIGHT - ADAPTATEUR USB ETHERNET POE ZIGBEE 3.0
- [Technical] - Better Time server implementation
- [Technical] - Support multi read attributes in one request for Schneider and Timeserver
- [Technical] - Fix Memory lead in the WebUI Server when handling client connections
- [Technical] - Adding Cluster 0x0404 Flox measurement
- [Technical] - Do not trigger Tuya magic packet at start of pairing. Wait that model name is known.

- [Hardware] - Integration of Nodon Temp+Humi without battery
- [Hardware] - Integration of Nodon Thermostatic Valve
- [Hardware] - Integration of Sonoff SWV valve
- [Hardware] - Integration of Gledopto Din Rail Dimmer switch, to allow working as switch or dimmer.
- [Hardware] - Improve ZLinky integration and manage TEMPO Colour on Historic and Standard mode
- [Hardware] - Integration of Nodon TRV

## Jan. 2025 - stable7.1.020 (2025.2) - hot fix

- [Issue] - fix issue which was preventing upgrading from 018 to later version

## Jan. 2025 - stable7.1.019 (2025.1)

- [Hardware] - Improve ZLinky integration with a better management of Color changes.
- [Technical] - Fix issue on Battery, which was preventing to report to WebUI
- [Technical] - Decouple the handling of Hue with saturation to ease Lidl LED integration
- [Technical] - Enable polling of Inlet device temperature

## Dec. 2024 - stable7.1.018 (2024.10)

- [WebUI] - disable WebUI analytics as it is replaced by an embedded one in the plugin itself.
- [WebUI] - dedicated REST API for updating device parameters. ( PR #1813 , on request of @wvries)

- [Technical] - Handle PYTHONPATH during the plugin automatic upgrade
- [Technical] - Better error management when reading plugin database from domoticz. (could allow downgrade from futur version storing database in domoticz)

## Dec. 2024 - stable7.1.017 (2024.09)

- [Issue] - Fix an issue with EZSP chipset ( KeyError: <XncpCommandId.undefined_0x03e8: 1000>)

## Dec. 2024 - stable7.1.016 (2024.08)

- [Issue] - Important fix to detect non-functionning device, and setting then in Timeout (bug found on EZSP)

## Dec. 2024 - stable7.1.015 (2024.07)

- [Technical] - zigpy bellows lib upgrade to 73.1
- [Technical] - refactor wait to compute number of devices

- [Issue] - fix bad handling of Owon PC321 negative power.
- [Issue] - fix a major issue on OTA preventing to have a proper upgrade trigger on the device.

- [Hardware] - support of Aqara remote switch lumi.remote.acn004
- [Hardware] - support of Tuya TS000F 4 Switch channel + Temp/Humidity

## Nov. 2024 - stable7.1.014 (2024.06)

- [Technical] - Remove duplicate line in contraints.txt
- [WebUI] - Matomo information about OS Distribution
- [Technical] - Matomo analytics from plugin (can be opt-out by disabling "MatomoOptIn" in Advanced Plugin Configuration Settings

## Nov 2024 - stable7.1.013 (2024.05)

- [Technical] - Latest zigpy release ( zigpy==0.72.0, zigpy_znp==0.13.1, zigpy_deconz==0.24.1, bellows==0.42.0)
- [Technical] - Adding Polling control capabilities
- [Technical] - Adding delay after bind commands
- [Technical] - Fix a problem introduced in previous version, where OTA messages were transfered to zigpy.

- [WebUI] - Display of RSSI (for coordinator providing the information as Bellows)

- [Hardware] - Door/Vibration sensor from Lexman
- [Hardware] - illuminance 20min average for Tuya Rain/Lux sensor
- [Hardware] - integration of TRV BAB-1413Pro-E

Several small bugs and issues, as well as some code refactoring

## May 2024 - stable7.1.012 ( 2024.04)

- [Technical] - Refactor Topology
- [Technical] - Upgrade to latest zigpy radio libs
- [Technical] - In Memory Persistent Zigpy Db
- [Technical] - Finalize Domoticz API abstract layer, and readiness to Extended Framework
- [Technical] - Performance improvment, reducing CPU% and providing better responsivness (imporvment of logging facility)
- [Technical] - Adding List of Widgets, nValue:sValue in Groups
- [Technical] - Imporving debuging, and allow to select python module level
- [Technical] - Do not Touch() and Lastseen so often.
- [Technical] - Refactor few domoticz related functions.
- [Technical] - datetime.utcnow() deprecated, use a new way.
- [Technical] - disable OTA in zigpy radio libs.
- [Technical] - Several refactoring, code simplification
- [Technical] - Automatically restart plugin in case of connection lost with coordination (zigpy)
- [Technical] - Add Tuya sensors for Pool sensors ( PhMeter, EC, OPR, Salinity)
- [Technical] - Instrument WebUI and Zigpy layers
- [Technical] - Keep track of RSSI if zigpy coordinator does provide the info
- [Technical] - Improve statistics report at plugin stop

- [WebUI] - New API to get the list of device settings parameters (/device-settings-help)
- [WebUI] - New API to allow a easy/simple ping to check the WebUI ( /plugin-ping)
- [WebUI] - Provides color status of device parameters sync.
- [WebUI] - AngularJS 17 upgrade
- [WebUI] - Cookie to manage the number of devices to be displayed in Device Management

Several small bugs and issues

## March 2024 - stable7.1.011 ( 2024.03.1)

- [Hardware] - Tuya SOS remote

## March 2024 - stable7.1.010 ( 2024.03)

- [Hardware] - define Temp and Humi Max,Min for Sonoff Temp/Humi
- [Issue] - Fix XCube/Aqara regression introduce in a previous release
- [Technical] - Define IAS settings
- [Technical] - Code for TS0224 Alarlm volume
- [Hardware] - Integrate Door Bell from Heiman
- [Hardware] - Take in consideration White Color temp mirred limitation and use a specific range

## March 2024 - stable7.1.009 (hotfix)

- [Bug] - fix bugs generating error and preventing some Tuya features working

## February 2024 - stable7 7.1.009 (2024.02)

- [Technical] - Allow decoupled by Endpoint (for Aqara relay T2)
- [Technical] - Enable new Tuya parameters for radar devices
- [Technical] - refactor settings for Cluster OnOff, Occupancy, IAS sensitivity
- [Technical] - Use of Neighbour table to finish the Topology report

## January 2024 - stable7 7.1.008 (2024.01)

- [Issues] - Fix issues brought with 7.1.006 on deConz and Ezsp chipset.

- [Technical] - Downgrade zigpy radio lib (as the latest zigpy is not stable). Unfortunatly remove Conbee III compatibility
- [Technical] - port from pkg_resources to importlib.metadata (pkg_resources becoming obsolete)
- [Technical] - Introduce device conf parameter RELY_ON_EVAL_EXP (to rely on the EvalExp)
- [Technical] - Add posibility to prevent the Options overwrite for Metering
- [Technical] - Interference scanning at start. Report if current channel above 75%

## December 2023 - stable7 7.1.007 ( 2023.12 )

- [Technical] - zigpy radio libraries upgrade
- [Technical] - Compatibility with Conbee III
- [Technical] - Refactoring of majDomo, preparing Extended framework
- [Technical] - Prevent call TOUCH() too often and limit to lastupdate + 30 seconds (memory leak)
- [Technical] - Make pyserial-asyncio-fast available for zigpy
- [Technical] - Refactor input

- [Issue] - Correct the handling of signed data for Tuya temp sensor
- [Issue] - fix issues related to Danfoss eTRV ( @thertp )

## November 2023 - stable7 7.1.005 ( 2023.11 )

- [Technical] - zigpy radio libraries upgrade
- [Technical] - Moving from handle_message to packet_received
- [Technical] - fix issue on Groups
- [Technical] - Fix issue which was producing error message "No DPS stanza in config file for ....."
- [Technical] - Refactor how IAS Alarm 1 & 2 are managed.
- [Technical] - New widget as PowerFactor, ProdPower, ConsoPower
- [Technical] - Provide possibility to select which complement's 2 to be usd.

- [Hardware] - Fixing error on Heiman manufacturer command
- [Hardware] - Aotec zigbee button support
- [Hardware] - Tuya Hue and Saturation for Lidl "TS0505A", "_TZ3000_dbou1ap4"
- [Hardware] - Enhancement of Lidl Hue and Saturation color control
- [Hardware] - Handle the 2 version of Sonoff SNZB-02
- [Hardware] - Handle the command specific for Nodon Fil Pilot
- [Hardware] - Tuya PC311 Multimeter 2 ways, 2 flows

## October 2023 - stable7 - 7.1.004 ( 2023.10 )

- [Hardware] - Ronelabs SEM101 Meter
- [Hardware] - Neo Solar Siren full integration
- [Technical] - Domoticz abstract layer to faciliate move to Extended Framework.
- [Issue] - Fix issues in Groups management ( PR #1647, PR #1648 @GMLinky )
- [Issue] - Fix issues in ZLinky integration (PR #1646 @SylvainPer )
- [Issue] - Limit Level control anbalog value to 254 (0xfe) as per Zigbee standard

## Septembre 2023 - stable7 - 7.1.003 ( 2023.9)

- [Technical] - Compatible Debian12 and python3.11
- [Hardware] - ZiPulse with Simple Counter (instead of Gaz)
- [Technical] - Prevent some divison by 0 in ZclCluster (@tempgm5)
- [Hardware] - Tuya TS11OE 2 Gang

## August 2023 - stable7 - 7.1.002 ( 2023.8)

- [Technical] - make the Hardware fields a bit bigger
- [Hardware] - Integrate Tuya Zgmismart Smart Counter
- [Hardware] - Integrate Lumi Remote Switch E1
- [Hardware] - ZLinky integration for Standard + Tempo

## July 2023 - stable7 - 7.1.001 ( 2023.7)

- [Technical] - Refactoring of the ReadCluster layer, and make it more open for easy device integration
- [Technical] - split the device configuration file to a dedicated python module ( z4d-certified-devices), which allow easy update
- [Technical] - implement Attribute Discovery when on zigpy mode.
- [Technical] - review Topology calculations
- [Technical] - enable tracking Zcl and Zdp incoming and outgoing messages in a structured way.

- [zigpy] - Upgrade to latest zigpy radio library level

## June 2023 - stable6 - 6.0.014 ( 2023.6 )

- [Issue] - Zigpy, make sure we leave a minimum elapse time before 2 commands to the same device. (regression from a 6.3.008)

## May 2023 - stable6 - 6.3.013 ( 2023.5 )

- [Issue] - for Illuminence (LUMI) make sure to use an int (and not hex)
- [Issue] - Fix illuminence calculation for Aqara RTCGQ11LM
- [Issue] - Fix check_requirements()

## April 2023 - stable6 - 6.3.012 ( 2023.4 / Easter version )

- [Hardware] - One more Tuya SMart Plug 16A EU manufacturer
- [Issue] - Fixing issue preventing creation of the Temp+Humi widget
- [Issue] - Fixing several issues

## March. 2023 - stable6 - 6.3.011 ( 2023.3 )

- [Hardware] - Heiman/Wiser SmartPlug device
- [Hardware] - Additional Tuya Thermostat devices
- [Hardware] - Tuya LCD Temp Humi device
- [Hardware] - Device Owon THS317-ET
- [Hardware] - Tuya Smart Curtain TS130F model
- [Hardware] - Wiser Water leak sensor
- [Hardware] - Wiser Micro dimmer
- [Hardware] - Wiser Micro Switch
- [Hardware] - Orvibo 3 dry switch
- [Hardware] - Aqara Motion Sensor P1 MS02
- [Hardware] - Enki LED
- [Hardware] - Sunricher Remote ZGRC-13

- [Technical] - Do not check Zigate firmware anymore
- [Technical] - Use UTF-8 encoding when retreiving files
- [Technical] - Fix issue when receiving a match_description_response
- [Technical] - Plugin upgrade working on lates Bullseye version
- [Technical] - Fix issue with Plugin upgrade and Bullseye

- [WebUI] - Dashboard optimization
- [WebUI] - Dashboard display 4 battery levels

## Feb. 2023 - stable6 - 6.3.010 ( 2023.2 )

- [Hardware] - New flavor of TS011F Tuya plug
- [Hardware] - Smart Air Detector 6 in 1 manufactured by Tuya
- [Hardware] - Comply with the new ZLinky firmware V2 and the ZLinky version
- [Technical] - Accept Zigate firmware 3.23 (not tested by us)
- [WebUI] - Revert the input zone for device nickname
- Technical] - Supporting SSL without checking Self Signed Certificates
- [Hardware] - Smart Plug 20A EU manufacturer by Tuya
- [Hardware] - Ikea_LED1924G9
- [Hardware] - Lonsonho_QS-Zigbee-D02-TRIAC-L
- [Hardware] - Lonsonho_QS-Zigbee-D02-TRIAC-LN
- [Hardware] - LEDVANCE Ampoule LED E14 5W
- [Hardware] - Paulmann 50052 SmartHome Zigbee LED
- [Hardware] - KAIYE Tuya Smart Zigbee Ampoule LED
- [Technical] - Unclassified fixes

## Jan. 2023 - stable6 - 6.3.009 ( 2023.1 )

- [Hardware] - Managing Power state for TS0001 smart relay
- [Hardware] - Integrating Ikea Air Purifier (@rhuijben)
- [Hardware] - ADEO LEXMAN Smart Plug 16A
- [Hardware] - Gledopto 12W Dual White & Color Led bulb
- [Harwdare] - GLEDOPTO G95 7W LED filament bulb (thanks to @RMvdBijl sponsorship)
- [Hardware] - Light Switch 2 Gang
- [Hardware] - Light Switch - 1 Gang DE
- [Hardware] - Tuya relay switch 1, 2, 3 gangs ( ZB-SWxx )
- [Hardware] - Aqara Smoke sensor JY-GZ-01AQ
- [Hardware] - Heiman Scene controler
- [Hardware] - Tuya Motion + Lux PIR ZG-204Z
- [Hardware] - Philips LOM008
- [Hardware] - Nodon Window Covering

- [WebUI] - Angular15
- [WebUI] - Responsive version ( work with mobile and tablets)

- [Technical] - Improvment of storing Node Descriptor
- [Technical] - zigpy version from 23 Dec. 2022
- [Technical] - customstart.sh script to ease and automate docker installation. (thanks to @deufo)
- [Technical] - Resilience of Zigate Wifi
- [Technical] - Logging for zigpy layers
- [Technical] - Improve pairing of Tuya devices

## 20 Dec. 2022 - stable6 - 6.3.008

- [Hardware] - NOUS A1Z plug
- [Hardware] - Schneider Outlet 2 Gangs
- [Hardware] - Loratap Shutter switch
- [Hardware] - ADEO LEXMAN motion sensor
- [Hardware] - Bitron Alarm 90201021A
- [Hardware] - LEXMAN LXEK-7 Led
- [Hardware] - Heiman GASSensor-EF-3.0
- [Hardware] - Konke Temp/Humi sensor 3AFE220103020000
- [Hardware] - Home Base L&S Emotion. Thanks to @d2en2o
- [Hardware] - Additional lumi definition ( plug, motion, )
- [Hardware] - Support of Aqara Motion P1
- [Hardware] - Additional SonOff dongle in router mode.
- [Hardware] - Aduro Smart Dimmable Plug
- [Hardware] - Eco Dimmer switch
- [Hardware] - MOES Smart Curtain Switch Module

- [WebUI] - Report on dashboard Optimised object configuration
- [WebUI] - Provide facility to download the plugin log file

- [Technical] - improve handling of device leaving the netwokr
- [Technical] - Better reporting of the TI, SiliconLabs, deConz firmware version
- [Technical] - Support of Page Block request for OTA upgrade
- [Technical] - Improve Group Blinds management
- [Technical] - Support https for the URL base API
- [Technical] - Improve debugging of zigpy layers
- [Technical] - Support OTA Block request. Thanks to @deufo testing and fixing
- [Technical] - REST API /plugin-log to retreive the current plugin log (if used)
- [Technical] - improve the WebUI reset device for further provisionning
- [Technical] - Better management of non-zigate related firmware version. Properly display
- [Technical] - Structured Log for SendData ( "StructuredLogCommand" parameter to be manualy entered in the Conf file). The file itself is not managed.

## 2 Dec. 2022 - stable6 - 6.3.007

- [Issue] - Fixing the way to handle APS NACK so devices which are away from the network are correctly handled

## 15 Nov. 2022 - stable6 - 6.3.006

- [Technical] - zigpy upstream merge
- [Hardware] - ST30 Temp+Humi by Orvibo
- [Hardware] - Compatible with ZLinky v11
- [Hardware] - Wiser legacy VACT fixes
- [Hardware] - Compatibility with the new Domoticz 2022.2 blinds behaviour

## 29 Oct. 2022 - stable6 - 6.3.005

- [Issue] - Hot fix to prevent startup to fail, when un-initialized coordinator and an existing backup corrupted.

## 26 Oct. 2022 - stable6 - 6.3.004

- [Hardware] - Lidl Motion
- [WebUI] - Frontend to send raw Zigbee commands (in zigpy) for coordinators as TI, SiliconLabs, deConz
- [Technical] - Update of readme.md to prevent duplicate infos with the Wiki

## Oct. 2022 - stable6 - 6.3.003

- [Issue] - drop invalid ieee
- [Technical] - log zigpy configuration at startup

## 19 Oct. 2022 - stable6 - 6.3.002

- [Issue] - Improve pairing mecanism for the CMS323

- [Issue] - Prevent Aqara Motion to report un-expected Off
- [Issue] - Provide additional ZLinky translated parameters
- [Technical] - Implement a solution to delay Binding+ConfigureReporting and give priority to IAS enrollment

## Oct. 2022 - stable6 - 6.3.001 [Upgrade to 6.3](https://github.com/zigbeefordomoticz/Domoticz-Zigbee/blob/beta6/VERSION-6.3.md )

- [Hardware] - Tuya Smart Temp+Humi Sensor
- [Tecnical] - OTA for zigpy devices
- [Technical] - New REST API /raw-zigbee allowing to send zigbee raw commands
- [Technical] - Enhacement of the WebUI
- [Technical] - Fix on Motion/Lux devices. Prevent updating Widget when no move.
- [Hardware] - Integration of Tuya Smoke detector <https://zigbee.blakadder.com/Tuya_YG400A.html>
- [Hardware] - Integration of Curtain Module WS-Zigbee-CP03
- [Hardware] - New Lidl PIR
- [Hardware] - Certification of HUE Ensis lights
- [Technical] - Automatic coordinator backup/restore for non-Zigate coordinators
- [Technical] - Support of device Over-The-Air firmware upgrade for non-Zigate coordinators
- [Hardware] - ZLinky support for Historique, Standard, Mono, tri and Production mode. WebUI interface to visualise ALL Linky attributes
- [Technical] - Full implementation of Over-The-Air device firmware upgrade
- [Technical] - refactor of domoticz db access (#1197)
- [Technical] - make the Transaction key available in the REST /zigate api
- [Technical] - fix processConfigureReporting() got an unexpected keyword argument NWKID
- [Hardware] - ZBMINI-L is a switch without neutre, but is main powered
- [Technical] - refactor signal and battery collects for Domoticz display
- [Technical] - Set IASBattery % to 5 when battery is not ok
- [Technical] - store IASBattery when receiving a cluster 0500 attribut 0002
- [Technical] - capture and handle more zigpy exception
- [Technical] - for IAS devices not repporting battery, rely on IASBattery atttribute
- [Technical] - Topology based on Routing table (#1198) Provide the possibility to have the Network Topology based on Routing table which then will rely on Associated Devices for end devices, and Neighbour tables for LQI
- [Technical] -  Display the % of Domoticz Widgets usage ( against the 255 limits) When reaching then limit, and Widget creation time display also log messages
- [Hardware] - CAC221 and AC221 default IRcode set to 28 (#1208)
- [Technical] - New DomoticzDB needs to get Port, UserName,Password  (#1204)
- [Technical] - Enter Base API url at plugin start #1201
- [Hardware] - finishing iTRV integration around Boost capabilities
- [Technical] - Allow to disable the Eratic temperature value tracking
- [Hardware] - Tuya TS0004 Smart Switch relay 4CH (#1207)
- [WebUI] -  Toplogy refactoring (#1213)
- [Technical] - Keeping RoutingTable history
- [Technical] - Time stamps alignement between the various tables, when doing a Topology request
- [Hardware] - enable _TZE200_81isopgh as a Tuya Water Timer
- [Technical] - Pipiche38/restapi/cfgreporing2 (#1210)
- [Technical] - Makes ParamConfigureReporting persistent
- [Technical] - update to match with WebUI json format
- [Technical] - enable fake data for developping the WebUI
- [Technical] - update the way to convert Dictionary for WebUI
- [Technical] - normalise config reporting for Casa.ia and Owon
- [Technical] - disable DeviceList in json format
- [Hardware] - New manfuacturer for the Tuya Smart Energy counter
- [Technical] - force to use SetLevel without On/Off when profalux (#1218)
- [Technical] - try to reconnect device if they have change their nwkid
- [Technical] - do not flag as faulty if we have reconnected in between
- [Technical] - update DeviceExist and make sure that I/Os are doing after the proper action
- [Hardware] - ZigBee Air Conditioning Thermostat Fan Coil Unit Digital Temp Conditi… (#1202)
- [Technical] - force MoveToLevel with OnOff for lights
- [Technical] - do not do the IEEE address request as it looks like it do not work correctly on bellows and may be all zigpy
- [Technical] - Alignement with zigpy new-radio-API
- [Hardware] -  handle ConBee and RaspBee
- [Hardware] - add _TZ3000_amdymr7l for tS011F model as a Plug
- [Hardware] - better manage Blitzwolf plug
- [Technical] - python3.7 as the minimum python level required
- [Technical] -  Removing pyserial and dnspython submodules (#1231)
- [Technical] -  Implement ZCL CLuster 0003 commands (#1237)
- [Technical] -  Add thread id to log (#1238)
- [Technical] -  disable zigpy topology and add SOURCE_ROUTING_TABLE_SIZE to 100 entries
- [Technical] -  Implement the WebUI Configuration Reporting only on changes based
- [Technical] -  readConfigurationReportingAfterOffOn to enable a read Configuration Reporting after a device annoucement
- [Technical] -  fix issues on Topology report where Associated Devices where not always reported in the diagrapm
- [Technical] -  force to use RAW mode when in Zigate as issue #1227
- [WebUI] -  revised WebUI CfgReporting menu should be disable for ZiGate
- [Technical] -  do not dedpuplicate on ZCL has several frames could be part of one transaction
- [Hardware] -  re-align the ZLinky configuration to comply with what the device returns during a read configuration reports
- [Technical] -  Reverse Proxy compatible WebUI (#1246)
- [WebUI] -  Put the WebUI under a root /z4d instead of / This will allow reverse-proxy via sub-folder and in such open only 1 port to reverse-proxy domoticz and WebUI

## 17  May 2022 - stable6 - 6.1.005

- [Hardware] - SonOff Mini Relay No Neutral
- [Technical] - upstream (zigpy related) update
- [Technical] - handling Default Response (zigpy)
- [Hardware] - Certification of Hue White and Color Ambiance A60 E27, Model LCA001
- [WebUI] - add Web UI menu to Custom UI
- [Hardware] - Bitron siren

## 15 April 2022 - stable6 - 6.1.004

- [Hardware] - Profalux MOT C1Z06F
- [Technical] - WebUI event management NetworkDevices
- [Hardware] - LUMI lumi.switch.n1aeu1 WS-EUK03

## 5 April 2022 - stable6.1.003

- [Technical] - Make plugin working on Windows system
- [Technical] - Rely on requirements.txt for python modules installation

## 3 April 2022 - stable6.1.002

- [Issue] - Fix potential issue around Firmware decoding, and rest-api.
- [Technical] - If plugin not started after 120s, then stop

## 1 April 2022 - stable6.1.001 ( Zigate, Zigate+, TI CCxxxx ZNP, Silicon Labs EZSP)

- [Technical] - relying zigpy libraries for none Zigate Coordinators
- [Hardware] - Enable Texas Instrument Coordinator based on zigpy-znp library
- [Hardware] - Enable Silicon Labs Coordinator based on zigpy bellows library
- [Technical] - Enable analytics information from WebUI
- [Hardware] - Moes Curtain Switch calibration
- [Hardware] - Moes Siren without temp/humi sensors
- [Hardware] - New Lumi remote switch b28ac1
- [Hardware] - Tuya plug \_TS3000
- [Hardware] - Enable calibration for MOES Thermostat
- [WebUI] - API to getBattery device status
- [WebUI] - Refactoring of the Topology Report. Click on node to get more insights
- [Hardware] - Schneider Shutter/Dimmer NHPBSHUTTER1
- [Hardware] - Tuya garage door
- [Hardware] - Orvibo dry Contact Module CM10ZW

## 23 January 2022  - 5.1.18

- [Issue] - Fix several issues preventing good pairing
- [Hardware] - Orvibo dry Contact CM10ZW
- [Hardware] - Lidle Valve
- [Hardware] - TS004F Scene controller

## January 2022 - 5.1.17

- [Hardware] - New Profalux Blind MOCT-xxxx
- [Technocal] - Several fixes

## 27 December 2021 - 5.1.16

- [Hardware] - Scene controller Tuya TS004F
- [Hardware] - New Aqara Door sensor (Lumi.Magnet.acn001)
- [Hardware] - Tuya Smart all in One ( Lux, Motion, temp, Humi)
- [Hardware] - Config file for Casa.IA devices
- [Hardware] - Danfoss Ally Room Sensor 014G2480
- [Hardware] - Support of Firmware 321
- [Issue] - Fix Config Reporting issue with Frient Temp/Humi sensor
- [Hardware] - Aqara Vibration sensivity can be define on a per device.
- [Hardware] - Enable Wiser TRV to get temperature from external sensor

## 7 November 2021 - 5.1.15

- [Hardware] - Sunricher remote control ZG2858A
- [Technical] - Allow binding on cluster 0300
- [Technical] - Updating Meter when receving summation and not only on instant power
- [Technical] - Finishing TS011 Plug
- [Technical] - Provide REST API for Binding Table and Group binding
- [Technical] - KADRILJ roller blind
- [Technical] - Allow creating groups on battery based device.
- [Issue] - Fixing issues in ZLinky alarm
- [Hardware] - Additional Danfoss parameters for eTRV

## 1 November 2021 - 5.1.14

- [Web UI] - Finishing french translation
- [Hardware] - Additional Moes eTRV Tuya
- [Hardware] - Handling the IKEA TRadfri open/close remote

## 27 October 2021 - 5.1.13

- [Web UI] - Improve Franch translation
- [Hardware] - Support Casa.IA CPC321, 3 lignes monitoring
- [Hardware] - Support Tuya TS001F Plug with metering
- [Technical] - Fix issue preventing correct pairing of Mija Switch

## 25 October 2021 - 5.1.12

- [Technical] - After a Power Off/On make sure to retreive the current status of Switches, Plug, Led and Level Control

## 24 October 2021 - 5.1.11

- [Technical] - After a Power Off/On make sure to retreive the current status of Switches, Plug, Led and Level Control

## 24 October 2021 - 5.1.10

- [Hardware] - Supporting Ikea Tradfri SHORTCUT and Remote N2
- [Hardware] - Danfoss heating TRV. ( Zone and danfoss setpoint)
- [Hardware] - Enabling Legrand emulation mode
- [Hardware] - Supporting ZLinky device
- [Hardware] - Correct calculation of Wiser eTRV valve %
- [WebUI] - New functionalities: Re-creation of Widgets, Reset Mode setting
- [Hardware] - SMaBiT av2019/29Q support ( Siren )
- [Technical] - Fix Metering calculation for Meter widget
- [Hardware] - First support of Accova Taffetas2
- [Technical] - Pairing enhacements

## 05 September 2021 - 5.1.09

- [WebAdmin] - Update of WebAdmin

## 02 September 2021 - 5.1.08

- [Hardware] - Tuya TS0202 PIR Motion Sensor
- [Technical] - Revert changes for reverse-proxy of WebUI on /zigate

## 27 August 2021 - 5.1.07

- [Hardware] - Compatible with ZiGate-Ethernet
- [Hardware] - Fix potential issue with ZiGateWifi
- [Technical] - Speed up the launch of plugin WebUI
- [Hardware] - Certified SonOff TH01 Temp+Humi sensor
- [Technical] - Support up coming Firmware 320
- [Hardware] - Support a new model of CO Heiman Sensor
- [Technical] - get update from pyseria module
- [Technical] - depending on Domoticz version, update immediatly the battery level of all widgets
- [Hardware] - support the Schneider Wiser Thermostat and Thermostat Valve
- [Hardware] - Support Frient Motion sensor
- [Technical] - All setup of Reverse Proxy for the Plugin WebUI
- [Hardware] - Manage Ballast configuration for Legrand Dimmer
- [Technical] Use of logging python module for plugin logs and debug
- [Hardware] New Tuya devices ( Door Sensor, Parkside water timer)
- [Technical] - Move a number of global settings to device specific by using the 'Paramater'

## 23 June 2021   - 5.1.06

- [Technical] - Update of Readme.md to better indicate the way to move from one branch to an other
- [Issue] - ZiGate+ Wifi not starting
- [Hardware] - Tuya DIN Energy counter certfied
- [Hardware] - Tuya/Parkside Smart Water Timer (Lidl), first phase.
- [Hardware] - Gledopto GL-C-007-1ID
- [Hardware] - Tuya Door Sensor TS0203

## 19 June 2021   - 5.1.04

- [Hardware] - Philips Hue Hue White Ambiance GU10
- [Technical] - various fixes

## 31st May 2021  -  5.1.03

- [Technical] - Better management of ZiGate V1 and V2
- [Technical] - Revert Config.Reporting of End Device to a proprer rate

## 26th May 2021  -  5.1.02

- [Technical] - Update the plugin version number
- [Technical] - Enable hw flow control for ZiGate+ ( USB, DIN)

## 24th May 2021  -  5.1.01  (NOT COMPATIBLE with Domoticz 4.xxxx)

- [Hardware] - Update of Danalock configuration
- [Technical] - handling (but not full support) ZiGate+ (V2)
- [Technical] - handling the new OptiPDM firmware for ZiGate
- [Technical] - Handling Extended Error code from NXP stack
- [Hardware] - Partialy support Wiser Thermostat (new generation). Temp and Humi reported. Thermostat setpoint not supported yet.
- [Tool] - Update JennicModuleProgrammer to support Erase EEPROM feature.
- [Hardware] - Support of Tuya SMart Touch 1,2 Gang support
- [Hardware] - Support of Tuya/Moes ZTZ-EU Switch
- [Hardware] - Support TS0042 remote
- [Technical] - Update pyserial embedded module
- [Hardware] - Handle the new Netatmo-Legrand Remote switch with Toggle mode instead of Off/On
- [Hardware] - Manage native Netatmo-Legrand Group Management with Remote Switch
- [Technical] - refactor Network Topology (simply version by default), required siblingDisplay to get full network
- [Hardware] - Integrate Hue Smart Button ( ROM001 )
- [Hardware] - Integrate DYI sensor ( Binary analog cluster)
- [Technical] - Refactor device parameter and make then device specific (instead of global).
- [Hardware] - Integrate Tuya TS0601 Thermostat
- [Technical] - Enable saving plugin databases into Domoticz Database
- [WebAdmin] - Enhancements of the Web User Interface.
- [Hardware] - Add Lora Tap Switch
- [Hardware] - Add Tuya eTRV

**end of Domoticz 4.xxxx support. For above version it is required to have a minimum of 2020.1

## 23 Feb. 2021   - 4.11.17

- [Hardware] - Module AIr Co CAC221

## 03 Feb. 2021   - 4.11.16

- [Hardware] - Lumi Plug MAEU01
- [Hardware] - Lidl led
- [Hardware] - Update of Danalock configuration

## 19 Jan. 2021   - 4.11.15

- [Hardware] - Add Gledopto GL-C-007 as a RGB W
- [Issue] - Fix Gledopto GL-C-009 definition as a Level Control

## 4 Jan. 2021   - 4.11.14

- [Hardware] - Correct the right widget Color Control Widget fo CLA60 RW OSRAM

## 1 Jan.  2021  - 4.11.13

- [Hardware] - Support Tuya Water leak sensor
- [Hardware] - Support of Legrand Teleruptor
- [Hardware] - Support of Sonoff ZB Mini switch
- [Hardware] - Support Idinio foor dimmer

## 18 Dec. 2020   - 4.11.12

- [Hardware] - New eTRV Tuya
- [Hardware] - Better management of Battery level for SonOff devices ( NX-4911 Manufacturerd by Revolt )
- [Hardware] - Fix some issues related to the FIP mode of Schneider Wiser HACT

## 27 Nov.  2020  - 4.11.11

- [Hardware] - Handle the behaviour of the Legrand shutter when firmware above 0x1a

## 5 Nov.  2020  - 4.11.9

- [Hardware] - Add Heiman RC-EF-3.0 remote.

## 24 Oct.  2020  - 4.11.8

- [Hardware] - ENKI-LEXMAN Bulb ( Leroy Merlin)
- [Hardware] - INNR SP 120 Plug ( Instant Power, Voltage, Current reporting)
- [Hardware] - Schneider 1 Gang Shutter

## 15 Oct.   2020  - 4.11.7

- [Hardware] - Various fixed for Heiman remote device.

## 29 Sept. 2020  - 4.11.2

- [Issue] - Spelling mistake for lumi.sensor_switch label in French
- [Issue] - Comply with Zigbee standard as regards to configure reporting of Data type >= 0x30 ( #697 )
- [Technical] - Re-factor the Read attribute loop in pairingProcess
- [Issue] - fix potential issues of unbound local variables
- [Technical] - add decoding attributes for cluster 0x0204
- [Issue] - fix issue in ReadAttribute preventing to read all attributes, and using manufacture code.
- [Issue] - revert black formatting of Transport
- [Improvement] - send a notification to Domoticz Notification widget when a device announcement is received.

## 27 Sept. 2020  - 4.11.1 (Supporting Firmware 3.1d)

- [Technical] - Implement a full SQN management and Synchro based on firmware 31d
- [Technical] - By default use NOACK ZCL command if response is expected. Other commands are send with ACK
- [Technical] - Bind and ConfigureReporting based on SQN
- [Hardware] - SonOff devicess
- [Technical] - Disable automatic start of Network Topology and Interferences reports
- [Technical] - Follow Device Annoucement protocol (Rejoin)
- [Technical] - Replace RSSI related label to LQI
- [Hardware] - Integrate new Heiman Sensors ( Smoke and CO)
- [Issue] - Fix an issue related to pairing of IAS devices
- [Hardware] - Suport of Wiser Thermostat + HACT + VACT eco-system (simulating Wiser Hub)
- [Hardware] - Support Danalock device
- [Technical] - Support Zigbee Polling Control
- [Technical] - Measure Reacting time and Processing time
- [Hardware] - Support Legrand Manufacturer Specific Cluster 0xfc01 (firm 31d)
- [Technical] - Support the Firm 31d Hybrid mode
- [Technical] - Support sending Read Attribute and Write Attribute in Raw mode
- [Technical] - Full review of use of ACK or not when sending command
- [Technical] - Firm 31d - implement 0x8110 accordingly to the new change
- [Technical] - Implement Multi-Threading capabilities (not enabled on 4.11 )
- [Hardware] - Danfoss eTRV
- [Hardware] - Tuya
- [Hardware] - ZigLight
- [Hardware] - LUMI WXKG06LM and WXKG07LM b186acn02/ b286acn02
- [Technical] - Web UI enhancement ( Bind/Unbind, Enable PowerOn after Off/On)
- [Technical] - Handle for LUMI tag and so decode more informations
- [Hardware] - SmartThings outlet
- [Hardware] - SONOFF Switch
- [Hardware] - Integration of the Heiman Remote Control RC-EM ( firm 31d)
- [Hardware] - Heiman Remote Control RC-EM ( 4 buttons )

## 24 Aug 2020 - 4.9.5

- [Technical] - Don't warn in case of Firmware 31d

## 21 June 2020 - 4.9.4

- [Hardware] - Certified Xiaomi Smart Socket EU Plug ZCZ04LM

## 14 June 2020 - 4.9.3

- [Technical] - Livolo parameter
- [Technical] - Improvement Schneider

## 8 June 2020 - 4.9.2

- [Technical] - Smooth pairing for Schneider devices
- [Issue] - Do not poll battery based devices
- [Issue] - Require plugin restart after enabling Reset Read Attribute or Group Management
- [WebAdmin] - Security fixes

## 5 June 2020 - 4.9.1 (Last release supporting Firmware below 3.1c)

- [Technical] - Ready for PDM on host.
- [Technical] - Scrip for PiZiGate on Fedora distribution
- [Technical] - Provide Firmware
- [WebAdmin] - User Interface Optimisation
- [Hardware] - Support Schneider Wiser Thermostatic Valve
- [Technical] - Allo device to device bindings via Web Admin Interface
- [Technical] - Revise Strategy for OTA device firmware update. Provides only way to retreive/pull the firmware
- [Technical] - Handle OTA Firmware update for LEDVANCE, Philips, Legrand ( would require 3.1d Zigate)
- [Technical] - Log mecanishm for the plugin (all Logs save under Logs folder)
- [Technical] - Refactor a number of Modules
- [Hardware] - Provides a number of additionnal Devices
- [Hardware] - Implementation of BSO profalux
- [WebAdmin] - Update Translation for French and Dutch
- [Technical] - Implement a Reset after delay of the Switch Selector (push button)
- [Hardware] - Support of Schneider sWiser, HACT and Thermostat.
- [WebAdmin] - Debug menu move to Tools
- [WebAdmin] - Allow to enable pairing on one specific router
- [Technical] - Full rework/refactor of Group Management. Allow real time Group creation/edition/removal

## 22 February 2020 - 4.7.5

- [Hardware] - More Device Configuration

## 18 February 2020 - 4.7.4

- [Hardware] - Update a number of device configuration

## 14 February 2020 - 4.7.3

- [Issue] - Fix issue when Window Covering device exist
- [Issue] - Re-enable configureReporting split Atrribute by attribute
- [Issue] - Check the validity of Temp and Humidity

## 12 February 2020 - 4.7.1

- [Issue] - Using wrong ClusterId for 0201 read attribute
- [Issue] - Fixing binding information

## 8 February 2020 - 4.7.0

- [Hardware] - Update of IKEA Tradfri firmware
- [Technical] - better management of APS Failure, network transmission
- [Technical] - speedup the process to get Powered Devices with a correct Health state
- [Technical] - Consider Health 'Non rechable' as a dead device, and do not process them anymore.
- [Technical] - Implement the possibility to setup the PowerOn after device PowerOff/Off (supported by Philips)
- [Technical] - Handle ZHA1.2/Pluzzy Firmware
- [Technical] - Handle Pluzzy devices - Temp/Humi is working for now.
- [Technical] - Transfert of GitHub repository
- [Hardware] - Certify Tuya Door contact
- [Hardware] - Certify Konke KIT Pro ( Multi Function switch, Door contact, Temp/Humi Sensor, Motion sensor)
- [Technical] - New way to restart plugin.
- [Hardware] - BITRON Home devices ( Door sensor )
- [Hardware] - BITRON Home devices ( Motion sensor )
- [Hardware] - BITRON Home devices ( Plug )
- [Hardware] - Centralite Door Sensor
- [Hardware] - Zemismart Blind and Shade. New way of handling widget creation (used ProfileID/DeviceID)
- [Technical] - Using command 0x47 to remove device
- [Hardware] - Livolo Switch
- [Hardware] - Manage Legrand devices. Use Legrand cluster to enable features.
- [Web Admin] - Possibility to delete unconsitent devices ( in Device Management)
- [Web Admin] - On demand command (adHoc) offer the possibility to send Zigate command to paired devices
- [Hardware] - INNR RC 110 remote command - Phase 2 ( widget creations for Scenes and Lights mode.
- [Technical] - Allo input of port number of Web Admin, will allow multiple zigate on 1 Domoticz instance
- [Hardware] - Tuya Temp/Humidity sensor
- [Technical] - Force polling after a Group update
- [Technical] - Improve group scan when Adding/Updating/Removing a group device
- [Technical] - Report Battery voltage if any to Voltage widget
- [Hardware] - TRADFRI bulb E27 WW clear 250lm
- [Technical] - Reduce priority of Topology and Energy scanner
- [Technical] - Speedup the Xiaomi pairing/provisioing process
- [Technical] - Able to set PowerOn after a powerOff ( 0 for Off, 1 for On, 255, for previous state), Works for devices able to handle it. (Legrand, Philips)
- [Technical] - Friendly Provisionning
- [Technical] - Management of Zigate Blue Led. No need to restart plugin. Action taken immediatly from settings
- [Technical] - Implement pingDevice policy (parameters pingDevices, pingDevicesFeq) . Ping every 3600s and once at plugin startup. The ping is much lighter than using the polling
- [Technical] - Implement a way to force device status after command initiated. ( forcePollingAfterAction )
- [Technical] - New way to manage Certified devices and make custom way to Bind and configure reporting
- [Technical] - When Device in Left status, then Timeout
- [Hardware] - LEDVANCE SMART+ INDOOR PLUG
- [Hardware] - Schneider Wiser S-Meter, Plug, Actionneur
- [Technical] - Split code and extract Legrand and Schneider to dedicate module
- [Technical] - Makes configure reporting (with multiple attribute)
- [Technical] - Manage Meter when not Current Summation, and makes Current Summation works for Salus, Legrand
- [Technical] - Refactor the way Device configrations are managed, and dedicate one json per Model
- [Technical] - Introduce ClusterToBind, ConfigureReportig and ReadAttributes pragma to configuration model
- [Technical] - Fully compliant with firmware 3.1c

## 31 July 2019  - 4.5.0 ( Web User Interface ) <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.5.0>

- [Technical] - Web Server Class
- [Technical] - New way of managing PluginConf/Parameters, in order to be managed from UI.
- [Technical] - Full re-factory of Network Toplogy scanner
- [Technical] - Full re-factory of Network Energy Level scanner
- [technical] - Topology and Energy Level scan are now automaticlay started a launch of plugn + 120s, and then will be trogger manually by Web Interface
- [Technical] - enable live debug switch (with nwkid filtering) from the Web Admin Interface
- [Technical] - Refactor the Read Attribute mechanism. Enable Polling parameters for ON/OFF and LvlControl from the User Interface or Configuration file
- [Technical] - Implement ReJoin capabilities. When a device is sending a un-expected Leave (not following a remove).
- [Technical] - Refactor logFORMAT
- [Hardware] - Certify WXKG11LM (up to 4 clicks), Warning Device HEIMAN
- [Technical] - Refactor the PiZigate setup
- [Technical] - Tools to get PiZigate running on Fedora distribution
- [Technical] - Plugin version and Firmware Version check. Will required Internet access (which is currently enable by default in PluginConf)
- [Technical] - Allow debug Match with several device address
- [Technical] - decode more Attribute for Cluster 0x0006
- [Hardware] - Support of INNR RC110 remote command (required 3.1a firmware) - Phase 1
- [Technical] - Admin Interface in French ( Thanks to @martial83 )
- [Technical] - Admin Interface in Dutch ( Thanks to @gemies )
- [Hardware] - Certified Müller-Licht 44062 Bulb
- [Hardware] - Certified Philips LTW013 bulb
- [Hardware) - Make the Ikea Tradfri Switch ( On/Off ) capable to send multiple On
- [Hardware] - Certified CC2531 (lumi.router ) router
- [Technical] - Introduce auto-check of firmware/plugin version
- [Technical] - Enhance piZigate support
- [Technical] - Full compliance with firmware 3.1a

## 27 May 2019 - 4.3.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.3.0>

- [Enhancement] #419 Better versioning of DeviceList (restricted to 12 versions by default)
- [Hardware] #421 - Integrate the new Aqara switch with gyroscope
- [Hardware] - Add group management (cluster 0x0004) to Aqara Switch with Neutral
- [Hardware] - Add Aqara Switch with Neutral (one button)
- [Technical] - Make a configure reporting on Main powered devices on a daily basis
- [Technical] - Ping enhacement
- [Hardware] - Xiaomi relay ( lumi.relay.c3acn01 )
- [Technical] - Simplify ConfigureReporting
- [Technical] - Do ReadAttributes only for supported attributes.
- [Hardware] - Xiaomi Aqara Switch ( lumi.ctrl_86plug.aq1)
- [Technical] - Fancy log of Cluster during inclusion of new device
- [Technical] - History of DeviceList limited to 12 version by default
- [Issue] - Fix an issue with lumi.ctrl_neutral1
- [Hardware] - Make the Ikea ON/OFF switch able to send multiple Off/On, require a new pairing
- [Technical] - Better presentation of Cluster when doing a pairing
- [Technical] - Do ConfigureReporting on daily basis
- [Technical] - use the result of Attribute List from the end device
- [Technical] - Fix issue in Topology/LQI report
- [Technical] - Create a Report folder to store reporting ( LQI, Nwk Interference) reports.
- [Technical] - APS Failure management + reporting

## 19 May 2019 - 4.2.3 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.2.3>

- [Issue] Wrong battery calculation for Xiaomi devices.

## 05 May 2019 - 4.2.2

- [Issue] Fix a problem when creating a device and there is no Model associated.

## 30 April 2019 - 4.2.1

- [Technical] Disable APS failure reporting. If still want to use it, you can enable it enableAPSFailurereporting in PluginConf.txt

## 24 April 2019 - 4.2.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.2>

- [Enhancement] Over-The-Air firmware upgrade of main powered Ikea/Tradfri devices (so far only firmware publicaly available)
- [Enhancement] In case of communication failure between Zigate -> Device, triggering TimeOut flag on Domoticz Device widget.
- [Enhancement] Update device only in case of batterly level changes and not SignalLevel in order to reduce the notification system.
- [Technical] Start using 0x8702 messages
- [Hardware] #392 - Handle long press release on Aqara remote switch (Small square one with one round button)
- [Technical] 0xffff reserved short address
- [Technical] refactor ZigateRead code.
- [Technical] Add few more attributes for cluster 0x0000 (read attribute)
- [Enhacement] Allow Domoticz device update for Motion sensor if motion is detected.
- [Issue] Correct Group Level calculation for shutter/blinds
- [Issue] #383 - fixing and allowing index on one digit.
- [Issue] #384 - Handling 0xff02 Xiaomi attribute for cluster 0x0000 and decoding what is inside.
- [Technical] Refactor readClusters dispatch
- [Technical] New parameter Extended PANID . After an Erase PDM, the Zigate can start on a specific Extended PANID
- [Issue] #402 - Transport resilience, make sure that \_sendData is processing only Hexa Bytes.
- [Issue] #408 - If the Domoticz version is not at the right level, still update lastseen information in Plugin Database.
- [Issue] #410 - Transport resilience, make sure that we get at least 6 bytes when processing an incoming message.
- [Hardware] #406 - add Xiaomi lumi.ctrl_ln2.aq1
- [Issue] #405 - On a long run it might happen that device git a new ShortId, in such case, the Group table must be updated consequently.
- [Technical] - Review the Debuging mode at plugin start, so they are only relevant.
- [Technical] - Review and improve APS Data Failure handling (Decode8702).
- [Hardware] - Ikea Tradfri remote Switch On/Off
- [Hardware] - Ikea Tradfri Motion sensor
- [Technical] - Fix several issues in group Management, when you trigger a full group scan and some devices have been removed .
- [Issue] #318 - Use Model name or Nickname when creating a Domoticz widget.
- [Hardware] - Handle lumi.ctrl_neutral1 / QBKG04LM device
- [Issue] #414 - Plugin will switch GPIO to RUN mode at plugin start

## 05 April 2019 - 4.1.4 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.1.4>

- [Issue] #395 - PI doesn't stay as Model .

## 04 April 2019 - 4.1.3

- [Issue] Strange error in heartbeat self.self ...

## 30 Mars 2019 - 4.1.2

- [Issue] #390 and #389 - Integrate those 2 Pull Requests

## Mars 2019 - 4.1.1

- [Issue] #383 - fixing and allowing index on one digit.
- [Issue] #384 - Handling 0xff02 Xiaomi attribute for cluster 0x0000 and decoding what is inside.

## 12 Mars 2019 - 4.1.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.1.0>

- [Technical] Full refactor of Discovery and Enrolement process
- [Issue] Make the possibility to use a PluginConf per HardwareID #271
- [Issue] Make Motion Resetdevice customizable via a PluginConf parameter #270
- [Enhancement] Add Clock and Anti-clokc rotation tabs for XCube. This will require a remove and re-inclusion of the device #282, #281
- [Enhancement] Discover group membership from each main powered devices which also have cluster 0x0004
- [Hardware] NEXBANG Wireless Door Windows sensor Alarm Home WIFI Security Door (#287)
- [Hardware] ZIPATO smoke detector
- [Hardware] IAS Zone enrollement
- [Enhacement] Group Management (auto-discovery of existing group set via remote controller)
- [Enhacement] Zigate Status Widget (Measure section) ( Ready, Enrollement, Busy )
- [Technical] At startup when loading the ListOfDevice, do not load UNKNOW devices.
- [Enhacement] Zigate Notification Widget (measures section) to display plugin notification
- [Technical] Configurable plugin folders ( Data, Zdata, reports, www/templates )
- [Technical] Configure by default the ZigBee Channels (recommended for Europe
- [Hardware] Improve 2018 Xiaomi wireless sitches with 3 states per button ( lumi.remote.b286acn01, lumi.remote.b186acn01)
- [Technical] Remove the use of random
- [Technical] Ping <-> Zigate. In case of connectivity failure, reConnect
- [Technical] re-factor the ReadAttributes request in Hearbeat in order to avoid peak of load.
- [Technical] Restructure python modules and classes, in order to have a much cleaner plugin home directory
- [Technical] re-factor the ConfigureReporting in order to avoid peak of laod
- [Technical] Profile the possibility to configure the location of Data, Config and Report files. See PluginConf Documentation on Wiki
- [Hardware] Implementation of Thermostat in order to handle Eurotronic Spirit Zigbee ( Temp sensor, Setpoint )
- [Enhacement] Aqara Cube will get 2 Widgets , one Switch selector and one Text widget. The Text widget will get the Cube rotation Angle notification.
- [Enhacement] Aqara Cube improvement in terms of responsivness
- [Technical] Implement TX Power feature from firmware 3.0f.
- [Technical] Implement the possibility to switch off the Blue led from firmware 3.0f.
- [Hardware] Manage IKEA Tradfri Remote controller. Create a selector switch for the device and then capture remote event (if Zigate associated to the group)
- [Technical] Move config file to Conf directory
- [Technical] Live data as DeviceList and GroupList will be in Data folder
- [Enhacement] Workaround the domoticz issue as regards to Temperature and Baro sensor adjustement and make it happen (only for Domoticz version > 10355)
- [Issue] - #348 Status of Tradfri/Hue bulbs after Main power Off/on
- [Technical] - Allow the possibility to set the Certification compliance between CE and FCC
- [Issue] - #275 User Domoticz Accept New Hardware to set Zigate in Permit to join or not (only for Domoticz version > 10355)
- [Technical] - Make DeviceConf json compliant
- [Hardware] - Accept Philips Motion sensor (indoor and outdoor models)
- [Technical] - Make 4.1 compatible with Stable 4.9700 and Beta > 10355. This makes 4.9700 got some limitations. ( No Temp/Baro adjustement, old fashon Permit To Join)
- [Enhacement] - Use the Domoticz device Off Delay for motion sensor.
- [Enhacement] - Allow from the plugin menu to force a Group scan/discovery
- [Enhacement] - Disable by default the polling information. You need to set enableReadAttributes to 1 in PluginConf.txt to for the polling.
- [Technical] - Rename forceReadAttributes and forceConfigureReporting into resetReadAttributes and resetConfigureReporting
- [Hardware] - Certify the OSRAM SMart Plug device
- [Hardware] - Able to recognize Livolo double switch and be able to command it. (more test to be done on the state reporting). Also firmware must handle the Livolo Zigbee implementation to get stability.
- [Hardware] - Implementation of Legrand shutter/Window covering. ( On and Off command works).
- [Technical] - Lux calculation for non-Xiaomi devices.
- [Technical] - Transport statistics are now stored on a reporting file, for further analysis.
- [Technical] - When groups are ready report into GroupList-xx.json
- [Technical] - if allowed rebind_clusters when receiving a Device Annoucement
- [Technical] - #347 If you add the Tradfri remote 5 buttons (which was previously paired with Touchlink) to the group, the Left and Right buttons will then be activated.
- [Technical] - Use the new Domoticz API requested by us, to update on every incoming message the Device Last Seen in Domoticz.
- [Technical] - Reduce the LastSeen update to every 5' in order to avoid too much load on the IO

## 14 January 2019 - Version 4.0.7

- [Issue] Fix #322 / Power/Meter reporting not working for Xiaomi Smart Plug

## 03 January 2019 - Version 4.0.6

- [Isssue] Remove usage of random

## 27 December 2018 - Version 4.0.5

- [Issue] Negative temperature not correctly reported for Xiaomi Sensor

## 15 December 2018 - Version 4.0.4

- [Issue] #291 , wrong decoding of Cluster Out frame in 0x8043

## 13 December 2018 - Version 4.0.3

- [Hardware] Handle new Aqara switches WXKG03LM and WXKG02LM

## 09 December 2018 - Version 4.0.2

- [Issue] #278 , make the plugin windows compatible
- [Issue] #279 , test if ZDeviceID before trying o convert it to an int

## 08 December 2018 - Version 4.0.1

- [Issue] #272
- [Issue] Correct the Selector tab label for the Double Button swicth
- [Issue] When receiving a leave message , if the object is not 'removed' then request a rejoin

## 02 Decembre 2018 - Version 4.0.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/4.0.0>

- [Technical] New Zigate Transport layer  ( ZigBee compliant with retransmission in case of missing data, bit also a agressive algorithm.)
- [Technical] Creation of PluginConf class to manage the PluginConf.txt file
- [Technical] Refactor the inclusion/discovery and domoticz widget creation
- [Enhancement] Automaticaly handle Bulbe ColorMode in order to create the corresponding Widget WW, RGB or LED
- [Technical] Manage ConfigureReporting and ReadAttributes errors in the way that we do not ask anymore.
- [Hardware] Salus SP600 plug (power reporting will required a firmware update of Zigate)
- [Hardware] WXKG03LM Aqara wireles switch single button (using Cluster 0x0012)
- [Enhancement] Improve stats report at plugin exit
- [Hardware] Adding more IKEA Tradfri bulbes
- [Enhancement] Adding one more parameter in DeviceConf 'ColorMode' to define the type of Bulbe colormode.
- [Enhancement] When commissioning is over and the Domoticz device is created, ZLL device will blink
- [Issue] In case the Domoticz widget creation failed, plugin test the return of the Create() and in case of error report in the log
- [Issue] Fix some potential problem when receiveing and empty EP
- [Issue] Fix a potential issue when requetsing a Configure reporting on an non-ready cluster
- [Enhancement] Introducing a PluginConf parameter for tracking readCluster incoming message
- [Technical] reducing log level, and reducing Debug level
- [Enhancement] Elaborate the correct Color widget based on Color Mode and ProfileID/ZDeviceID
- [Technical] Filtering out Commissiong ProfileID/ZDeviceID
- [Hardware] Certification (@d2e2n2o) of XCube, lumi.sensor_switch.aq2, lumi.sensor_86sw1, lumi.sensor_86sw2, lumi.ctrl_ln2, TRADFRI bulb E27 WS opal 950lm, TRADFRI control outlet
- [Technical] Set the frequency of Network test to hourly
- [Enhancement] When stoping the Plugin , Transmission statistics will be print out
- [Technical] Introduce a Constants file.
- [Enhancement] #266 send identify message when completing the commissioning and get devices created.
- [Enhancement] Get async status of switches and plug
- [Enhancement] Get async Level of Level Control devices
- [Technical] Use IEEE instead of Network addresses in Domoticz
- [Technical] Don't store any plugin informations in Domoticz. All plugin infos are now in DeviceList
- [Issues] Able to manage 2 Zigates on the same Domoticz instance. The DeviceList file will be identified by the HardwareID (plugin instance in Domoticz)
- [Technical] Decode Device node descriptors information like Manufacturer, Power Source, Response When Idle ....
- [Technical] Manage Leave message from device
- [Hardware] Aqara Wall Switch LN (Double) Aqara 230 double switch, double fire switch (QBKG12LM))
- [Hardware] Aqara Motion sensor / Vibration sensor
- [Technical] Network Topology report based on LQI request.
- [Technical] Better management of Temp/Hum/Baro sensor with very basic forcast and Air quality
- [Technical] Randomize the time when Read Attribute Req will be sent. This will distribute the load of those recurring tasks.
- [Technical] Implementation of Configure Reporting
- [Technical] Implementation of bind and unbind commands ( needed for Configure reporting)
- [Enhancement] Configure Reporting enabled by default on Clsuter 0x0006 , 0x0008, 0x0702
- [Technical] Implementation of Send Signal to get the Device visible. (if available)
- [Enhancement] Implement Software Reset of Zigate - Called at startup if enable in the Plugin menu
- [Hardware] Xiaomi Plug - enabling power and meter reporting
- [Technical] control of Command versus status response
- [Technical] control of SQN on messages from battery powered devices. In case of out of sequence a message is logged
- [Technical] improving loading of Domoticz devices into self.ListOfDevices
- [Technical] implementing DomoID to track the deviceID at creation time (which is the reference in Domoticz DB. This is in planning of managing devices coming with a new saddr
- [Issue] fix problem created during #78
- [Hardware] enable plug-switch update when receiving 0x000/ff01 cluster
- [Technical] Upgrade to Zigate V2 data structure and store in domoticz.db ( would required latest Domoticz Beta version to work )
- [Technical] Change TypeName to ClusterType in the Zigate structure.
- [Technical] Serialisation of zigate cmd based on sendDelay paramater available on PluinConf.txt - set by default to 1s
- [Technical] Remove unecessary charaters sent in case of Wifi transport
- [Technical] Enable/Disable login Discovery Process information. The purpose is to keep in a dedicated file all informations captures during the discovery phase. This will allow us to work on new -un certified - devices.
- [Issue] - Handle Leave message
- [Issue] - When you remove a device in Domoticz, we remove the entry in the Plugin, but we don't remove the device in Zigate, yet.

## 12 September 2018 - 3.0.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/3.0.0>

Mainly a technical version in order to split the code in pieces.

- Code split
- Bug fixing

## 8 September 2018 - 2.4.0 <https://github.com/sasu-drooz/Domoticz-Zigate/releases/tag/2.4.0>
