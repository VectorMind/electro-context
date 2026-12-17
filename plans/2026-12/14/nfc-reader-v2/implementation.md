Status: Closed

Closed 2026-12-17 at the owner's request. The enclosure is ready to print. Remaining bench and fit checks need no code change. Reopen on demand.

# NFC reader V2 implementation

2026-12-14. Recorded the photo-based component identification, two switch options, wiring sketch, placement sketch and bench measurements to collect in the [V2 working record](../../../../projects/nfc-reader/version-2.md). Charger pin behavior and ratings come from the manufacturer documentation. The local firmware checkout `dabf8ec` establishes the PN532 pin map and the existing BLE build profile.

Physical work is pending. The battery specifications and polarity, ESP32 regulator headroom, PN532 I²C levels, switch behavior, runtime and NFC range with the pack installed all require bench evidence.

The SuperMini harness now uses GPIO4 SDA and GPIO3 SCL. The wiring sketch and [device specification](../../../../projects/nfc-reader/spec.md#v2-battery-prototype) match the displayless [firmware profile](../../../../../../ESP32Home/nfc-reader/specification/reader.md#esp32-c3-supermini-v2-profile). The BAT pad has no sense wire in this build.

Sketched three box layouts and an open fit fixture from the owner's assembled and spread-out photos. The compact stack was selected for the first fit.

Recorded the owner's [compact fit measurements](../../../../projects/nfc-reader/enclosure/measurements.md), including the pouch and charger hole pattern.

Built the initial 3D fit trial in the device cache with Build123d 0.11.1. Both STEP parts reimported with matching volume. Each STL is a single watertight solid with the expected bounds and volume within 1% of its CAD solid. The 12-envelope GLB reopened successfully. CAD checked the installed shelf, straight battery lift and measured slider sweep for interference.

2026-12-15. Checked a previous roofed switch pocket and side-entry keeper in CAD. All three printed-part meshes were watertight and the STEP volumes matched on reimport. The GLB reopened with 13 parts.

Built and checked a one-piece coupon for the earlier switch. The current [two-part enclosure layout](../../../../projects/nfc-reader/enclosure/archive/01-v2-box.md) uses the smaller winged switch on the left with a 10 mm sideways gap to the charger PCB. It aligns the reader and battery at the right and places the battery on the bottom cover. The tighter wing slots, shallow V guides and revised two-part shell are pending CAD and physical fit.

Built the [two-part fit model](../../../../projects/nfc-reader/enclosure/archive/01-v2-box.md) in the device cache. Three top-shell contact pads meet the pouch margins at nominal size. The gap is 6.3 mm from the pouch to the PCB and 5.3 mm to the reported V2 solder envelope. Both STL files are watertight and the STEP volumes match on reimport. CAD checks passed for the cover approach, nut and switch insertion, battery removal and PN532 screw access. Physical fit and read tests are pending.

Rebuilt the [current enclosure](../../../../projects/nfc-reader/enclosure/archive/01-v2-box.md) as an upright-loading bottom tray with a removable top tap lid. The battery goes in first. The reader seats above it on three supports and an upward nylon screw. Two bottom-access M3 screws engage captive nuts in the lid. Both parts round-tripped through STEP and exported as watertight STLs. CAD verified the insertion and lid paths and the 5.3 mm gap to the reported V2 solder. Physical fit and screw-head dimensions remain to be checked.
