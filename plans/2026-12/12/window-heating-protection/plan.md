# Window contact history and emergency heating setback

Opened 2026-12-12. [Implementation record](implementation.md) · [Owner handoff](handoff.md)

The December 12 Bedroom opening around 16:00 produced no `heat_cut` transition. The live test at 16:12 produced both contact transitions and the thermostat reached 0% demand. Silent’s current collector stored link quality for both transitions while discarding `contact`.

Record native Boolean `contact` on the `network` measurement in the `mqtt` bucket. Keep the existing Zigbee device name, room and function tags. `true` means closed and `false` means open. Accept contact-only reports. Exclude MQTT retained replays and stale Zigbee snapshots from the new contact field. Record incoming observations without fabricating past openings.

Keep the normal contact-driven heating behavior. Add a separate emergency path for a sharp, sustained temperature drop near a window when the contact has failed to indicate open. Use the window-side ambient temperature and an independent fresh outdoor temperature. Select the outdoor-equivalent heating setpoint with a 5 °C minimum, round to a supported increment, and only issue a setback if the result is below the current target. Keep the thermostat in a heating-capable mode. Window closure must not restore the previous target automatically. The user can set a new target after the incident.

Record a warning event with room, source readings, time, requested setpoint and command outcome. Expose a recent-event list in Home Console Monitoring. The list needs a clear warning entry for the setback and must distinguish confirmed, failed and unconfirmed writes.

## Status, closed 2026-12-18

The sensors are at handle height in Bedroom, Office and Living Room, and the readings are collected. The calibration below is done for Bedroom and Office: 1.0 °C within 10 minutes. The warnings were deployed and turned off the same day, because temperature alone was judged not reliable enough. The notes for a better model are in the [spec](../../../../projects/home-automation/spec.md#window-contacts-and-emergency-setback). The automatic setback was not built, and sensor improvements are out of scope. If the setback is built later, it must respect **Heat anyway**, and Living Room's Shelly valve pauses with `system_mode` off rather than a 5 °C target. [Replay results](implementation.md#2026-12-18--calibration-and-warning-only-detector)

## Calibration approach

Resume after the owner has moved the window-side temperature sensors and collected a few days of readings at the new positions. The Bedroom sensor sat on the stone panel under the window, directly above the radiator. The owner suspects heat from the radiator masked the incoming cold air. Mount the sensors next to their windows at handle height, in the path of incoming air from a small opening. Record the move time for each sensor so the replay can distinguish the old and new placements.

Use the Boolean contact history to label openings and closures. Compare the window-side temperature with room temperature, balcony temperature as a candidate outdoor reference, and heating demand. Check small openings, longer openings, and closed-window periods while the radiator is heating. Compare response times and temperature drops across different indoor–outdoor temperature differences. Verify the balcony sensor's exposure and freshness before using it as an outdoor reference. Use those observations to choose a drop and time window for a warning-only trial. Verify command acknowledgement and persistence across closure, restart and user override before enabling emergency heat writes.
