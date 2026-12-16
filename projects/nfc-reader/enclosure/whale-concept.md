# Whale enclosure concept · V2

**Superseded for the outside.** The [outer shape study](whale-shape.md) replaces the boxy profile and the separate tail below. The inside sheets stay as input for later rounds.

**2026-12-16 · Concept for review, before CAD.** This follows the [V2 upright box](README.md) with a final toy shape. The boards, battery and winged switch are the V2 parts. The harness needs new lengths. The geometry is a scaled 2D concept. It has not been modelled, printed or fitted.

![Owner's whale reference: a teal pebble body with a raised tail, a face on the long side, a white belly band and USB-C at the head end.](../assets/enclosure/whale-reference.png)

The reference sets the mood. V2 has no display, so the blowhole screen becomes the tag mark.

## Goals from the V2 review

| V2 issue or request | Concept response |
| --- | --- |
| The lid had overhangs, mostly from the side-loaded nut pockets | Each part prints flat on the bed without supports. Every outward-growing face stays at **45° or steeper**. |
| Side-loaded nuts need bridges that are hard to clean | **M3 × Ø5 × 4** threaded inserts, pressed in from the lid's open rim side. |
| White belly | The whole bottom tray prints in white. The seam is the belly line. No extra part or screw. |
| Reader should be centred on the animal | PN532 centred on the body. The charger moves into the nose and the ESP32 toward the tail. |
| A tag mark without squares or Wi-Fi arcs | Six engraved symbol proposals below. The owner likes the **spout**. |
| A smooth tail without overhangs | A separate tail printed standing up, with every underside at 45° or steeper. |
| A reader fixing clearly away from the battery | No reader screw. Two lid pins locate the board through its holes. |
| Placement first, but keep the current wiring in mind | The reader turns 180° so its I²C pads face the ESP32. Only the 5 V pair gets longer. |
| How a floor switch is held | A raised pad with snap hooks and a 45° funnel for the slider. No screws. |

## Layout

![Top view at 5 px/mm: whale outline about 94 × 72 mm, PN532 centred, battery under it, charger in the nose with USB-C on the axis, ESP32 toward the tail, floor switch, three inserts and the tail position.](../assets/enclosure/whale-layout.svg)

Coordinates are in millimetres from the PN532 centre. **x** runs head to tail, **y** runs face side to back.

| Part | Placement |
| --- | --- |
| Body | Outline made from two joined rounded curves (superellipses). Inner half-lengths **44.2 mm** at the head and **46 mm** at the tail, inner half-width **34 mm** and a **1.8 mm** wall. That gives about **94 × 72 mm**, plus the tail, compared with 82 × 74 for V2. |
| PN532 | Centred at x −21.4 to 21.4 and y −20.3 to 20.3, at the V2 height. Turned **180°** so the I²C pads face the tail. Its holes are then near (14.1, −12.5) and (−13.9, 13.0). |
| Battery | On the floor under the reader at x −14.4 to 19.0, with its **52 mm** side across the body. |
| Charger | In the nose at x −43.8 to −14.4, centred on the axis. Its USB-C mouth is in the nose wall. Thin the wall locally to **1.5 mm** so the mouth stays flush. |
| ESP32 | Loose seat at x 25 to 43, with its USB facing the face side. The plug has about **18 mm** of room with the lid off. |
| Switch | Moved to the floor under the head, at the face side, so the parent operates it. The slot and wing guides rise from the floor. [Switch measurements](switch.md) |
| Reader support | Four floor posts at the reader's head and tail edges, outside the battery. Two lid pins locate the board and press it down. [Reader hold](#reader-hold) |
| Screws | Three, at (−31, 23), (34, 21) and (34, −21). |

The concept script checks every part corner and insert against the inner outline. All pass. Two clearances remain tight. The charger corners sit at **0.995** of the outline, where 1.0 is the inner wall. The tail-end reader posts clear the battery by **0.2 mm**. The CAD stage should settle both.

## Part split and printing

![Side view from the face side with a teal lid, white belly tray and separate teal tail printed standing up. Section across the reader showing the 45° shoulders, the belly tuck, the battery and the reader under lid pads. Print orientation notes for each part.](../assets/enclosure/whale-sections.svg)

| Part | Colour | Print orientation |
| --- | --- | --- |
| Lid | Teal | **Tap face down.** The flat plateau over the reader is on the bed. The shoulder grows outward at 45° at most, rounding toward vertical. Below the widest point the wall leans back in to the seam. Insert posts, reader pads and ribs rise straight up. |
| Belly tray | White | **Floor down.** The belly tucks in at 45° over the lowest **8 mm**, which keeps the 52 mm battery inside the floor. Posts, guides and screw wells rise from the floor. The only overhang is the **1.4 mm** ring where each screw head seats, hidden inside its well. |
| Tail | Teal | **Standing up,** as it is used. [Tail](#tail) |

The seam is high at the chin (about **12 mm**) and low at the tail (about **7 mm**). A curved seam prints without overhangs because each part's rim is the top of its print. The USB-C opening sits entirely in the white chin. The section shows the PN532 **7.4 mm** below the outer tap face, as in V2. The face (eyes, smile, cheeks) sits on the lid's upper shoulder, as shallow engravings for paint.

## Threaded inserts

![Press-in insert detail: Ø9 teal lid post with the insert entering from the seam side, white tray column with an Ø6.1 head well and Ø3.3 clearance hole.](../assets/enclosure/whale-insert.svg)

| Feature | Trial geometry |
| --- | --- |
| Insert | **M3 × Ø5 × 4**, owner supplied. Press or gently hammer it in. |
| Lid post | **Ø9**, at least 4 perimeters. Press hole **Ø4.5–4.6**, **4.6 mm** deep, plus an **Ø3.3** relief beyond it for the screw tip. |
| Tray column | **Ø6.1** head well opening at the bed, with an **Ø3.3** clearance hole. The well depth follows the seam height, so one screw length (**M3 × 10**) works everywhere. |

Pulling the lid off loads each insert toward its open end, so the hold comes entirely from the knurl grip. Print a test piece first. Hammer an insert into holes of **Ø4.4, 4.5, 4.6 and 4.7 mm**, then pull on a screw by hand. Use the tightest hole that seats the insert square without splitting the post. If hammered inserts prove weak, heat-set them with a soldering iron in an **Ø4.2** hole.

## Tail

![Tail seen from the head as a Y with fluke undersides at 45–50°, seen from the face side as a stalk leaning toward the tail, and its base fixed to the plateau with an insert, an oval key and one screw from inside.](../assets/enclosure/whale-tail.svg)

The tail is a separate teal piece, printed standing up in the orientation it is used. Its flat base is on the bed. The fluke undersides rise at **45–50°**. The stalk leans toward the tail, so its tail-side edge is the underside and stays at **58° or steeper**. The head-side edge faces up. The CAD can round every edge within these limits. That gives the smooth shape without supports.

The tail is about **45 mm** across the flukes and **32 mm** tall above the plateau. It sits on the flat plateau near its tail end. An oval key on the base drops into a **0.8 mm** recess in the plateau, so the tail cannot turn. The recess is on the bed side of the lid, so it prints first. Fix the tail with one **M3 × 6** from inside the lid into the same M3 × Ø5 × 4 insert, pressed into the base after printing. The screw is reachable with the lid off. Glue is the no-screw alternative.

## Reader hold

![Top view of the PN532 turned 180° over the battery, with four floor posts, two lid pins at its mounting holes and the I²C pads facing the ESP32. Section through a hole: lid pad and pin, board, and the battery 4.8 mm below the pin tip.](../assets/enclosure/whale-reader-hold.svg)

The reader needs no screw. Two pins hang from the tap face. Each pin is **Ø2.6** in the board's **Ø3.1** hole, with an **Ø6** pad that presses the board around the hole. In the face-down lid print the pins grow straight up. The pin tips stay **4.8 mm** above the battery. Four floor posts carry the board's head and tail edges, outside the battery. Nothing is fixed to the floor under the battery, so the battery lifts out once the reader is off. The board is free to lift when the lid is open, and closing the lid locks it.

## Wiring

![Harness in the whale layout: short I²C and power wires from the reader pads at its tail edge to the ESP32 pin row, a longer 5 V pair from the charger over the battery, and the battery lead through the floor switch to the charger JST-PH.](../assets/enclosure/whale-wiring.svg)

Placement comes first. The harness follows it with small changes. The ESP32 sits with its USB facing the face side, so its 5V, G, 3V3, 4 and 3 pin row faces the reader's I²C pads.

| Run | Wires | Estimate | Change |
| --- | --- | --- | --- |
| Reader | G, 3V3, SDA (GPIO4), SCL (GPIO3) | About **30–40 mm** each, with a 12 mm drop | Shorten |
| 5 V supply | Charger 5V and G to ESP32 5V and G | About **70–80 mm**, over the battery and under the reader | Lengthen |
| Battery | Pack + through the floor switch, pack − straight to the JST-PH | About **40–50 mm** | Reuse |

Turn the pouch so its leads leave from the head-side corner on the face side, next to the switch. A plug on the 5 V pair, as in the [V2 notes](../version-2.md), lets the ESP32 come out for USB programming. These lengths are estimates. Measure the actual pads, pins and charger terminals before cutting.

## Floor switch

![Section along the slider travel: the switch face down on a raised pad, snap hooks over the wing tips, and a 45° funnel in the underside ending at the slider slot. Top view of the pad with hooks and side ribs.](../assets/enclosure/whale-switch.svg)

The switch lies face down on a pad raised **3 mm** above the floor. Its slider points down through a **6.5 × 3.3 mm** slot. Under the slot, a 45° funnel opens into the underside, so the slot needs no bridge. The slider tip stays **0.6 mm** above the table, so the box sits flat. A child cannot easily reach it, and a parent uses a fingertip or a pen.

| Fixing | Note |
| --- | --- |
| Snap hooks (drawn) | No hardware. A hook over each wing tip, with a **0.8 mm** catch small enough to print without support. Side ribs stop the switch sliding with the slider. |
| Two M2 self-tapping screws | Preferred now, because they keep the switch removable. The wings have **Ø2.4 mm** holes. The pilot holes rise from the pad, so no overhang. |
| V2 side mount instead | The [proven wing slots](switch.md) on the back wall near the head, closed by the lid. The slider stays sideways at seam height. |

## Tag mark proposals

![Six marks centred over the reader on the teal top: spout, little fish, drop, bubbles, starfish and heart.](../assets/enclosure/whale-tag-marks.svg)

Engrave the mark **0.6 mm** into the tap face. It is the bed side of the lid, so the recess prints first with no support. Fill it with paint or leave it as texture. Keep the face flat for tags.

| Mark | Note |
| --- | --- |
| 1 · Spout | Recommended. The whale blows where the tag goes, replacing the reference's screen. |
| 2 · Little fish | Feed the whale. One closed shape. |
| 3 · Drop | Simplest to engrave and paint. |
| 4 · Bubbles | Playful. The thin rings are harder to paint. |
| 5 · Starfish | Strong outline. Also fits the earlier manta. |
| 6 · Heart | Not sea themed. |

## Open decisions

1. Accept the size and layout, about 94 × 72 mm plus the tail.
2. Use the white tray as the belly, or a separate belly piece.
3. Fix the tail with a screw or glue.
4. Mount the switch on the floor with snap hooks, or use the V2 side mount.
5. Tag mark: spout, pending confirmation.

## Before CAD

- Hammer inserts into the test piece and choose the press hole.
- Measure the actual V2 reader height and wiring above the PCB before fixing the 7.4 mm reader depth.
- Measure the switch slider throw for the floor slot, and check whether the wings have screw holes. [Switch measurements](switch.md)
- Measure the actual PN532 I²C pad and ESP32 pin positions and the charger 5 V terminals before cutting the new harness.
- In the CAD model project, add an automatic check that flags overhangs steeper than 45° for each part in its print orientation.

The concept sheets come from two local scripts, `.cache/whale-concept/draw_whale_concept.py` and `draw_whale_details.py`. The fit results are in `fit.txt` in the same folder.
