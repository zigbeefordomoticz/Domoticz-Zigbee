Manufacturer code 0x1141 is used by Tuya, and by several brands built on Tuya or Telink modules.

WARNING: Tuya uses the same image type (0xD3A3) for unrelated products: dimmers, plugs,
breakers, TS0601 devices... The firmware file does not say which product it is for, and the
wrong one can make a device unusable.

- Check that the file is listed for the exact manufacturer name of your device (_TZ3000_...,
  _TZE200_...) at https://github.com/Koenkk/zigbee-OTA
- These files are never installed automatically, even with autoServeOTA. Select the file and
  the device in the WebUI, Admin > Firmware.
- The plugin refuses a file that the online index lists for other devices only. It cannot
  check a file that is not in the index, nor any file without Internet access.

Make sure that the folder has only the README.md file and Firmware files.
