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

![Four renders. Assembled: the teal whale with its flat top and white belly band. Exploded: the teal top above the white belly, which carries the reader on its guides, the battery, the charger and the ESP32, with three screw posts. The teal top as printed, cut open: one flat grey support block under the flat ceiling. The teal top seen from below: the support block filling the inside, three post rings, and supports outside under the fluke lobes.](../assets/enclosure/whale-one-top.png)

| Part | Prints on | Size (mm) | Supports or overhang |
| --- | --- | --- | --- |
| Teal top with tail | Its rim, z = 9.5, smooth side up | 110 × 72 × 34.5 | **47.7 cm²** of supports, all from the plate: **46.7 cm²** inside the rim and **1.0 cm²** outside, under the fluke lobes. |
| White belly with holders | Its floor | 101 × 72 × 23 | **1.4 cm²** steeper than 45°, no supports. Most of it is outside, at the tail bottom and the nose chamfer. The holders rise straight from the floor. |

### Teal top

- **Roof.** The inside has one flat ceiling at **z = 23.5**. Above it the top is solid up to the outer flat at 31, so the roof over the reader is **7.5 mm** thick.
- **Walls.** Below the ceiling the walls lean in at most 45°. One support block fills the space under the ceiling and pulls out through the open rim.
- **Tail.** The tail is solid behind x = 43.5. Its end wall is vertical, so no supports stand inside the tail.
- **Light channel.** See [below](#light-channel).

### White belly

The tray is merged into the belly, so the belly is the only part that holds components. Each holder grows straight up from the 1.6 mm floor and stays 0.8 mm clear of the wall above z = 2.6:

- **Charger.** Four Ø4 posts at x = −43.2 and −18.2, y = ±7, up to the PCB at z = 4.2. The USB-C slot runs in to x = −41.5, past the nose wall, which is thicker near the seam.
- **ESP32.** Two 1.5 mm rails under its long edges, up to the PCB at z = 3.2, and stops on its tail and USB sides up to z = 6.2. The tail post's clearance notches the middle of the tail stop.
- **PN532.** Four guides, two at its head edge (y = ±12.5) and two at its tail edge (y = ±15). Each has a 4 mm wide ledge that reaches **1.5 mm under the board edge** up to its underside at 18.5, and a fence 0.2 mm outside the edge up to 23.0, just under the ceiling. Keep those edge strips free of solder and headers. Before this change the ledges stood outside the board and didn't carry it.
- **Switch.** A cradle with two screw pilots, a 45° funnel for the slider and an ON dot. See [switch](switch.md#fixture-concept).

### Seam and screws

- **Seam.** The seam is level at **z = 9.5**, so the top's rim lies flat on the bed. The belly and the top are separate prints, so no filament change is needed.
- **Posts.** There are three **Ø6.9** posts:
  - two at x = −39.5, y = ±13.5, beside the charger;
  - one at x = 41.5 on the axis, merged into the tail end wall.

  In the top, the posts rise from the rim to the ceiling and widen at 45° into it, so the supports meet no small corners.
- **Screws.** Three **M3 × 16 countersunk** screws go in from below, with their heads flush with the belly floor. The 90° countersink faces down at 45°, so it needs no support.
- **Inserts.** The screws go into M3 × Ø5 × 4 inserts pressed into the post ends from the rim face, filling z = 9.5 to 13.5. A Ø3.3 relief above them takes the screw tip.

## Component positions

![Sections through the built parts, in teal for the top and white for the belly with its holders, with the component envelopes outlined. The long section on the axis and the cross-section through the reader show the flat ceiling at 23.5 under the solid roof. The plan at board height shows the charger in the nose, the battery across the middle, the ESP32 toward the tail, the switch at the face side under the head, and the three posts. The plan above the reader shows the PN532 inside the top's walls and the ring of the light tube over its LED.](../assets/enclosure/whale-inside-sections.png)

| Part | x | y | z | Held by |
| --- | --- | --- | --- | --- |
| PN532 | −21.4 … 21.4 | −20.3 … 20.3 | 18.5 … 20.0 | Belly guides at its head and tail edges, up to the ceiling. Centred on the whale and under the flat. |
| Battery | −15.4 … 18.0 | −26.0 … 26.0 | 1.6 … 11.6 | Belly floor. Its 52 mm side runs across the body. |
| Charger | −45.4 … −16.0 | −9.5 … 9.5 | PCB 4.2 … 5.8 | Four belly posts, 0.6 mm in front of the battery. Moved 0.8 mm back on 2026-12-17 so the PCB corners clear the nose wall. Sits in the nose with USB-C on the axis, in the white belly's slot. |
| ESP32 | 19.0 … 37.0 | −12.0 … 12.0 | PCB 3.2 … 4.4 | Belly rails under its long edges, and stops toward the tail and the USB side. The battery is its front stop. |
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
| PN532 | Board, 3 mm wires above, 1 mm solder below | −0.4 | −0.5 | Fits. The −0.4 is the light tube, which comes down on purpose to 0.5 mm above the board at the LED. Elsewhere the wires stay below the ceiling. The −0.5 is the guide ledges, which sit under the board edge on purpose, inside the solder allowance. |
| Battery | 52 × 33.4 × 10 pouch | +2.5 | +0.5 | Fits. |
| ESP32 | Board with 5.2 mm of parts | +1.5 | +1.0 | Fits. |
| Charger | Owner, 2026-12-17: only the USB-C in the first 11 mm from the nose edge (taken as 9 × 3.5 mm on the axis), then the battery JST 5.5 mm tall | USB +0.5, JST +3.4, PCB +4.0 | USB +0.3, JST +1.0, PCB +0.3 | Fits. The old −1.4 came from a full-size 8.5 mm envelope. The underside is not modelled: its posts carry the board. |
| Switch | Measured body and lugs, up to z = 13.7 | +2.3 | +0.8 | Fits. The earlier −1.4 came from a conservative 10.5 × 14.5 mm box. See the [fixture concept](switch.md#fixture-concept). |

## First print, v1

**2026-12-17.** The first STLs to inspect and print are in the Drive home, in `Whale v1 - first print/`. Both parts are single closed bodies, already placed as they print.

| File | Prints on | Size (mm) | Volume | Check |
| --- | --- | --- | --- | --- |
| `whale-v1-top.stl` | Its rim, dome up | 109.8 × 72.0 × 34.4 | 52.8 cm³ | Closed. 1.0 mm skin over the light channel, z 30–31. |
| `whale-v1-belly.stl` | Its floor | 101.6 × 72.0 × 23.0 | 17.4 cm³ | Closed. Pilots blind with 1.0 mm below, slider slot open, ON dot 0.5 deep. |
| `whale-v1-export.json` | | | | Grid 0.25 mm, LED, ON mark and charger positions. |

- **Slicer.** Supports only for the top, from the plate only. Add a support blocker over the light hole. The belly needs no supports.
- **Hardware.** Three M3 × 16 countersunk screws, three M3 × Ø5 × 4 heat-set inserts, and two M2 × 4 self-tapping screws for the switch.
- **Fit the board orientation.** Lay the PN532 with its wire pads toward the tail, so its LED sits under the light channel.
- **Check first.** The reader on its four guide ledges, the insert holes, the switch screws biting the pilots, and the USB-C reaching the nose slot.

The STLs come from `.cache/whale-shape/export_stl.py`. It rebuilds `parts2` on a 0.25 mm grid and writes a report, `whale-v1-export.json`.

## Next decisions

1. **First print.** Look at the [v1 STLs](#first-print-v1), then print and test the fit.
2. **LED orientation.** Confirm that the PN532's wire edge faces the tail, so the light channel lands over the LED. Print a skin test to judge the glow.
3. **Fluke undersides.** Either accept 1 cm² of supports from the plate under the lobes, where they are visible outside, or steepen the undersides to 45°.
4. **Insert holes.** Print a short test of the insert holes (Ø4.4–4.7) in the top's material.

## Files

| File | Content |
| --- | --- |
| `.cache/whale-shape/parts2.py`, `parts2.json` | The two parts with the holders, the switch cradle and the light channel, the supports and the render sheet. Switch (`SW_*`) and LED constants live here. It also writes STL previews: `part-s2-top.stl` and `part-s2-belly.stl`. |
| `.cache/whale-shape/inside_fit.py`, `inside-fit.json` | Sections through the built parts, component envelopes and their clearances. |
| `.cache/whale-shape/export_stl.py` | Print STLs on a finer grid, in their print orientation. |
| `.cache/whale-shape/params-level.json` | The accepted outer shape, the same as `params.json`. The part scripts load it. |
