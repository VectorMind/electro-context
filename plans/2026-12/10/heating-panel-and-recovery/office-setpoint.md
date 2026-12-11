# Office valve and app show different targets

The Office valve display showed 22 °C while Home Console showed a target of 16 °C with a recent age. On 2026-12-10, Silent returned target 16 °C, thermostat temperature 21.75 °C, and mode Auto, all with the same 12:39:59 CET device timestamp. The target field comes from `occupied_heating_setpoint`. The current timestamp comes from the merged MQTT message's `last_seen`, so it cannot tell which field advanced. This confirms the provenance issue. It does not identify which value the valve last reported.

The Eurotronic Spirit distinguishes the setpoint used for its display and control, `current_heating_setpoint` (0x4003), from occupied and unoccupied setpoints. Its manual says the +/- buttons change the local target in thermostat mode. Silent's installed converter supports explicit reads of the two setpoints. [Eurotronic Spirit manual, sections 5.1 and 6.5](https://eurotronic.org/wp-content/uploads/2024/06/bedienungsanleitung-spirit-zigbee-en.pdf) · [SPZB0001 properties](https://www.zigbee2mqtt.io/devices/SPZB0001.html)

In the December 9 raw archive, Office reported Current 20 °C at 19:11:19 CET and Occupied 20 °C a second later in a separate frame. That confirms the two attributes can have independent receive times. It does not establish today's setpoints.

## Office diagnostic

The Home Automation repository's `zigbee2mqtt/office_valve_attributes.js` publishes separate evidence for current, occupied and unoccupied setpoints and the thermostat's measured temperature. Each record comes from a field explicitly present in an incoming Zigbee frame. A read response records the observed value and leaves the separate unsolicited report timestamp intact. The pilot uses `lzig/valve-diagnostics/office/` and keeps the normal Zigbee2MQTT state topic and control path in place. The timestamp regression test passed.

1. Load and verify the Office observer, then perform one read of the current and occupied setpoints. Capture both actual responses, their timestamps, and a photo or description of the valve display at about the same time. Keep the valve in its existing mode. A remote read should be sufficient when the valve is reachable.
2. If the read confirms Current 22 °C and Occupied 16 °C, show the effective current setpoint as **Target** and label the occupied setting separately in details. Keep command confirmation tied to independent feedback for the attribute actually written. If the read returns Occupied 22 °C and the API remains at 16 °C, trace the broker-to-API path before changing the display field.
3. If the two fields do not explain the display and the valve is reachable, do a coordinated keypad check. With the observer running, record the starting display and mode, tap **+** once, wait around ten seconds for the local setting to apply, then record the display and newly reported attributes. Tap **−** once to restore the prior target and wait again. Use this test only in normal thermostat mode.
4. If directed reads time out or no frames arrive during the local check, follow the reachability branch in the [guided recovery design](guided-recovery.md). Use a separate reporting recovery test only after establishing what the valve currently reports.

## Commissioning result

The user observed 22 °C on the valve display with Boost off. After installing the Office observer through the reusable `deploy_z2m_extension.py` workflow, one directed read returned 22 °C for Current and 16 °C for Occupied in separately timestamped replies. This resolved the display mismatch without a setpoint write. The documented workflow is in the Home Automation Zigbee2MQTT README.

The Office Home API room now uses exact incoming observations for the two targets and the valve's thermometer. Its snapshot and event stream exposed the effective target at 22 °C, the occupied target at 16 °C and the thermostat temperature at 21.75 °C. These observations initially arrived 212 ms and 181 ms apart. Writes still use the occupied attribute, and the mock command tests verify that effective setpoint feedback cannot confirm an occupied write. The prior API runtime file and config are saved under `.local/share/home-automation-api/before-office-target.dewnuwcd` on Silent.

Home Console uses the effective target in the collapsed Office card and temperature comparison. Expanded controls explicitly edit the occupied target and show its reported value. Twenty-four backend unit tests and six Android unit tests passed. The debug update installed on the S24+. Its screen was locked at verification time. The passive diagnostics and display change apply to Office.

## Single target follow-up

The user confirmed that room presets are independent of any valve occupancy logic and requested a single target throughout the interface. Home Console's follow-up removes the occupied row and label from expanded details. Normal Auto is hidden. Reported Off and Heat display as Heating paused and Boost. The Eurotronic maps Off to its window override, and Silent's `heat_cut.service` uses that mode when an Office contact opens. Closing both contacts requests Auto. The app does not infer a physical window position from the mode alone.

The Office Home API follow-up reads, edits and confirms the effective `current_heating_setpoint` on the per-attribute feed. Occupied fields remain in the low-level Zigbee diagnostics. Reported Off prevents the direct setpoint write. Other rooms keep their existing command mappings. The physical check is a brief reversible target change in Auto, followed by opening and closing one Office window while observing the override and restored target.

The direct-write check confirmed Auto and a 22 °C starting target, wrote 21.5 °C, and restored 22 °C. Both changes were confirmed by unsolicited Office target reports. The right window contact's retained reading was from July 4, so use the left contact for the physical interlock test.

The left-window test on December 10 confirmed Off on the physical valve, followed by 22 °C after closing. Silent observed the same left contact events, the valve's Off mode with a 5 °C frost-protection value, and Auto with the restored 22 °C target. The updated Office API snapshot and event stream use the same reported target for reading and editing. The prior runtime and config are saved on Silent under `.local/share/home-automation-api/before-single-target.jz4c920j`.

The S24+ verification showed 22 °C in the Office card and the expanded **Set target** control. Its expanded view omitted the occupied value and normal Auto state. The API's 24 tests and Android's six tests passed.
