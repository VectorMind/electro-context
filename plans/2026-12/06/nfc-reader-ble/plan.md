# NFC reader over USB and Bluetooth LE

Android currently stops the USB reader in `MainActivity.onStop()`. The owner observed that it sometimes takes a cable replug to get scans again. The failed reopen has not been captured on the handset.

- Firmware owner `C:/dev/ESP32Home/nfc-reader`. Add the `esp32c3_ble` build with the existing USB console and a discoverable Manta GATT service. Route the existing PN532 presence transitions to both transports.
- Android owner `C:/dev/ESP32Home/nfc-reader-android`. Let a foreground reader service own reader connections, scan recording and playback. Prefer USB when open and keep BLE available for failover. Use state reads on reconnect and prevent a held tag from playing twice during a switch.
- Exit checks. Build both firmware variants and the Android app. On the A13, scan a Jewel tag and a long Type A UID over both transports. Verify one tap per presentation, including USB detach while the tag is held, screen lock, background switching and BLE range recovery.

## BLE contract

The advertising service UUID is `9a7ec300-1d3f-4d19-8b31-d2d3117acf60`. The characteristic `9a7ec301-1d3f-4d19-8b31-d2d3117acf60` supports read and indications. The Android central enables indications on its CCCD and reads the current value after subscription, then again when switching from USB to the standby BLE link.

| Byte offsets | Meaning |
| --- | --- |
| 0–3 | Unsigned revision, little endian, initialized to zero on boot |
| 4 | Type A UID length, 0, 4, 7 or 10 bytes |
| 5–14 | Type A UID in reader byte order, zero-filled beyond its length |
| 15 | Jewel UID length, 0 or 4 bytes |
| 16–19 | Jewel UID in reader byte order, zero-filled when absent |

The firmware queues up to 16 snapshots for indications. A backlog can drop an older transition, while a read returns current presence. The BLE sender runs separately from NFC polling. Test one Manta within discovery range.

[Implementation and build results](implementation.md)
