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

**Current prototype decision.** Use the new smaller winged switch in series with the battery positive lead. The owner reported apparent power-up when touching the PN532 with the earlier wired EN setup. The observation establishes an intermittent symptom and leaves its cause open. The [winged switch](enclosure/switch.md) records its measurements, and the [V2 box](enclosure/archive/01-v2-box.md#winged-switch-side-mount) its first side mount. The EN circuit below documents the first build.

**Bench incident, 2026-12-14.** The owner reported flickering when touching the slide switch in OFF and smoke from the charger board after two switch cycles. The photo shows the switch harness at the charger header. It does not establish solder-joint condition, pad continuity or whether USB was connected during the incident. Retire this charger board from powered testing and keep the battery disconnected from it. Root cause remains open. The EN circuit below and the diagram document the first build. Use a replacement charger and a verified battery-positive cutoff for the next battery-powered build after checking the harness.

On a healthy 6106, connecting `EN` to `G` disables the 5 V boost. The first-build wiring put the switch common on `EN` and the throw closed in **OFF** on `G`, with the other throw unused. The board keeps its battery connected for charging. The orange charge LED can light while USB supplies power. TI's 4 µA figure is for the charger IC under its battery-only test conditions. [Adafruit pinout and LED guide](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board/pinouts) · [TI BQ25185 datasheet](https://www.ti.com/product/BQ25185)

**Bench follow-up.** The owner measured **0.3 Ω** across the closed switch and reported normal switching after drying and wiping away excess liquid flux. This is consistent with a closed contact and makes flux contamination a plausible cause of the intermittent behavior. The meter lead baseline, the flux type and the source of the smoke remain unverified. For the next assembly, clean residue according to the flux manufacturer's instructions before applying power. The charger involved in the smoke incident remains out of service. [Fluke lead resistance check](https://www.fluke.com/en-us/learn/blog/digital-multimeters/testing-your-test-leads) · [Kester flux cleanup guidance](https://www.kester.com/knowledge-base/knowledge-base)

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

See the [V2 box layout](enclosure/archive/01-v2-box.md), the [whale enclosure](enclosure/README.md) and [hardware measurements](enclosure/measurements.md).

- Face the ESP32 USB toward the interior and its antenna end toward a clear outer edge. Keep the antenna away from the pouch, other boards and wiring. Leave room to unplug the ESP32 5V feed before plugging in service USB. [SuperMini reference schematic](https://dl.artronshop.co.th/ESP32-C3%20SuperMini%20datasheet.pdf) · [Espressif antenna placement guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html)
- Keep solder joints, screws and board weight clear of the pouch. Run the short I²C bundle off the PN532 edge across the coil trace at roughly 90°, and keep the charger and power wiring out of the coil footprint. [Elechouse module manual](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf)
- Use the same tag and plastic test face to compare repeated taps and read distance with the battery underneath and beside the PN532. The pouch's metal layer can reduce read range. If the compact stack reads poorly, trial a 13.56 MHz ferrite sheet and repeat the comparison. [NXP antenna design guide](https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/wireless-connectivity/12935/3/AN1445.pdf#page=49)

## First power-up and measurement log

1. With battery and both USB leads disconnected, isolate the failed switch harness. Check the switch alone for a steady low resistance across the used contacts in OFF and an open circuit in ON. Flex each lead gently while watching the reading. With the load unplugged, verify actual pad endpoints and inspect both sides for loose strands or solder bridges between `G`, `BAT`, `5V` and `EN`. Check the detached reader harness for a persistent short from 5 V to GND. A brief continuity beep from charging capacitors is inconclusive.
2. Bench-test a replacement charger on its own with a current-limited source and the pack disconnected. Verify the regulated output before reconnecting the reader harness. With the verified battery-positive switch fitted, confirm battery-only operation in ON and power-down in OFF with USB unplugged. Verify polarity and the approved charge rate before connecting a qualified pack to charger USB in ON.
3. Add the ESP32 and check 5 V and 3.3 V, then add PN532 power and verify its bus levels before attaching both signal wires. Cold-start several times on battery and watch both rails through BLE and tag polling. Adafruit flags startup trouble if a load immediately draws over about 200 mA. Measure rail dips and inrush if it stalls or resets. [Adafruit startup notes](https://learn.adafruit.com/adafruit-bq25185-usb-dc-solar-charger-with-5v-boost-board?view=all)
4. Use the displayless `esp32c3_supermini` firmware profile. Run `status` on its 115200 baud service console and check for `reader=ready` and a PN532 firmware version. A fresh device defaults to Jewel/Topaz. Use `mode jewel` if a different mode was saved. Verify tap and removal over BLE and cold-boot on battery with the ESP32 USB unplugged. [Firmware profile](../../../../ESP32Home/nfc-reader/specification/reader.md#esp32-c3-supermini-v2-profile)
5. With USB unplugged, measure **at the battery lead** using a series current meter or logger. Start with a current range that can take startup current. Use the low-current range only for OFF after the rails settle. Record the instrument range and resolution. A reading below resolution is a bound. Estimate runtime in hours as measured usable capacity in mAh divided by average battery current in mA, or use 2000 mAh for a nominal estimate and confirm with a full run. Compare before and after any LED changes under the same conditions.

| Check | Record after soldering |
| --- | --- |
| Pack and charging | Model, voltage and current limits, protection, JST polarity, selected charge rate and charging with the battery switch ON |
| OFF and startup | OFF battery current with USB unplugged, 5 V and 3.3 V startup minima, peak current and any resets |
| Running | Battery-side average current while advertising, connected with no tag, and during repeated taps. Record firmware build and scan mode. |
| Runtime | Starting battery voltage, workload, elapsed time to low-battery cutoff and LED state |
| NFC and BLE | Side and stacked tap results, stack gap and face thickness, BLE from the intended phone position |
| Physical fit | Board and pack sizes, tallest parts above and below each PCB, JST removal room, connector overmold, switch travel and wire bend clearances |

Record the measurements here and keep original photos and captures in the `nfc-reader` Drive home. Use the measured layout and NFC results for the second placement round.
