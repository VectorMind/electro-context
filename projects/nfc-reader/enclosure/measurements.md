# Hardware measurements

Dimensions are in millimetres. Measure from extended straight PCB edges through rounded corners. Board coordinates use the component-side view. Keep original measurement photos in the NFC reader Drive home.

## Charger and USB-C

![Dimension drawings for the charger, USB-C and battery plug.](../assets/v2-measure-charger.svg)

| Feature | Reading or fit check |
| --- | --- |
| Bare PCB, width × depth × thickness | **19 × 29.4 × 1.6** |
| Mounting holes | Four symmetric **Ø2.47** holes. Treating **1.38** from the sides and **1.4** from the ends as rim distances gives center lines **x = 2.615, 16.385** and **y = 2.635, 26.765** from the front-left port-side corner. Check both diagonal screws on the actual board. The direct rear-right x reading differs by about **0.4 mm**. |
| USB-C receptacle | Mouth **9 × 3.1**. Center **9.5** from the left edge assumed. Mouth projects **1.5** past the PCB. Mouth bottom is level with the PCB top. |
| Height | **8.5** above the PCB top and **2** below its underside. |
| Cable and battery plug | Keep the receptacle mouth flush with the wall and the cable grip outside. Leave a finger path to the JST so the battery can be unplugged with the charger still screwed down. |

## Reader, battery and ESP32

| Feature | Reading or fit check |
| --- | --- |
| PN532 PCB and holes | **42.8 × 40.6 × 1.5**. Rear-left center **(7.3, 32.8)** and front-right center **(35.3, 7.3)**. Both **Ø3.1**. The origin is the front-left corner with the I²C pads on the left. [Original measurements and drawing](../enclosure.md#c--pn532-board-and-mounting-holes) |
| PN532 heights | V1 rigid reference **4.15** above PCB top and **3.5** below the PCB underside at solder points. V2 reports wires **3** above and solder **up to 1** below. Check the actual V2 assembly before fixing the cover height. |
| Battery pouch | **52 × 33.4 × 10**. Leave room for the lead exit, connector and removal. |
| ESP32 | **18 × 24**, including USB in the depth. Check harness slack and service USB access once located under the reader edge. |

The [switch measurements and mount](switch.md) are recorded separately.
