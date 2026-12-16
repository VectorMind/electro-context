# Whale inside

**2026-12-16 · Parts settled.** The [outer shape](whale-shape.md) is accepted with the sketch tail. Inside it sit three printed parts: a blue top printed with supports, a white belly and a component chassis. Earlier studies are in the [archive](whale-inside-archive.md).

## Parts and print direction

Every part prints with its smooth or working side up. The blue top needs supports inside. All of them stand on the plate, and none stands on the part. The inside surfaces are kept flat and smooth, because small corners are the hardest to clean.

![Four renders. Assembled: the smooth teal whale with its white belly band. Exploded: the one-piece blue top, the orange chassis with reader, battery, charger and ESP32, and the white belly tray with three screw posts. The blue top as printed, cut open: one flat grey support block under the flat ceiling. The blue top seen from below: the support block filling the inside, three post rings, and supports outside under the fluke lobes.](../assets/enclosure/whale-one-top.png)

| Part | Prints on | Size (mm) | Supports or overhang |
| --- | --- | --- | --- |
| Blue top | Its rim, z = 9.5, smooth side up | 110 × 72 × 34 | Supports **47.8 cm²** in all, **all from the plate**, **none on the part**. **46.8 cm²** are inside the rim and **1.0 cm²** are outside, under the fluke lobes. |
| White belly | Its floor | 101 × 72 × 9.5 | **1.5 cm²** of > 45° surface, no supports. Most of it is outside: the tail bottom and the nose chamfer. |
| Chassis | Its plate | 89 × 67 × 20 | None. |

- **Inside of the blue top.** One flat ceiling at **z = 23.5**, just above the reader and its wires. Below it the walls lean in at most 45°. One support block fills the space under the ceiling, and it pulls out through the open rim. The wires get **3.5 mm** above the board.
- **Tail root.** Solid behind x = 43.5. The flat end wall there is vertical, so no supports stand inside the tail.
- **Posts.** Three posts, **Ø6.9**, at x = −39.5, y = ±13.5 beside the charger and at x = 41.5 on the axis. The tail post merges into the tail end wall. In the top, the posts rise from the rim to the ceiling and widen at 45° into it, so the supports meet no small corners.
- **Screws.** Three **M3 × 16 countersunk** screws, head flush with the belly floor. The 90° countersink faces down at 45°, so it needs no support. They go into M3 × Ø5 × 4 inserts pressed into the post ends on the rim face, from z = 9.5 to 13.5. A Ø3.3 relief above takes the screw tip. Every post keeps at least **0.8 mm** of wall beyond the countersink and the insert margins.
- **Seam.** Level at **z = 9.5**, so the top's rim lies flat on the bed. The white belly and the blue top are separate prints, so no filament change is needed.
- **Moved.** The switch moved **2 mm** toward the tail. It now sits 1 mm from the battery. The ESP32 sits at x = 19–37, with the battery as its front stop.

## Reader and tag range

The reader is centred on the whale, with its bottom at **18.5 mm**. Its top sits **12.5 mm** below the top of the dome, against **7.4 mm** in V2. The owner measured **2–4 cm** of tag range through plastic, and only **1 cm** is needed. The owner will report if a bench test shows otherwise.

## Fit check

![Long section on the axis and cross-section through the reader, with the charger, battery, ESP32 and PN532 as blocks. Plan at board height. Plan of the inner ceiling, red where it is flatter than 45° when the top prints rim down.](../assets/enclosure/whale-inside-sections.png)

| Part | Placement | Wall clearance in the first fit | Fix |
| --- | --- | --- | --- |
| PN532 | Centred, bottom at **18.5 mm** | +1.3 mm | None. |
| Battery | Floor, under the reader | **−0.2 mm** at one floor corner | Move it 1 mm inward, clear of the belly chamfer. |
| Charger | Nose, USB-C on the axis | **−1.4 mm** at its top front corner | Lower the board 1 mm, or check where its 8.5 mm tall parts sit. |
| ESP32 | Toward the tail | **−0.6 mm** at its tail-side corner | Done: moved to x = 19–37. |
| Switch | Floor, under the head | **−0.6 mm** at the top of its wires | Shorten the terminal wires. It also moved 2 mm toward the tail for the posts. |

There is **5.9 mm** between the battery top and the solder under the reader. V2 asked for at least 5 mm.

## Next decisions

1. Fluke undersides: accept 1 cm² of supports from the plate under the lobes, which are visible outside, or steepen the undersides to 45°.
2. Measure the switch and the charger before CAD. The posts and the moved switch keep about 0.5 mm of clearance.
3. Print a short test of the insert holes (Ø4.4–4.7) in the top's material.

## Files

| File | Content |
| --- | --- |
| `.cache/whale-shape/parts2.py`, `parts2.json` | The three parts, supports split by plate and part, post margins, STL previews (`part-s2-top.stl`, `part-s2-belly.stl`, `part-s2-chassis.stl`) and the render sheet. |
| `.cache/whale-shape/inside_study.py`, `inside.json` | Hollow shell, part blocks, clearances, reader height and the fit sections. |
| `.cache/whale-shape/params-level.json` | The accepted shape with the seam made level at 9.5 mm. `parts3.py` writes it, and `parts2.py` uses it. |
