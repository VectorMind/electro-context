# Lowered tail for printing the top upside down

**2026-12-17 · Rejected.** The flat top from this attempt was kept, at z = 31, in the [outer shape](../whale-shape.md#flat-top-and-tag-mark). Lowering the tail spoiled its look, and printing upside down still needed supports, so the tail went back to the sketch tail and the top prints rim down with supports. Scripts are in `model-projects/nfc-reader/whale/studies/`.

The goal was to print the teal top upside down on the flat with only a brim, so the tail had to come down to the flat's height.

**Tail.** Three ways to bring the tail top from 43.5 down to 31:

![Accepted shape beside variants A and C, from the face side and from behind. A: the same tail, its tip 12.5 mm lower. C: the tail turned back 18°, longer and flatter.](../../assets/enclosure/whale-flat-tail.png)

| Variant | Change | Tail top | Length |
| --- | --- | --- | --- |
| Accepted | none | 43.5 mm | 109 mm |
| **A · Tip drops** | Tail end down **12.5 mm**, the bend down 6.25 mm | **31 mm** | 110 mm |
| B · Whole tail drops | Tail end and bend both down 12.5 mm | 31 mm | 110 mm |
| C · Tail turns back | Tail turned back **18°** about its root | 31 mm | 115.5 mm |

**A** keeps the tail look best. **B** looks almost the same as A ([sheet](../../assets/enclosure/whale-flat-tail-variants.png)). **C** reads as a longer, more horizontal tail. In every variant the tail is about as tall as the whale, so its underside now reaches the table behind the belly.

**Printing upside down still needs support.** On the flat, the dome shoulders face the bed. In variant A about **35 cm²** of outer surface is past 45°, in a ring within 6 mm of the bed around the flat. Another 10 cm² is under the tail. A brim holds the edges down but does not carry these faces. They need supports from the bed, short ones, or the parts4-style straight slopes that were [rejected](11-flat-top-two-part.md).

![Variant A seen from the bed side when printed on its flat: the blue flat on the bed and the fluke tips, surrounded by a broad red ring of faces past 45°.](../../assets/enclosure/whale-flip-overhang.png)

| Height above the bed | 0–1 mm | 1–3 mm | 3–6 mm | 6–12 mm |
| --- | --- | --- | --- | --- |
| Faces past 45° | 4.7 cm² | 10.9 cm² | 14.3 cm² | 5.1 cm² |

Files: `flat_top.py` with `params-flat-drop.json`, `params-flat-even.json` and `params-flat-tilt.json`; `flip_overhang.py`, `flip_map.py` and `flip-overhang.json`.
