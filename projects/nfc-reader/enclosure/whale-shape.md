# Whale outer shape study

**2026-12-17 · Accepted.** The outer skin of the whale: the teal top with its tail as one part, a flat tap face with a bubble ring, and the white belly. Earlier attempts are in the [archive](archive/README.md). The inside is in the [inside design](whale-inside.md).

![Three-quarter render of a teal whale with a domed top, a raised tail in one piece with the top, a white belly band, painted eye, smile and blush, a flat top with a ring of bubbles and USB-C in the white band at the head.](../assets/enclosure/whale-shape-hero.png)

## Shape

![Four renders: three-quarter, from behind, face side and from the head.](../assets/enclosure/whale-shape-views.png)

| Feature | Study value |
| --- | --- |
| Overall | **110 × 72 × 44 mm** including the tail. The dome is **31 mm** high, with a flat top about 53 × 40 mm. |
| Body | A rounded dome, flat on top, with a blunt head that narrows toward the tail. It is widest at the seam. |
| Tail | Part of the teal top. A short thick stock blends into the back, and two broad round flukes spread almost level in a **16°** V, about **49 mm** across. |
| Belly | A white band that drops straight down from the seam. A small chamfer at the table edge stays steeper than 45°. |
| Seam | Level, at **9.5 mm**. |
| Face and mark | Eye, smile, blush and the bubble-ring tag mark are painted in the render only, to judge placement. They are not modelled yet. |

![Top view: the flat top with the bubble ring around the tap area and the tail flukes at the back.](../assets/enclosure/whale-shape-top.png)

## How the tail stays in one part

The tail cannot rise above the tap face if the top prints tap-face down. In this study the top prints **rim down** instead:

- The seam is level, so the rim sits flat on the bed.
- The seam runs at the widest point of the body. Above the bed, the dome curves inward, so its outside needs no support.
- The stock leans back gently. The flukes spread almost level, so their undersides overhang, which the owner accepted for the look.

![Overhang map from four sides, the top as printed rim down and the belly floor down. Red marks faces past 45° under the fluke lobes and at the belly's bottom edge toward the tail, orange 35–45°.](../assets/enclosure/whale-shape-overhang.png)

| Part | Faces past 45° | Where |
| --- | --- | --- |
| Teal top with tail | **99 mm²** of 11 250 mm² | Under the fluke lobes, outside. A small support or tree handles it. |
| White belly | **127 mm²** of 7 840 mm² | Short lengths of the bottom edge chamfer toward the tail. Steepening the chamfer there removes them. |

These numbers come from the mesh of this study. They cover the outside only.

**Cost of printing the top rim down.** The inside of the tap face becomes a ceiling, which is printed on supports. The [inside design](whale-inside.md) shapes it as one flat face.

## Print orientation and the seam

The seam is **level**, at **9.5 mm**, so the blue top's rim lies flat on the bed. The blue top prints rim down, smooth side up. The white belly prints floor down, so its floor is not a ceiling. The [inside design](whale-inside.md) has the parts and their supports.

## Flat top and tag mark

**Flat.** The dome top is cut level at **z = 31**, which gives a flat about **53 × 40 mm** (17 cm²), about the size of the reader board (42.8 × 40.6). The edge is softened over about 0.5 mm. The reader top sits about **11 mm** below it.

**Tag mark.** A ring of sixteen bubbles on an oval round the tap area, growing in size round the ring. It is painted in the render only.

`params.json` holds `flat_top: 31` and `mark: bubbles`.

## Open questions

None left for the outer shape. The fluke undersides are listed with the inside decisions in [whale-inside.md](whale-inside.md).

## Files

The model is a signed-distance description, meshed at 0.5 mm. It is a shape study and not a print file.

| File | Content |
| --- | --- |
| `model-projects/nfc-reader/whale/whale_shape.py` | Shape parameters, renders, overhang map and mesh export. Values can be overridden in `params.json` next to it. |
| `Drive: Whale preview/whale-outer.glb` | Coloured preview mesh, for a 3D viewer. |
| `model-projects/nfc-reader/whale/build/overhang.json` | Overhang areas for both parts. |

The [whale README](https://github.com/VectorMind/model-projects/blob/main/nfc-reader/whale/README.md) explains the setup and the build.
