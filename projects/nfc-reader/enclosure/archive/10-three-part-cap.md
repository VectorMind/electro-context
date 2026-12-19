# Three-part version: cap, body and chassis

**2026-12-16 · Archived.** Part of the inside study that led to the current [inside design](../whale-inside.md). Not in use. Scripts are in `model-projects/nfc-reader/whale/studies/`.

Strategy 3 was modelled in full before the owner chose supports.

![Four renders: assembled, exploded with the solid cap, the open body and the chassis, cut open on the axis, and the three parts as printed.](../../assets/enclosure/whale-three-parts.png)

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

**Outcome.** Dropped for the supported one-piece top.
