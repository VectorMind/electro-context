Status: Open

# NFC reader V2 implementation

2026-12-14. Recorded the photo-based component identification, two switch options, wiring sketch, placement sketch and bench measurements to collect in the [V2 working record](../../../../projects/nfc-reader/version-2.md). Charger pin behavior and ratings come from the manufacturer documentation. The local firmware checkout `dabf8ec` establishes the PN532 pin map and the existing BLE build profile.

Physical work is pending. The battery specifications and polarity, ESP32 regulator headroom, PN532 I²C levels, switch behavior, runtime and NFC range with the pack installed all require bench evidence.

The SuperMini harness now uses GPIO4 SDA and GPIO3 SCL. The wiring sketch and [device specification](../../../../projects/nfc-reader/spec.md#v2-battery-prototype) match the displayless [firmware profile](../../../../../../ESP32Home/nfc-reader/specification/reader.md#esp32-c3-supermini-v2-profile). The BAT pad has no sense wire in this build.
