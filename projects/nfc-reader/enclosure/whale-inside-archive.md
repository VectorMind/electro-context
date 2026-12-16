# Whale inside · archive

Studies that led to the current [inside design](whale-inside.md). None of them is in use. The scripts are in `.cache/whale-shape/`.

## Flatter domes for tag range

With the accepted dome the reader top sits **12.5 mm** below the top of the dome, against **7.4 mm** in V2. Two flatter domes were studied: D2 at 30 mm gives an **8.5 mm** gap, and D3 at 29 mm gives **7.5 mm**. Neither is needed. The owner reports **2–4 cm** of tag range through plastic, and only **1 cm** is needed.

![The accepted dome beside the two flatter versions studied.](../assets/enclosure/whale-dome-options.png)

Files: `inside_study.py` with `params-D2.json` and `params-D3.json`.

## Three print strategies

The top part prints rim down, so its inside is a ceiling. With an even 1.8 mm wall, about **40 cm²** of it is flatter than 45°. These three strategies were compared on long sections through the whale.

![Three long sections. 1: teal top and white belly split at the belly line, with tree supports filling the top's inside. 2: the same with an orange component chassis on the belly floor. 3: a solid teal cap above a flat face at 23.5 mm and an open body below it, white up to a level seam and teal above, with screw posts into inserts in the cap.](../assets/enclosure/whale-print-strategies.png)

| Strategy | Parts and print direction | Inside supports |
| --- | --- | --- |
| 1 · Split at the belly line | Teal top printed rim down. White belly printed floor down. | About **40 cm²** in the top. |
| 2 · Chassis in the belly | As 1, plus a component chassis printed plate down. | Same as 1. **Chosen**, with a flat ceiling. |
| 3 · Solid cap and open body | A teal cap, solid above a flat face at **z = 23.5** and printed on that face. Below it, a body printed floor down with a filament change for the white belly. | None. |

File: `strategies.py`.

## Why strategy 3 needed a cut

A printer lays each line on the line below it. A wall leaning up to 45° carries itself. A flatter surface droops, and a ceiling has nothing below it at all. A one-piece top printed rim down has its inner roof over the reader. Strategy 3 cut the top at 23.5 mm, so that roof became the cap's flat bed face. The owner accepted supports instead, which keeps one blue top without the extra joint line.

![Layer stacking for a vertical wall, a 45° lean, a 70° lean and a flat ceiling, then a section across the whale at the reader: a one-piece blue top with a red inner roof needing supports, and the cut version with a solid cap printed on its flat face.](../assets/enclosure/whale-mid-air.png)

File: `explain_midair.py`.

## Three-part version: cap, body and chassis

Strategy 3 was modelled in full before the owner chose supports.

![Four renders: assembled, exploded with the solid cap, the open body and the chassis, cut open on the axis, and the three parts as printed.](../assets/enclosure/whale-three-parts.png)

| Part | Prints on | Overhang beyond 45° |
| --- | --- | --- |
| Cap, solid above z = 23.5, with the tail | Its flat face | **1.4 cm²**, under the fluke lobes |
| Body, white below a level seam at 9.5, teal above | Its floor | **2.2 cm²**: tail root outside, nose chamfer, USB window, screw seats |
| Chassis | Its plate | None |

- **Screws:** three M3 × 25 screws from below into inserts in the cap face.
- **Posts:**
  - Two slim Ø5.8 posts at x = −24.3, y = ±12.5. They had only **0.1 mm** to the charger and to the switch.
  - One Ø8.6 post at x = 42.5.
- **Cost:** a second teal-on-teal joint line around the dome at 23.5 mm.

Files: `parts3.py`, `parts3.json`, `part-cap.stl`, `part-body.stl`, `part-chassis.stl`.
