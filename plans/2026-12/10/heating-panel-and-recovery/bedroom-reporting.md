# Bedroom valve reporting

On December 10, Silent and the Zigbee coordinator were healthy. The Bedroom ambient sensor had fresh temperature and humidity. The thermostat's retained state was last heard at 14:46:50 CET, held a 25% battery reading and had no independently captured valve-demand report.

A directed read at 17:36 CET received a Bedroom reply. It showed 18 °C as the current setpoint and 21 °C as the occupied setpoint. The user confirmed 18 °C on the valve display. The displayed value changed after a local plus press and returned to 18 °C after minus. The active bedroom observer saw no spontaneous frame during that keypad check. A later directed read at 17:43 produced a captured `readResponse` for current target 18 °C. Reachability is established when the valve replies. A reporting configuration issue is plausible, with this capture insufficient to prove that reporting bindings are missing.

The diagnostics popup separates a read-only **Check connection** from the user-triggered **Reconfigure reporting**. The second action appears for the Bedroom pilot and enables only with a healthy coordinator, active observer, recent real frame, and missing or overdue demand. It waits for the correlated Zigbee2MQTT configure acknowledgement, then waits for a new unsolicited demand report to demonstrate recovery. The keypad test left the user's setpoint at 18 °C. Bedroom's normal command routing is a separate commissioning task from reporting recovery, and room temperature remains sourced from the ambient sensor.

Home Automation owns the extension and the recovery API. The extension records raw Bedroom frames and report timestamps. The API backup is at `.local/share/home-automation-api/before-bedroom-recovery.cnq0x1du` on Silent. The API's 29 tests and the Android test/build passed. [Recovery design](guided-recovery.md)

The new HTTPS **Check connection** action reached the valve and read its 18 °C target. With no spontaneous demand report and a recent read response, the API offered **Reconfigure reporting**. Commissioning stopped short of invoking that action on the physical valve.

The S24+ rendered the Bedroom popup with both actions, the 18 °C valve display target, and **No report yet** for valve demand. Reconfigure was enabled during the recent-contact window.

The recovery section now opens at the top of the popup, with **Check connection** and **Reconfigure reporting** above the status text and diagnostic readings.

After the user tried both actions, the Home API showed a configure timeout and a spontaneous Bedroom valve-demand report timestamped 18:02:57 CET. The report confirms that demand was received. The configure acknowledgement was unconfirmed, so the report alone cannot establish that the reconfiguration succeeded. With demand now fresh, the API disabled **Reconfigure reporting**.

## Display target correction

The user saw 18 °C on the valve and 21 °C in Home Console. The Home API still used Bedroom's occupied setpoint. An on-demand read confirmed the valve's independently observed current setpoint at 18 °C. Bedroom now uses the same per-attribute display target for its card, control and write confirmation as Office. Bedroom presets remain Day at 18 °C and Night at 21 °C.

All 30 API unit tests and the isolated MQTT and two-client event-stream smoke test passed. After deploying on Silent, a read confirmed a fresh 18 °C on both the live HTTPS snapshot and event stream. No live setpoint was written. Rollback files are under `~/.local/share/home-automation-api/before-lighting.dE2xx3C2/` on Silent.
