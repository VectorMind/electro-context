# NFC reader V2 battery prototype

Build a battery-powered NFC reader around the pictured 2000 mAh pack, charger/5 V boost, ESP32-C3, PN532 and slide switch. Use the [V2 working record](../../../../projects/nfc-reader/version-2.md) at the bench. Inputs are the owner's 2026-12-14 component photo, the V1 hardware measurements, the supplier references linked in the working record and the BLE firmware checkout.

Expose only the charger USB-C. Compare a battery under the PN532 with a battery beside it. Leave enclosure work until the soldered harness and RF fit are measured.

## Exit checks

- Confirm pack polarity, protection and charge limits, and verify OFF charging and stable startup. Measure OFF current and use it to settle the choice between charger EN shutdown and a battery-positive cutoff.
- Verify PN532 supply and I²C levels, then capture BLE-connected tag scans, current in typical use and a run from full charge to cutoff.
- Measure footprints, connector and mounting clearances and the wired stack. Compare NFC range on the same tag and test face. Record the chosen layout and dimensions as inputs to the enclosure project.

[Implementation and bench status](implementation.md)
