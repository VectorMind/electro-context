# Flat-top whale in two supportless parts

**2026-12-17 · Rejected.** The owner said this went in the wrong direction: it redesigned the whole whale when only a small change to the outer body was wanted. The follow-up is the [flat top and lowered tail](12-lowered-tail.md) on the accepted shape. Scripts are in `model-projects/nfc-reader/whale/studies/`.

**The request.** Bring the tail down to body height, put a square flat with a symbol over the tag, print the top upside down and the belly upright, both without supports, and drop the separate component chassis.

## What was built

![The two-part whale from above: a square tap flat with the spout mark, the slopes falling straight to the seam, and a tail ending level with the flat.](../../assets/enclosure/whale-flat-top.png)

![The two parts cut open: the upside-down top with its cavity, and the upright white belly with the reader, battery, charger and ESP32 mounted inside.](../../assets/enclosure/whale-flat-inside.png)

![Both parts as printed, with the faces past 45° marked.](../../assets/enclosure/whale-flat-print.png)

| Part | Prints on | Size (mm) | Overhang past 45° |
| --- | --- | --- | --- |
| Teal top with tail | The tap flat, upside down | 120 × 71 × 23.5 | **0.17 cm²**, at the tail root |
| White belly with mounts | Its floor | Whale footprint × 9.5 | **0.14 cm²**, along the bottom edge |

- **Flat.** Square, x −31…24, y ±24.5, with R15 corners, at z = 33.
- **Slopes.** Every outer slope was forced to at least **48°** from the bed so the upside-down top needed no support. This straightened the nose and the back into cones.
- **Tail.** Lowered to end level with the flat. The whale became **120 mm** long and **33 mm** high.
- **Inside.** The belly carried the reader, battery, charger and ESP32 directly, replacing the chassis.

## Why it was rejected

The 48° rule changed the whole silhouette. The round dome became a flat-topped cone, and the nose and back lost their curves. The owner wanted the accepted shape with only a small flat on top and a lower tail.

## Lessons for the model

These fixes stay useful in later part scripts:

- Build the cavity from a true distance field, so the wall thickness is even.
- Run marching cubes at level 0.01, not 0, so flat faces do not break into fragments.
- Invert a mesh whose volume comes out negative.
- Render through a safe field, `min(g, sdf_of(g < 0))`, so the ray stepping leaves no holes.
- Overlap the clearance field by 0.3 mm across the seam, so the seam leaves no slit.

Files: `parts4.py`, `parts4.json`, `part-s4-top.stl`, `part-s4-belly.stl`.
