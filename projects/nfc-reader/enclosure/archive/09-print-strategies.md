# Three print strategies

**2026-12-16 · Archived.** Part of the inside study that led to the current [inside design](../whale-inside.md). Not in use. Scripts are in `model-projects/nfc-reader/whale/studies/`.

The top part prints rim down, so its inside is a ceiling. With an even 1.8 mm wall, about **40 cm²** of it is flatter than 45°. These three strategies were compared on long sections through the whale.

![Three long sections. 1: teal top and white belly split at the belly line, with tree supports filling the top's inside. 2: the same with an orange component chassis on the belly floor. 3: a solid teal cap above a flat face at 23.5 mm and an open body below it, white up to a level seam and teal above, with screw posts into inserts in the cap.](../../assets/enclosure/whale-print-strategies.png)

| Strategy | Parts and print direction | Inside supports |
| --- | --- | --- |
| 1 · Split at the belly line | Teal top printed rim down. White belly printed floor down. | About **40 cm²** in the top. |
| 2 · Chassis in the belly | As 1, plus a component chassis printed plate down. | Same as 1. **Chosen**, with a flat ceiling. |
| 3 · Solid cap and open body | A teal cap, solid above a flat face at **z = 23.5** and printed on that face. Below it, a body printed floor down with a filament change for the white belly. | None. |

File: `strategies.py`.

## Why strategy 3 needed a cut

A printer lays each line on the line below it. A wall leaning up to 45° carries itself. A flatter surface droops, and a ceiling has nothing below it at all. A one-piece top printed rim down has its inner roof over the reader. Strategy 3 cut the top at 23.5 mm, so that roof became the cap's flat bed face. The owner accepted supports instead, which keeps one blue top without the extra joint line.

![Layer stacking for a vertical wall, a 45° lean, a 70° lean and a flat ceiling, then a section across the whale at the reader: a one-piece blue top with a red inner roof needing supports, and the cut version with a solid cap printed on its flat face.](../../assets/enclosure/whale-mid-air.png)

File: `explain_midair.py`.

**Outcome.** Owner chose strategy 2, supports under one flat ceiling.
