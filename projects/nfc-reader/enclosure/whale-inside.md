# Whale inside

**2026-12-17 · Built on the accepted outer shape.** The [outer shape](whale-shape.md) has a flat top at 31 mm with the sketch tail. Inside it sit two printed parts:

- a teal top, printed with supports, with a light channel over the reader LED;
- a white belly that holds every component. The earlier separate chassis tray is merged into it.

Earlier studies are in the [archive](archive/README.md).

Coordinates are in millimetres:

- **x** runs from the head (−) to the tail (+).
- **y** runs from the face side (−) to the back (+).
- **z** is the height above the table. The seam is at z = 9.5.

## Parts and print direction

Every part prints with its smooth or working side up. Only the teal top needs supports, and every support stands on the plate, none on the part. The inside surfaces are kept flat and smooth, because small corners are the hardest to clean.

![Four renders. Assembled: the teal whale with its flat top and white belly band. Exploded: the teal top above the white belly, which carries the battery, the charger and the ESP32, with three screw posts. The teal top as printed, cut open: one flat grey support block under the flat ceiling. The teal top seen from below: the support block filling the inside, and supports outside under the fluke lobes.](../assets/enclosure/whale-one-top.png)

| Part | Prints on | Size (mm) | Supports or overhang |
| --- | --- | --- | --- |
| Teal top with tail | Its rim, z = 9.5, smooth side up | 110 × 72 × 34.5 | **47.7 cm²** of supports, all from the plate: **46.7 cm²** inside the rim and **1.0 cm²** outside, under the fluke lobes. |
| White belly with holders | Its floor | 101 × 72 × **18.5** | **1.4 cm²** steeper than 45°, no supports. Most of it is outside, at the tail bottom and the nose chamfer. The holders rise straight from the floor. |

### Teal top

