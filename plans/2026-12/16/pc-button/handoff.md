# Home Automation handoff

In the Home Automation checkout, read its agent instructions and start with `js/pc_control/specification.md` and `js/pc_control/pc.js`. Update the manual-control contract to match the [integration spec](../../../../projects/home-automation/spec.md#office-pc-button), then remove the OFF path from the physical button handler. Accept `action: single` and the existing legacy `click: single` fallback. Use only a literal ON command for a single press that needs to energize the socket. An unknown state can only result in ON or no command. Record the selected behavior and test it.

Replay actual and legacy payloads with the MQTT publish function stubbed, plus both fields together, non-single gestures, telemetry-only messages and repeated presses. Cover OFF, ON and unknown socket state. Confirm the button cannot emit OFF and verify the Sonos route separately. Log each recognized PC button gesture and the resulting decision at info level. Use the independent socket report to verify relay execution.

The current unit is system-managed. Before any privileged restart on Silent, follow the repository's consent procedure. Return the replay results, deployed checksum and timed physical verification.

## Automatic cutoff

Use the [automatic cutoff review](implementation.md#automatic-cutoff-review) as replay input. Implement the existing seven-minute elapsed idle requirement and 120-second startup grace from `js/pc_control/specification.md`. Reset the session on a confirmed OFF or new ON and keep low samples from while the relay is OFF out of the idle decision. Require fresh, valid numeric power observations with known relay state to establish and confirm idle. Handle retained state, echoed power, missing or null values and telemetry gaps conservatively. Log the relay state, last fresh watts and age, and elapsed idle time at the cutoff decision.

Replay the morning ON/automatic OFF sequence, a startup with repeated cached zero values, null power, reconnect with retained state, a high-power sample that clears idle, a gap in power data, and a full idle period with fresh reports. The sleep policy is still open. Power readings alone cannot establish whether the PC shut down or is asleep.
