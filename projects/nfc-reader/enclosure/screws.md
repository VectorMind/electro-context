# Screws and inserts

Every screw and insert the whale needs. Update this table and the drawing whenever a fastener changes. All values are in millimetres.

| | Type | Dimensions | Quantity | Where | On hand |
| --- | --- | --- | --- | --- | --- |
| **A** | M3 machine screw, flat under the head | **7.5** overall, head **Ø4.9**, about 1.5 high | **4** | 3 close the body from below, 1 holds the PN532 | Yes, owner 2026-12-18 |
| **B** | M2 self-tapping screw for plastic | **4** under the head, head Ø3.8 at most | **3** | 2 in the switch wings, 1 in the charger's nose hole on the back side, all into Ø1.7 holes | To confirm |
| **C** | M3 press-in insert | Outside **Ø5**, **4** long | **4** | 3 in the top's posts, 1 in the belly's reader tower | To confirm |

![Top row, dimensions: A, the M3 screw, 7.5 overall with a Ø4.9 head about 1.5 high and about 6 of thread; B, the M2 self-tapping screw, 4 long with a head of at most Ø3.8; C, the M3 insert, Ø5 outside and 4 long; and a list of where each goes. Bottom row, sections of the four joints: the body screw passes a Ø5.6 hole in the belly, lands on a 45° cone and threads into an insert in the teal top; the reader screw goes down through the PN532 board into an insert in the belly tower; the switch screw goes down through the wing into the belly; the charger screw goes down through the board hole into its seat, beside the shelf.](../assets/enclosure/whale-screws.svg)

## Length check for screw A

The 7.5 is taken as the overall length, which matches the 7.4 overall and 1.47 head [measured on 2026-11-28](../enclosure.md#fastening-options--design-discussion). If 7.5 turns out to be the length under the head, the screw still fits.

| Joint | Thread in the insert, 6 under the head | Room left above the tip, 7.5 under the head |
| --- | --- | --- |
| Body | **3.5** of 4 | 2.1 |
| Reader | **4** of 4 | 1.1 |

## Length check for screw B

The holes end 1 mm above the table, so don't use a screw longer than 4.

| Joint | Clamped | Thread in the plastic | Room left below the tip |
| --- | --- | --- | --- |
| Switch | 0.5 wing | **3.5** | 0.2 |
| Charger | 1.6 board, hole Ø2.47 | **2.4** | 0.8 |

Drive it by hand and stop when the board is snug. See the [charger holder](whale-inside.md#white-belly) and the [reader mount](whale-inside.md#reader-mount).

The drawing comes from `model-projects/nfc-reader/whale/screws_svg.py`.
