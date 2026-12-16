# NFC reader V2 enclosure

**Next shape:** the whale. The [outer shape](whale-shape.md) is accepted, and the [inside design](whale-inside.md) has settled the parts: a blue top printed with supports, a white belly and a component chassis.

The **light-blue bottom tray** holds the battery, switch and boards. The **dark top lid** is the tap face. The closed fit model is **82 × 74 × 28.2 mm**. All preview and assembly views show the box in its normal upright orientation.

![Four upright CAD views in reading order: battery placed first, PN532 installed above it, top lid hovering above the tray, and the closed box.](../.cache/v2-upright/upright-review.png)

| File | Format |
| --- | --- |
| Upright model | [Closed GLB](../.cache/v2-upright/assembly.glb) · [Lid-off GLB](../.cache/v2-upright/open-assembly.glb) |
| Light-blue bottom tray | [STL](../.cache/v2-upright/bottom-tray.stl) · [STEP](../.cache/v2-upright/bottom-tray.step) |
| Dark top lid | [STL](../.cache/v2-upright/top-lid.stl) · [STEP](../.cache/v2-upright/top-lid.step) |
| Local CAD and verification | [Build123d source](../.cache/v2-upright/enclosure_upright.py) · [Geometry checks](../.cache/v2-upright/verification.json) |

![Upright sections showing the reader above the battery, the reader screw pointing up, and an underside case screw engaging a nut in the top lid.](../assets/v2-enclosure-upright-section.svg)

## Assembly from above

1. Mount the charger and switch in the bottom tray. The left-side switch mount has **10 mm sideways** clearance to the charger PCB. Set the ESP32 in its shallow seat. [Switch details](switch.md)
2. Slip the PN532's upward-pointing nylon screw into its seat near the reader's rear-left hole. Place the **battery on the tray floor first**, aligned with the reader's right edge.
3. Lower the **PN532 above the battery**, with its chip and antenna side up. Put a nylon nut on the screw from above. The other supports and edge guides locate the board and prevent rotation. The modeled gap is **6.3 mm to the PCB** and **5.3 mm to the reported V2 solder joints**.
4. Lower the top lid. Its three pads descend to the upper pouch margins. Use the **two M3 case screws from the bottom** through the access wells into captive nuts in the lid. [Fastener details](fasteners.md)

To remove the battery, lift off the lid, release the nylon nut and lift out the PN532 first. The charger stays mounted.

## First-fit checks

The STEP parts use the same upright assembly coordinates as the preview. The lid STL keeps the use orientation for inspection. For slicing, place its flat tap face on the bed. The tray STL already rests on its flat outside floor.

CAD checks passed for the reader and battery insertion paths, lid approach, screw and nut loading, and switch sweep. Check the actual wing and screw fit, top pads, and **at least 5 mm** of clearance above the battery on the physical assembly. The nylon reader screw head dimensions are a trial assumption. Use the [hardware measurements](measurements.md) and local model source for the [CAD model project](../project.yaml) handoff. See the [V2 bench record](../version-2.md) for electrical tests.