- **Roof.** The inside has one flat ceiling at **z = 23.5**. Above it the top is solid up to the outer flat at 31, so the roof over the reader is **7.5 mm** thick.
- **Walls.** Below the ceiling the walls lean in at most 45°. One support block fills the space under the ceiling and pulls out through the open rim.
- **Tail.** The tail is solid behind x = 43.5. Its end wall is vertical, so no supports stand inside the tail.
- **Light channel.** See [below](#light-channel).

### White belly

The tray is merged into the belly, so it is the only part that holds components. **Since v4 (2026-12-18) the holders run out into the belly wall**, so almost nothing stands as a free tower. Only the reader tower rises above the seam at z = 9.5.

- **Charger.** The PCB rests at z = 4.2 on four small seats under its measured holes, at x = −42.8 and −18.6, y = ±6.9. v3 had them up to 0.5 mm off.
  - **Screw.** One M2 × 4 holds the board, in the **nose hole on the back side**. It can be reached with the reader fitted. All four seats have the same Ø1.7 pilot, so another hole can be used if a part is in the way.
  - **Shelves.** A shelf at z = 6.0 runs along each side of the board, 0.3 mm clear of it, so the board can't twist around the single screw. The back shelf fills the space out to the wall and the reader tower. The face-side shelf joins the battery stop and the switch pad.
  - **USB-C slot.** It runs in to x = −41.5, past the nose wall, which is thicker near the seam. Two Ø4.8 recesses in that wall make room for the screw head and the screwdriver.
- **ESP32.** It stands on its long edge between two grooved holders, components toward the tail and USB toward the face side. Each groove is 1.5 mm wide for the 1.2 mm PCB. Both holders widen into a solid corner that reaches the wall. The USB end is 6.6 high and stays below the connector. The other is 9.3 to 9.5 high.
- **Battery.** It lies between the reader tower and the end of the face-side shelf on the nose side, and the ESP32 holders on the tail side.
- **PN532.** One tower with one screw. See the [reader mount](#reader-mount).
- **Switch.** A cradle with two screw pilots, a 45° funnel for the slider and an ON dot. See [switch](switch.md#fixture-concept).

### Seam and screws

- **Seam.** The seam is level at **z = 9.5**, so the top's rim lies flat on the bed. The belly and the top are separate prints, so no filament change is needed.
- **Posts.** Three posts, at x = −39.5, y = ±13.5 beside the charger, and at x = 41.5 on the axis, merged into the tail end wall. The v1 positions are kept.
  - In the top they are **Ø6.9**, rise from the rim to the ceiling and widen at 45° into it, so the supports meet no small corners.
  - In the belly they are **Ø8.8**, which leaves 1.6 mm of wall round the head hole. Each is solid out to the belly wall, up to the seam. The tail post fills the whole tail end behind it. A flat keeps the nose posts clear of the charger, where the wall is 0.8 mm.
- **Screws.** Three **M3 × 7.5** screws go in from below. The head passes through a straight **Ø5.6** hole up to z = 6.65. There the hole narrows at 45° to Ø3.3, so it prints without supports. The flat Ø4.9 head lands on this cone at z = 7.0, about 5.5 mm inside the belly.
- **Inserts.** M3 × Ø5 × 4, pressed into the top's post ends from the rim face, filling z = 9.5 to 13.5. A Ø3.3 relief above them takes the screw tip.

Dimensions, quantities and joint drawings are in [screws and inserts](screws.md).

### Reader mount

**2026-12-18 · v4, for owner review.** The v1 top is printed and stays as it is, so the reader stays at the same place under its light channel. The owner wants one tower with one screw, and the reader and its wires in the belly.

Both board holes were above the battery. The **bottom-right** hole, at **x = −13.9, y = 13.0**, was only 1.5 mm inside the battery's nose edge. Standing the ESP32 upright lets the battery move **4.9 mm** toward the tail, which clears that hole. The top-left hole stays above the battery, so it can't take the tower.

![Four renders. The white belly as printed: the reader tower slopes into a shelf that reaches the wall, the ESP32 holders are solid corners, and the tail post is part of a solid tail end. The belly from below, with three round screw holes and the switch funnel. The belly with the battery, the charger and the ESP32 standing upright behind the battery; the charger's screw is beside the USB-C connector. The same with the red reader board on its tower, above the battery.](../assets/enclosure/whale-v4-belly.png)

- **Tower.** **7.8 × 14 mm** at the top, solid with the floor, up to the board's underside at z = 18.5. Beside the battery it is 0.9 mm narrower. From z = 14.5 down it widens at 45° into the charger shelf and the wall. That leaves 4 mm under the reader board for solder, and 3 mm to the printed top.
- **Screw.** One M3 × 7.5 from above, through the board, into an M3 insert pressed into the tower top.
- **Assembly order.** Battery, charger, ESP32 and switch first, then the reader. Changing the battery means undoing the reader screw.
- **Wires.** The reader's wire edge is beside the top edge of the upright ESP32.
- **Check the ESP32.** No part or solder within **1.2 mm** of its ends on the component side, and **2.2 mm** on the back, at the lower corners.
- **Check the height.** The printed top leaves **3.5 mm** above the reader board. The V1 reading was 4.15 for the tallest part, including the mode switch and solder, and V2 reports 3 for the wires.
- **Check the tower area.** No solder under the board around the bottom-right hole. The rear photo shows it clear.

## Component positions

![Sections through the built parts, in teal for the printed v1 top and white for the v4 belly, with the component envelopes outlined. The long section shows the charger, the battery and the upright ESP32 under the reader. The cross-section through the reader screw shows the solid tower from the floor to the board. The plan at board height shows the charger in the nose between two shelves, the solid tail end, and the ESP32 between two solid corners behind the battery. The plan above the reader shows the screw head and the light tube inside the board outline.](../assets/enclosure/whale-inside-sections.png)

| Part | x | y | z | Held by |
| --- | --- | --- | --- | --- |
| PN532 | −21.4 … 21.4 | −20.3 … 20.3 | 18.5 … 20.0 | One M3 screw into the belly tower at its bottom-right hole. Centred on the whale and under the flat. |
| Battery | −10.5 … 22.9 | −26.0 … 26.0 | 1.6 … 11.6 | Belly floor. Its 52 mm side runs across the body. |
| Charger | −45.4 … −16.0 | −9.5 … 9.5 | PCB 4.2 … 5.8 | One M2 screw and four belly seats, between two shelves, 5.5 mm in front of the battery. Moved 0.8 mm back on 2026-12-17 so the PCB corners clear the nose wall. Sits in the nose with USB-C on the axis, in the white belly's slot. |
| ESP32 | PCB 27.0 … 28.2 | −12.0 … 12.0 | 2.6 … 20.6 | Upright on its long edge, in two grooved belly holders. |
| Switch | −36.0 … −16.4 | −26.0 … −15.5 | Pad at 4.7 | Belly cradle at the face side under the head, two M2 screws. The slider reaches through a 45° funnel in the belly floor. [Measurements](switch.md) |

## Reader and tag range

The reader top is at **20.0**. The outer flat is at 31, so the tag sits about **11 mm** above the reader: 7.5 mm of plastic and 3.5 mm of air for the wires. The owner measured **2–4 cm** of tag range through plastic, and only **1 cm** is needed. The owner will report if a bench test shows otherwise.

There is **5.9 mm** between the battery top and the solder under the reader. V2 asked for at least 5 mm.

## Light channel

**2026-12-17 · Owner spec, in the model.** The PN532 power LED shows through the top of the whale as a glow under a thin skin.

- **LED position.** The owner measured the LED centre **17.6 mm** from the left edge and **17.8 mm** from the bottom edge. The board was held with its mounting holes at the top left and bottom right, and its wires to the ESP32 on the left.
- **Assumption.** The model places the board's wire edge toward the tail and the ESP32 (+x). The LED then sits at **x = 3.8, y = 2.5**, near the centre of the flat. **Check this when fitting the board.** If the board turns, the channel moves.
- **Channel.** A **Ø3 mm** hole runs straight up. It starts 0.5 mm above the board, at z = 20.5, and stops **1.0 mm** under the outer surface, at about z = 30. A tube with 0.8 mm walls hangs from the ceiling down to the board, so the light doesn't spread into the cavity.
- **Skin.** 1 mm of teal PLA stays over the hole, so a finger can press it without breaking it. Printed rim down, the skin is a Ø3 mm bridge. Add a support blocker on the hole in the slicer, so nothing is built inside it. The tube's bottom sits on the main support block.
- **How much light.** 1 mm of coloured PLA may only glow faintly. Options, in order of effort:
  1. Print a test patch first.
  2. Thin the skin to 0.6 mm.
  3. Change to white or natural filament for the last layers over the hole.
  4. Glue a clear plug or a light pipe into the channel later.

## Fit check

Each component envelope includes its tall parts, wires and solder. The check measures each envelope against the built top and belly. A negative value means they overlap.

| Part | Envelope | To the top | To the belly | Status |
| --- | --- | --- | --- | --- |
| PN532 | Board, 3 mm wires above, 1 mm solder below | +0.4 | +1.2 | Fits. Measured away from the tower and the light tube, which reach the board on purpose. |
| Reader screw | Ø5.1 head, 1.6 high | +2.0 | +2.0 | Fits. |
| Charger screw | Ø3.8 head, 1.3 high | +2.5 | +0.5 | Fits, in its recess in the nose wall. |
| Battery | 52 × 33.4 × 10 pouch | +0.7 | +0.4 | Fits. The +0.7 is at its tail corners, taken as square. |
| ESP32 | Upright, 5.2 mm of parts and 1.5 mm of solder behind | +2.8 | −1.4 | The −1.4 is the holder lips, which grip the PCB's lower corners on purpose. |
| Charger | Owner, 2026-12-17: only the USB-C in the first 11 mm from the nose edge (taken as 9 × 3.5 mm on the axis), then the battery JST 5.5 mm tall | USB +0.5, JST +3.4, PCB +4.0 | USB +0.3, JST +0.3, PCB +0.3 | Fits. The belly values are the gap to the shelves and the slot. The old −1.4 came from a full-size 8.5 mm envelope. The underside is not modelled: only the four seats at the holes touch it, and 2.6 mm stays free below the rest. |
| Switch | Measured body and lugs, up to z = 13.7 | +2.3 | +0.8 | Fits. The earlier −1.4 came from a conservative 10.5 × 14.5 mm box. See the [fixture concept](switch.md#fixture-concept). |

## Print versions

### v4 belly, for review

**2026-12-18.** In the Drive home, in `Whale v4 - belly for the v1 top/`. Not printed yet. It goes with the printed `whale-v1-top.stl`. The check against that top shows no overlap. It replaces v3, which was never printed: v4 adds the charger screw and joins the holders to the wall.

| File | Prints on | Size (mm) | Volume | Check |
| --- | --- | --- | --- | --- |
| `whale-v4-belly.stl` | Its floor | 101.6 × 72.0 × 18.5 | 24.4 cm³, v3 had 18.2 | One closed body, no supports. |

- **Slicer.** Add a height range from 9.5 to 18.5 mm with **100 % infill**, so the tower prints solid and needs fewer retractions per metre. PrusaSlicer estimates about 2 h 30 min with 15 % infill below, the same as v3.
- **Fit the board orientation.** Wire pads toward the tail, so the LED sits under the light channel.

v2 moved the reader to the top. The owner rejected it because the top was already printed and the wires would hang between the two parts.

### v1, top printed, belly failed

**2026-12-18, owner report.** The top printed in about 4 hours and is ready. The belly print stopped extruding as soon as it reached the four reader guides, every time, and the printer often noticed late. The filament pulled out afterwards had a thin, chewed end. The photo is `whale-v1-failed-filament.png`, beside the v1 STLs in `Whale v1 - first print/`.

The bellies sliced with the MK3 0.15 mm QUALITY and Prusa PLA presets, which may differ from the settings used for the failed print:

| Section | Retractions | Filament | Retractions per metre | Average flow |
| --- | --- | --- | --- | --- |
| v1, up to the seam | 2 511 | 6.46 m | 389 | 2.65 mm³/s |
| **v1, the guides above it** | **522** | **0.21 m** | **2 482** | **0.78 mm³/s** |
| v3, the tower above it, 15 % infill | 237 | 0.23 m | 1 049 | 0.97 mm³/s |
| v3, the tower above it, 100 % infill | 257 | 0.34 m | 746 | 1.17 mm³/s |
| **v4, the tower above it, 100 % infill** | **273** | **0.48 m** | **574** | **1.63 mm³/s** |

**Likely cause.** The guides drag the same short piece of filament back and forth through the extruder gear while little plastic flows. That grinds the filament and lets it soften too high up. The photo fits this, but it isn't proven. The v4 tower lowers the load but doesn't remove it, so watch the first layers above the seam.

## Next decisions

1. **Belly v4.** Check the ESP32 ends, the mode switch height and that a Ø3.8 head fits at the charger's nose hole, then print and test the fit.
2. **LED orientation.** Confirm that the PN532's wire edge faces the tail, so the light channel lands over the LED. Print a skin test to judge the glow.
3. **Fluke undersides.** Either accept 1 cm² of supports from the plate under the lobes, where they are visible outside, or steepen the undersides to 45°.
4. **Insert holes.** Print a short test of the insert holes (Ø4.4–4.7, the model has Ø4.4) in the top's material.

## Files

| File | Content |
| --- | --- |
| `model-projects/nfc-reader/whale/parts2.py`, `parts2.json` | The two parts with the holders, the switch cradle and the light channel, the supports and the render sheet. Switch (`SW_*`) and LED constants live here. It also writes STL previews: `part-s2-top.stl` and `part-s2-belly.stl`. |
| `model-projects/nfc-reader/whale/inside_fit.py`, `inside-fit.json` | Sections through the built parts, component envelopes and their clearances. |
| `model-projects/nfc-reader/whale/generators/belly.py` | The belly as a cad-context model, in print orientation. `cadcon --project nfc-whale verify whale-belly` writes and checks the print files. |
| `model-projects/nfc-reader/whale/versions/v3/` | The scripts as they were for the v3 belly. |
| `model-projects/nfc-reader/whale/versions/v1/` | The scripts as they were for the v1 print. Its `parts2.py` builds the printed top. |
| `model-projects/nfc-reader/whale/slice_stats.py` | Retractions and flow per section from G-code. |
| `model-projects/nfc-reader/whale/params-level.json` | The accepted outer shape, the same as `params.json`. The part scripts load it. |
