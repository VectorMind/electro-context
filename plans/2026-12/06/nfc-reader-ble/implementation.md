Status: Closed

Closed 2026-12-17: implemented and BLE scans verified on the A13. The USB transport belongs to the deprecated V1 reader, and V2 continues on BLE in nfc-reader-v2.

# USB and BLE implementation

**Implementation** Done for the firmware and Android prototype. **Validation** Partial, both firmware environments and the Android debug APK build, Android JVM tests pass, and the app cold-launches on the A13. **Deployment** Owner reported flashing the ESP32. The APK upgrade succeeded over ADB on the A13.

- Firmware `esp32c3` and `esp32c3_ble` built with Espressif 32 6.12.0, Arduino-ESP32 2.0.17, PN532-Arduino 1.1.0 and U8g2 2.36.15. The BLE application uses 1,001,730 bytes of the standard 1,310,720-byte app slot. Upload `esp32c3_ble` from the firmware repo for the dual-transport image.
- Android `:app:testDebugUnitTest :app:assembleDebug` passed. The new JVM tests cover the mixed-mode BLE payload, 4-, 7- and 10-byte Type A UIDs, the 4-byte Jewel UID, leading zeros and rejected frame lengths. The APK is at `android/app/build/outputs/apk/debug/app-debug.apk` in the Android repo.
- After Nearby devices access was granted on the A13, ADB confirmed Manta GATT service discovery and the app displayed **Bluetooth connected**, two session taps, one unique UID and **Tag removed**. Locked-screen playback, USB retention when switching apps, BLE range recovery and USB-to-BLE handoff are still open. Power the reader from an independent supply when checking wireless operation.
