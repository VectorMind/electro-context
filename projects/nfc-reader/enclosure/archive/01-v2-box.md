# V2 upright box

**2026-12-15 · Superseded** by the whale enclosure: [outer shape](../whale-shape.md) and [inside design](../whale-inside.md). The first two-part box: a light-blue bottom tray and a dark top lid.

The **light-blue bottom tray** holds the battery, switch and boards. The **dark top lid** is the tap face. The closed fit model is **82 × 74 × 28.2 mm**. All preview and assembly views show the box in its normal upright orientation.

![Four upright CAD views in reading order: battery placed first, PN532 installed above it, top lid hovering above the tray, and the closed box.](../../.cache/v2-upright/upright-review.png)

| File | Format |
| --- | --- |
| Upright model | [Closed GLB](../../.cache/v2-upright/assembly.glb) · [Lid-off GLB](../../.cache/v2-upright/open-assembly.glb) |
| Light-blue bottom tray | [STL](../../.cache/v2-upright/bottom-tray.stl) · [STEP](../../.cache/v2-upright/bottom-tray.step) |
| Dark top lid | [STL](../../.cache/v2-upright/top-lid.stl) · [STEP](../../.cache/v2-upright/top-lid.step) |
| Local CAD and verification | [Build123d source](../../.cache/v2-upright/enclosure_upright.py) · [Geometry checks](../../.cache/v2-upright/verification.json) |

![Upright sections showing the reader above the battery, the reader screw pointing up, and an underside case screw engaging a nut in the top lid.](../../assets/v2-enclosure-upright-section.svg)

## Assembly from above

1. Mount the charger and switch in the bottom tray. The left-side switch mount has **10 mm sideways** clearance to the charger PCB. Set the ESP32 in its shallow seat. [Switch measurements](../switch.md)
2. Slip the PN532's upward-pointing nylon screw into its seat near the reader's rear-left hole. Place the **battery on the tray floor first**, aligned with the reader's right edge.
3. Lower the **PN532 above the battery**, with its chip and antenna side up. Put a nylon nut on the screw from above. The other supports and edge guides locate the board and prevent rotation. The modeled gap is **6.3 mm to the PCB** and **5.3 mm to the reported V2 solder joints**.
4. Lower the top lid. Its three pads descend to the upper pouch margins. Use the **two M3 case screws from the bottom** through the access wells into captive nuts in the lid. [Fastener details](#two-underside-enclosure-screws)

To remove the battery, lift off the lid, release the nylon nut and lift out the PN532 first. The charger stays mounted.

## First-fit checks

The STEP parts use the same upright assembly coordinates as the preview. The lid STL keeps the use orientation for inspection. For slicing, place its flat tap face on the bed. The tray STL already rests on its flat outside floor.

CAD checks passed for the reader and battery insertion paths, lid approach, screw and nut loading, and switch sweep. Check the actual wing and screw fit, top pads, and **at least 5 mm** of clearance above the battery on the physical assembly. The nylon reader screw head dimensions are a trial assumption. Use the [hardware measurements](../measurements.md) and local model source for the [CAD model project](../../project.yaml) handoff. See the [V2 bench record](../../version-2.md) for electrical tests.

## Winged switch side mount

The switch mounted on the left wall near the USB-C end, with a **10 mm** sideways gap to the charger PCB. [Switch measurements](../switch.md)

The **0.90 mm** trial slots let the wings rock. The first enclosure model uses **0.72 mm** slots and shallow V body guides with a wider entry and a snug seat. Check that the switch can be pushed home by hand and stays steady under slider pressure. Keep the rear open for the terminals and wires.

The two wings drop into the light-blue bottom tray from above. The top lid closes the slot mouths and completes the recessed slider opening. The model puts the tip at the exterior plane when the wings are against their front seat, with about **2.45 mm** of usable projection into the finger recess. Check both stops with the lid installed. The actual slider sweep, grip and soldered wire fit remain to be verified.

## Two underside enclosure screws

Two M3 screws enter through the bottom of the tray and tighten into captive nuts in the top lid. Deep access wells at the left-rear and right-front corners let the short screws and driver reach a seat near the seam. The wells sit outside the battery and reader envelopes.

![Upright cross-sections showing both the nylon PN532 fixing and the underside cover screw.](../../assets/v2-enclosure-upright-section.svg)

### How the nut is held

Slide the nut into the lid boss from the inside of the box. Two opposing flats stop rotation, a closed end sets the depth, and the cavity holds the nut on both axial faces. The small bearing ledge on the tray side takes the screw load. A tongue on the tray blocks the side entry when the lid is closed.

Print the shell tap-face down. In that orientation, the bearing ledge is the bridge over the side-loaded cavity, with support at the two side walls. Open the bridge only for the screw passage. Keep the tip in a blind relief inside the shell.

### First-fit dimensions

| Feature | Measured hardware | Trial geometry |
| --- | --- | --- |
| Screw | M3, **7.5 mm** long, **2.9 mm** outside diameter, **4.9 mm** head diameter | **Ø3.3 mm** clearance hole and **Ø6.1 mm** driver well with a flat seat. |
| Hex nut | **5.4 mm** across flats, **2.43 mm** thick | Pocket **5.65 mm** across flats and **2.7 mm** tall. |
| Grip stack | Confirm whether **7.5 mm** was measured from under the head or includes the head. | The seat is **1.6 mm** below the seam. The lid's bearing ledge adds **1.4 mm**, for **3.0 mm** from the head seat to the nut face. |
| Screw tip | Allow for extra protrusion if the full **7.5 mm** is under the head. | Allow **2.5 mm** beyond the seated nut for the screw tip. |

Check on the print that the nut slips in, the screw starts by hand and catches the full nut, and tightening pulls the seam closed before the tip bottoms. Check the bridge for sag, the fit of the screw head in the recess, and whether the nut needs the detent with the cover off.

### PN532 screw

The reader has its own captive nylon screw pointing up from the left-rear tray ledge. Slide its head in from the side. The PN532 drops over the shank after the battery has been placed, and a nylon nut secures the reader from above. The trial assumes an **M3 × 6 mm nylon hex-head screw** with a **5.5 mm across-flats, 2 mm tall head**. Check the actual head before printing the final fit. Three ledge contact points and edge guides support the PCB and prevent rotation.
