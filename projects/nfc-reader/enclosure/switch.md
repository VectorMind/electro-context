# Winged switch

The switch sits on the floor under the whale's head, on the face side. See the [inside design](whale-inside.md). The V2 box's side mount is in the [archive](archive/01-v2-box.md#winged-switch-side-mount).

## Measurements

![Measurement sheet for the winged switch in three views, drawn to scale as it sits in the whale: metal face and wings down, slider pointing down, lugs up. Side view: span 19.6, body 10.5 by 5.8, wing 0.5, slider projecting 4.0, lugs 3.2 long at 2.7 spacing, wing tip to the near slider edge 6.8 at one end (E) and 10.0 at the other (F). End view: frame and body both 5.7 across, slider 2.9 wide and 1.3 from the frame edge. Top view: Ø2.4 holes with centres 2.3 from each wing tip, centred across the wing (J).](../assets/enclosure/whale-switch-measure.png)

| Letter | Feature | Measurement |
| --- | --- | --- |
| | Overall wing span | **19.6** |
| | Body length × height | **10.5 × 5.8** |
| | Wing thickness | **0.5** |
| | Slider, square, and its projection from the metal face | **2.9**, projecting **4.0** |
| A | Frame and wing width, across the wings | **5.7** |
| B | Plastic body depth, across the wings | **5.7** |
| C | Lug length above the body | **3.2** |
| D | Lug spacing, centre to centre | **2.7** |
| E | Wing tip to the near slider edge, slider at one end | **6.8** |
| F | Same wing tip to the near slider edge, slider at the other end | **10.0**, so the travel is **3.2**. |
| G | Frame edge to the slider, across | **1.3**. The slider is centred: 1.3 + 2.9 + 1.3 ≈ 5.7. |
| H | Wing hole | **Ø2.4**, its edge **1.1** from the wing tip, so its centre is **2.3** from the tip. |
| J | Wing side edge to the hole centre | **Centred** across the wing. |

All values are in millimetres, from the owner on 2026-12-16 and 2026-12-17. The switch is symmetric, so the ON end is set by the belly mark: the owner turns the switch to match it when fitting. The sheet comes from `model-projects/nfc-reader/whale/switch_measure.py`.

## Fixture concept

**Status, 2026-12-17: in the model, for review.** The tray is merged into the white belly, so the switch holder is a cradle that grows straight up from the belly floor. It prints with the belly, upright and without supports.

![Switch fixture concept in four views. A, a section across the switch seen from the nose: the switch lies metal face down on a pad 3.1 mm above the belly floor, its slider points down into a 45° funnel, and its body and lugs stand clear of the white belly wall and the thick teal top wall above the seam. B, a section along the slider travel: two M2 screws pass through the wing holes into blind pilot holes in the pad, the slider is shown at both ends of its 3.2 mm travel, and the funnel opens to the table. C, a top view of the pad, 21.2 by 8.1 mm, with the 6.7 by 3.5 mm slider slot between the two screw heads and the switch outline dashed. D, the underside seen from below: the 11.7 by 8.5 mm funnel mouth with the slider inside it, and a red dot beside the mouth marking the ON end.](../assets/enclosure/whale-switch-fixture.png)

| Feature | Concept |
| --- | --- |
| Placement | Switch centre at x = −26.2, y = −20.75. The wings run head to tail, so the slider moves along the body. |
| Pad | **21.2 × 8.1 mm**, top at z = **4.7**, which is 3.1 mm above the 1.6 mm floor. The metal face and wings rest on it. |
| Slider | Points down through a **6.7 × 3.5 mm** slot: the 2.9 mm slider, 3.2 mm of travel and 0.3 mm of clearance at each end. The slot is centred 0.05 mm off the switch centre, following E and F. The slider tip sits **0.7 mm above the table**, so the whale stands flat and the table can't move the switch. |
| Finger access | A 45° funnel under the slot opens to an **11.7 × 8.5 mm** mouth in the underside. It leaves at least **1.45 mm** of plastic beside each pilot hole and prints upright without supports. |
| Screws | Two **M2 × 4** self-tapping screws for plastic, through the wing holes at ±7.5 mm from the centre. They hold the switch down and take the slider push. The switch can be unscrewed for rework. |
| Pilot holes | **Ø1.7 mm**, blind, 3.7 mm deep into the pad. They close 1 mm above the table, so nothing shows underneath. The screw threads into the printed plastic, which is enough for a light switch. Drive it by hand and stop when the wing is snug. A drop of glue fixes a stripped hole. |
| Screw head | A pan head up to about Ø3.8 clears the switch body by **0.35 mm**. |
| ON mark | A **Ø1.8 × 0.5 mm** dot engraved in the underside, on the back side of the funnel mouth, beside its tail half. Slider toward the dot means ON. Fit the switch so its ON end is the tail end. The dot sits on the print bed face, so it needs no support. |
| Wires | The three lugs point up. The leads bend inward, toward the charger JST and the battery, and stay flexible. |

**Fit.** The switch body and lugs clear the white belly wall by **0.8 mm** and the teal top by **1.8 mm**. The wing tips clear the belly wall by **1.7 mm**. The earlier 1.4 mm overlap came from a conservative 10.5 × 14.5 mm box with wires, not from the switch. The cradle is built in `model-projects/nfc-reader/whale/parts2.py`, which holds the switch constants (`SW_*`). `model-projects/nfc-reader/whale/switch_fixture.py` draws the sheet from the built belly and writes `switch-fixture.png` and `switch-fixture.json`.
