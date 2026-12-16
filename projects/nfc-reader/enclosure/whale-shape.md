# Whale outer shape study

**2026-12-16 · Outer shape accepted with the sketch tail.** This study models only the outer skin: the teal top with its tail as one part, and the white belly. The tail attempts that led here are in the [archive](whale-shape-archive.md). The inside continues in the [inside design](whale-inside.md).

![Three-quarter render of a teal whale with a domed top, a raised tail in one piece with the top, a white belly band, painted eye, smile and blush, a spout mark on top and USB-C in the white band at the head.](../assets/enclosure/whale-shape-hero.png)

## Shape

![Four renders: three-quarter, from behind, face side and from the head.](../assets/enclosure/whale-shape-views.png)

| Feature | Study value |
| --- | --- |
| Overall | **110 × 72 × 44 mm** including the tail. The dome is **33 mm** high. |
| Body | A rounded dome with a blunt head that narrows toward the tail. It is widest at the seam. |
| Tail | Part of the teal top, copied from the sketch. A short thick stock blends into the back, and two broad round flukes spread almost level in a **16°** V, about **49 mm** across. |
| Belly | A white band that drops straight down from the seam. A small chamfer at the table edge stays steeper than 45°. |
| Seam | A flat plane, tilted slightly: about **11.5 mm** high at the chin, falling toward the tail. |
| Face and mark | Eye, smile, blush and the spout mark are painted in the render only, to judge placement. They are not modelled yet. |

![Top view: the dome with the spout mark near the middle and the tail flukes at the back.](../assets/enclosure/whale-shape-top.png)

## How the tail stays in one part

The tail cannot rise above the tap face if the top prints tap-face down. In this study the top prints **rim down** instead:

- The seam is a flat plane, so the rim sits flat on the bed. The part is tilted by about 2.6°, which the slicer handles.
- The seam runs at the widest point of the body. Above the bed, the dome curves inward, so its outside needs no support.
- The stock leans back gently. The flukes spread almost level, so their undersides overhang, which the owner accepted for the sketch look.

![Overhang map: the top part as printed rim down and the belly as printed floor down. Red marks faces past 45°, orange 35–45°.](../assets/enclosure/whale-shape-overhang.png)

| Part | Faces past 45° | Where |
| --- | --- | --- |
| Teal top with tail | **90 mm²** of 11 300 mm² | Under the fluke lobes, outside. A small support or tree handles it. |
| White belly | **116 mm²** of 7 800 mm² | Short lengths of the bottom edge chamfer toward the tail. Steepening the chamfer there removes them. |

These numbers come from the mesh of this study. They cover the outside only.

**Cost of printing the top rim down.** The inside of the tap face becomes a ceiling, which is printed on supports. The [inside design](whale-inside.md) shapes it as one flat face.

## Print orientation and the seam

The seam is **level**, at **9.5 mm**, so the blue top's rim lies flat on the bed. The blue top prints rim down, smooth side up. The white belly prints floor down, so its floor is not a ceiling. The [inside design](whale-inside.md) has the parts and their supports.

The first shape had a seam rising **2.6°** toward the chin, with an **11.5 mm** belly band there. It was dropped to keep the rim flat on the bed.

## Open questions

None left for the outer shape. The fluke undersides are listed with the inside decisions in [whale-inside.md](whale-inside.md).

## Files

The model is a signed-distance description, meshed at 0.5 mm. It is a shape study and not a print file.

| File | Content |
| --- | --- |
| `.cache/whale-shape/whale_shape.py` | Shape parameters, renders, overhang map and mesh export. Values can be overridden in `params.json` next to it. |
| `.cache/whale-shape/whale-outer.glb` | Coloured preview mesh, for a 3D viewer. |
| `.cache/whale-shape/overhang.json` | Overhang areas for both parts. |

The script runs with its own local environment in `.cache/whale-shape/.venv`, which has numpy, scipy, Pillow, scikit-image and trimesh.
