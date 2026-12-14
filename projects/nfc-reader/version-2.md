# NFC reader V2 · battery prototype

**2026-12-14 · First bench proposal.** The photo shows all five core parts for the first mockup. The only outside USB-C will be the charger input. The ESP32 USB-C faces inward for programming with the assembly open. Build the harness loose, then measure the wired assembly, NFC performance and runtime before designing the box.

| Part | Identification and checks |
| --- | --- |
| Battery | The photo label shows model `3450-1-2000-1S`, 3.7 V nominal, 2000 mAh and 7.4 Wh. Confirm the pack's 4.2 V charge limit, allowed charge current, protection and plug polarity before charging. A mating plug alone does not establish polarity. |
| BerryBase charger and boost | The USB-C, JST-PH, terminal block and `VIN VU D− D+ G BAT 5V EN` markings match the Adafruit bq25185 + TPS61023 board, product 6106. Check the back of the actual board for the charge-rate jumper. [BerryBase listing](https://www.berrybase.de/fr/adafruit-bq25185-ladegeraet-spannungswandler-fuer-akkus-ab-500mah-jst-ph-2-pin-usb-dc-solar-5v-1a) · [Adafruit board photos and pinout](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all) |
| ESP32-C3 | The new no-display board matches the SuperMini-style pin row in the photo. Check the actual board markings and regulator before using its 3V3 output for the reader. [SuperMini reference pinout and schematic](https://dl.artronshop.co.th/ESP32-C3%20SuperMini%20datasheet.pdf) |
| PN532 | The photographed red V3-style board has the four pads marked GND, VCC, SDA and SCL. Actual supply and I²C levels are bench checks. [Elechouse V3 manual](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf) |
| Slide switch | The photo shows a three-lug slide switch. Find the common and the contact closed in each position with a continuity meter. Its DC power rating is unknown. |

Use hookup wire, heat-shrink, a removable connector for the ESP32 5V lead, and a rigid insulating separator for the mockup. Add I²C pull-ups or a level shifter only if the breakout checks call for them.

## Switch and charging

**Start with the switch between charger `EN` and `G`.** Wire the switch common to `EN` and the throw that closes in the intended **OFF** position to `G`. Leave the other throw insulated and free. In **ON**, the switch leaves EN open and the board enables its boost. In **OFF**, EN is grounded, the green 5 V LED and the reader shut down, and the battery stays connected to the charger. You can plug in charger USB-C and charge with the reader off. The orange charge LED can light while USB supplies power. Measure total OFF current at the battery, since the charger and EN circuit stay connected. TI's 4 µA figure is for the charger IC under its battery-only test conditions. [Adafruit pinout and LED guide](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all) · [TI BQ25185 datasheet](https://www.ti.com/product/BQ25185)

**For maximum storage isolation, put the switch in series with battery positive.** Keep battery negative straight through and leave charger EN open if using a single switch for this option. Use a polarity-verified JST-PH extension harness, assembled with the pack and USB unplugged, and insulate and strain-relieve both switch connections. Use a switch rated for the DC charge current and peak battery-side run current, including startup. With this wiring, OFF disconnects the battery from the electronics and **ON is required to charge**. Charger USB can still power the reader with the battery isolated. For a first storage test you can simply unplug the battery from the charger. [Adafruit power path and schematic](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all)

```text
Hard battery cutoff option · replaces the EN switch wiring

Pack + ── slide switch (closed in ON) ── JST-PH BAT+
Pack − ───────────────────────────────── JST-PH BAT−
```

A switch on the boost's 5 V output alone would leave the boost and its green LED running. The charger defaults to **1 A** charging and has a jumper for **500 mA**. Confirm the battery maker's limits before choosing either setting. The pack capacity alone does not qualify the default rate. [Adafruit charge-rate jumper](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all)

### Estimated battery draw with EN grounded

With USB unplugged, the published Adafruit 6106 schematic shows a **100 kΩ** pull-up (R2) from the charger's system rail to EN. Grounding EN draws about **37 µA** through that resistor at a 3.7 V battery voltage. Add the BQ25185's **4 µA typical** battery-only current and the TPS61023's **0.1 µA typical** shutdown current for an estimate of **41 µA** at 3.7 V. The same calculation gives about **34 µA at 3.0 V** and **46 µA at 4.2 V**, assuming the system rail follows the battery and the board matches the schematic. These are estimates for the board. Measure the actual battery lead current with USB unplugged and the output settled. [Adafruit schematic](https://github.com/adafruit/Adafruit-bq25185-with-5V-Boost-PCB/blob/main/Adafruit%20bq25185%20with%205V%20Boost%20Breakout.sch) · [TI BQ25185 datasheet](https://www.ti.com/lit/ds/symlink/bq25185.pdf) · [TI TPS61023 datasheet](https://www.ti.com/lit/ds/symlink/tps61023.pdf)

At 41 µA the board would use about **30 mAh in 30 days**, or **1.5%** of the nominal 2000 mAh pack, before cell self-discharge and any pack protection circuit drain.

## Wiring sketch

![Wiring sketch from battery through the 5 V charger/boost to ESP32-C3 and PN532, with a slide switch from EN to ground.](assets/v2-wiring.svg)

ESP32 component side up, USB-C at the top. The right edge reads **5V → G → 3V3 → 4 → 3 → 2 → 1 → 0**. All ESP32 wires can leave from this side. The SuperMini uses **GPIO4 for SDA and GPIO3 for SCL**, routed to hardware I²C through the GPIO matrix. The driver also uses these pins to read variable-length tag responses in software. Leave GPIO2, GPIO1 and GPIO0 unused in this harness. The PN532 uses its four-pad I²C header with switch **1 ON, 2 OFF** set while unpowered. [Espressif GPIO matrix](https://docs.espressif.com/projects/esp-idf/en/v5.0.4/esp32c3/api-reference/peripherals/gpio.html)

| From | To | Detail |
| --- | --- | --- |
| Battery + and − | Charger JST-PH `BAT+` and `BAT−` | Check pack voltage and polarity against the actual charger socket before inserting the plug. |
| Charger `EN` and `G` | Switch common and OFF throw | Short EN to G in OFF and leave EN open in ON. |
| Charger regulated `5V` and `G` | ESP32 `5V` and `G` | Use the labelled output pads or the corresponding `+` and `−` screw terminals. |
| ESP32 `3V3` | PN532 `VCC` | First candidate. Confirm suitable regulator headroom and stable 3.3 V through startup, BLE and tag scans. |
| Common `G` | PN532 `GND` | Branch from the charger ground or the ESP32 ground connection. |
| ESP32 `4` | PN532 `SDA` | Hardware I²C at 100 kHz, address `0x24` (7-bit). |
| ESP32 `3` | PN532 `SCL` | Check pull-ups and idle levels before joining signal wires. |

With the ESP32 signal leads disconnected, measure each powered PN532 signal to GND. Both should idle around 3.3 V for a direct connection and have effective pull-ups. If pull-ups are absent, start with 4.7 kΩ from each line to 3V3 and check rise times. If this V3 unit needs 5 V to run reliably or the ESP32 regulator lacks headroom, verify that the unit accepts 5 V and feed its VCC from the boost. Fit a bidirectional I²C level shifter if its bus pulls up to 5 V, with the ESP32 side pulled up to 3.3 V. Leave IRQ, RSTO, the SPI header and charger USB data pads unused. [Elechouse V3 schematic](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf) · [Espressif hardware design guide](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html) · [I²C pull-up guide](https://learn.adafruit.com/working-with-i2c-devices/pull-up-resistors)

Leave the charger `BAT` breakout pad unused in the harness. It remains live with `EN` grounded and is available as a multimeter test point.

## Board and battery placement

![Top and side sketches showing the PN532 above the battery, charger facing the external USB opening, ESP32 USB facing inward, and a side-by-side battery test position.](assets/v2-placement.svg)

1. **PN532 under the tap face.** Face it toward the top plastic, with the four I²C pads toward the ESP32. The earlier red PN532 measured about **42.8 × 40.6 mm**. Measure this board and the battery body, tape, lead exit and bend separately. Allow the battery to extend beyond the reader footprint if needed. [V1 PN532 measurements](enclosure.md#measurements-for-the-first-cad-fit)
2. **Charger at the outside edge, switch next to it.** Put the USB-C receptacle at the enclosure edge with space for the actual cable's overmold. Leave room inside to remove the battery plug. Plan for a board stop or fastening to carry USB insertion and withdrawal loads, and attach the switch by its mounting ears.
3. **ESP32 beside the PN532.** Face the ESP32 USB toward the interior and its antenna end toward a clear outer edge. Keep the antenna away from the pouch, other boards and wiring. Leave room to unplug the ESP32 5V feed before plugging in service USB. Turning the switch off alone leaves the external 5V wire in place. [SuperMini reference schematic](https://dl.artronshop.co.th/ESP32-C3%20SuperMini%20datasheet.pdf) · [Espressif antenna placement guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html)
4. **Battery under the PN532 for the compact trial.** Support the PCB separately on plastic standoffs. Use a rigid insulating separator and keep solder joints, screws and board weight away from the pouch. Restrain the pouch gently in its own tray, with clearance for the lead exit and without clamping the cell. Run the short I²C bundle off the PN532 edge across the coil trace at roughly 90°, and keep the charger and power wiring out of the coil footprint. [Elechouse module manual](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf)
5. **Compare before committing to the stack.** Use the same tag and plastic test face for both battery positions. Measure read distance and repeated taps first with the powered battery beside the coil, then underneath with stepped plastic spacers. The pouch's metal layer can reduce read range. If the stack performs poorly, keep the pack beside the PN532 or trial a 13.56 MHz ferrite sheet between coil and pouch and repeat the comparison. [NXP antenna design guide](https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/wireless-connectivity/12935/3/AN1445.pdf#page=49)

## First power-up and measurement log

1. With battery and both USB leads disconnected, check switch continuity and check the new power harness for shorts and correct polarity. Test the charger/boost by itself. Verify 5 V and the green LED in ON, output near 0 V and green LED dark in OFF after discharge, then confirm charging in OFF once the pack and charge rate are qualified.
2. Add the ESP32 and check 5 V and 3.3 V, then add PN532 power and verify its bus levels before attaching both signal wires. Cold-start several times on battery and watch both rails through BLE and tag polling. Adafruit flags startup trouble if a load immediately draws over about 200 mA. Measure rail dips and inrush if it stalls or resets. [Adafruit startup notes](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all)
3. Use the displayless `esp32c3_supermini` firmware profile. Run `status` on its 115200 baud service console and check for `reader=ready` and a PN532 firmware version. A fresh device defaults to Jewel/Topaz. Use `mode jewel` if a different mode was saved. Verify tap and removal over BLE and cold-boot on battery with the ESP32 USB unplugged. [Firmware profile](../../../../ESP32Home/nfc-reader/specification/reader.md#esp32-c3-supermini-v2-profile)
4. With USB unplugged, measure **at the battery lead** using a series current meter or logger. Start with a current range that can take startup current. Use the low-current range only for OFF after the rails settle. Record the instrument range and resolution. A reading below resolution is a bound. Estimate runtime in hours as measured usable capacity in mAh divided by average battery current in mA, or use 2000 mAh for a nominal estimate and confirm with a full run. Compare before and after any LED changes under the same conditions.

| Check | Record after soldering |
| --- | --- |
| Pack and charging | Model, voltage and current limits, protection, JST polarity, selected charge rate, OFF charging result |
| OFF and startup | OFF battery current with USB unplugged, 5 V and 3.3 V startup minima, peak current and any resets |
| Running | Battery-side average current while advertising, connected with no tag, and during repeated taps. Record firmware build and scan mode. |
| Runtime | Starting battery voltage, workload, elapsed time to low-battery cutoff and LED state |
| NFC and BLE | Side and stacked tap results, stack gap and face thickness, BLE from the intended phone position |
| Physical fit | Board and pack sizes, tallest parts above and below each PCB, JST removal room, connector overmold, switch travel and wire bend clearances |

Record the measurements here and keep original photos and captures in the `nfc-reader` Drive home. Use the measured layout and NFC results for the second placement round.
