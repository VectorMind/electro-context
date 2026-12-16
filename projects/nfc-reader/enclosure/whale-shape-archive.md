# Whale tail attempts · archive

**2026-12-16 · Archived.** These tail studies led to the accepted **S · Sketch tail** in the [whale outer shape study](whale-shape.md). The first study had a tall, slender tail reaching **57 mm** high and **116 mm** overall. The owner asked for a less prominent tail, then for more girth, then for width, then for a natural look closer to the sketch. Every option uses the same body. The scripts are in `.cache/whale-shape/`.

## Tail size options

![Three renders with the same body and camera. A, medium tail: 111 mm long and 48 mm high. B, compact: 106 mm long and 41 mm high. C, small, close to the sketch: 102 mm long and 36 mm high.](../assets/enclosure/whale-tail-options.png)

The first study's tail reached **57 mm** high and **116 mm** overall. The three options shorten the stalk and shrink the flukes together, keeping the same V angle and print limits. The body is unchanged at **33 mm** high. The parameters are in `.cache/whale-shape/tail_variants.py`.

| Option | Overall length | Height |
| --- | --- | --- |
| A · Medium | **111 mm** | **48 mm** |
| B · Compact | **106 mm** | **41 mm** |
| C · Small, close to the sketch | **102 mm** | **36 mm** |

## Tail girth on option B

The owner chose **B · Compact** and asked for more girth where it is thinnest, at the same length and height. The three variants thicken the neck below the flukes and the flukes themselves. Option B's neck is **8 mm** front to back. The neck is slightly flattened sideways in B, B1 and B2, and round in B3.

![Three renders of option B. B1, fuller neck: neck 10.4 mm, flukes 5.8 mm thick. B2, sturdy: neck 12.4 mm, flukes 6.6 mm. B3, chunky toy: neck 14.4 mm, round section, flukes 7.6 mm.](../assets/enclosure/whale-tail-girth.png)

| Variant | Neck, front to back | Fluke thickness × width | Overall |
| --- | --- | --- | --- |
| B1 · Fuller neck | **10.4 mm** | **5.8 × 11.2 mm** | 106 × 41 mm |
| B2 · Sturdy | **12.4 mm** | **6.6 × 12.6 mm** | 108 × 42 mm |
| B3 · Chunky toy | **14.4 mm**, round | **7.6 × 14 mm** | 108 × 42 mm |

Thicker parts are also stronger against a child's grip on the tail.

## Tail width on B2

The owner chose **B2 · Sturdy** and asked for six random fluke combinations to judge the tail width. Each combination draws a fluke length, width, V angle and backward lean within print-safe limits, with the V never flatter than **45°**. The stalk end moves down as the flukes grow, holding the tail top at B2's **42 mm**. All six stay at **108 × 42 mm** overall. The combinations are seeded in `.cache/whale-shape/tail_width.py`, with values in `tail-width.json`.

![Six renders of tail B2 sorted by fluke span: W1 22 mm, W2 26 mm, W3 28 mm, W4 29 mm, W5 34 mm and W6 34 mm, all 108 × 42 mm overall.](../assets/enclosure/whale-tail-width.png)

| Combination | Span | Fluke length × width | V angle | Lean |
| --- | --- | --- | --- | --- |
| W1 | **22 mm** | 17 × 13 mm | 50° | 11° |
| W2 | **26 mm** | 20 × 12 mm | 46° | 24° |
| W3 | **28 mm** | 26 × 12 mm | 55° | 19° |
| W4 | **29 mm** | 23 × 12 mm | 46° | 15° |
| W5 | **34 mm** | 29 × 11 mm | 49° | 11° |
| W6 | **34 mm** | 32 × 11 mm | 54° | 12° |

The span is measured across the flukes above 26 mm. At a fixed height, the 45° V limits the span to about **34 mm**. A wider tail needs a flatter V and adds overhang under the flukes.

## Natural tails, closer to the reference

The owner found the reference's compact tail more natural than W1–W6. Compared with the reference, those tails had a thin stalk, long narrow flukes and a steep V. In this set the tail flows out of the back with a thick neck. The flukes are broad paddles with a clear notch, spreading in a shallower V of **26–42°**. A V flatter than 45° adds a small overhang under the flukes, measured here per option. The height stays near **43 mm**. The combinations are seeded in `.cache/whale-shape/tail_width.py`, with values in `tail-natural.json`.

![Six reference-like tails sorted from the flattest to the steepest V: N1 26°, N2 30°, N3 33°, N4 36°, N5 39° and N6 42°. Each has a thick neck, broad flukes, a span of 35–38 mm and 23–63 mm² of overhang under the flukes.](../assets/enclosure/whale-tail-natural.png)

| Option | V angle | Span | Fluke length × width × thickness | Neck | Overhang |
| --- | --- | --- | --- | --- | --- |
| N1 | 26° | **38 mm** | 22 × 15 × 8 mm | 13 mm | 57 mm² |
| N2 | 30° | **38 mm** | 23 × 13 × 6 mm | 13 mm | 54 mm² |
| N3 | 33° | **37 mm** | 23 × 14 × 7 mm | 12 mm | 63 mm² |
| N4 | 36° | **37 mm** | 23 × 15 × 7 mm | 13 mm | 36 mm² |
| N5 | 39° | **35 mm** | 23 × 13 × 7 mm | 14 mm | 23 mm² |
| N6 | 42° | **38 mm** | 25 × 15 × 7 mm | 14 mm | 28 mm² |

All six are **110–113 mm** long overall. The overhang sits on the outside, under the fluke lobes, and stays under 0.7 cm² in every option. A small support or a careful slicer setting handles it.

## Tail copied from the sketch

N1–N6 looked alike because every value stayed in a narrow range, and the three-quarter view hides the V angle. **S** copies the sketch's tail as closely as the model allows, ignoring the print limit. It has a short thick stock blended into the back, and big round paddles spread almost level, in a **16°** V. The fluke plane faces forward and leans back **30°**. The parameters are in `.cache/whale-shape/sketch_tail.py`.

![The owner's sketch beside two renders. S, the sketch tail: 16° V, 49 mm span, 109 × 44 mm overall, 90 mm² of overhang. N4: 36° V, 37 mm span, 112 × 43 mm, 36 mm² of overhang.](../assets/enclosure/whale-tail-sketch.png)

| Option | V angle | Span | Fluke length × width × thickness | Overall | Overhang |
| --- | --- | --- | --- | --- | --- |
| S · Sketch tail | 16° | **49 mm** | 28 × 20 × 8 mm | 109 × 44 mm | 90 mm² |
| N4 | 36° | **37 mm** | 23 × 15 × 7 mm | 112 × 43 mm | 36 mm² |

The broad near-level paddles are what make the sketch's tail read as natural. The overhang under the flukes grows to about **0.9 cm²**, still on the outside. Two differences from the sketch remain. In the sketch the flukes sit lower, closer to the back, and the body's back rises into the tail more gradually. The sketch's body is also flatter and wider than this study's dome.

**Outcome.** The owner accepted S. Its values are now the defaults in `.cache/whale-shape/params.json`.
