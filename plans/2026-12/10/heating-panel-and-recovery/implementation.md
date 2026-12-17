Status: Closed

Closed 2026-12-17: humidity, compact cards, valve recovery, force close and Restore Auto are deployed. Tablet and next-incident checks are verification only. Window setback continues in window-heating-protection and guided device recovery in home-device-health.

# Heating panel implementation

The Home Automation and Home Console source changes are in their owning checkouts. The backend adds `humidityPct` to the room snapshot and existing snapshot stream. It validates the range and records humidity from the configured ambient topic. Android has an optional decoder so it can still display rooms served by the older API.

The Android cards reuse the Lights room icons at 22 dp. The collapsed grid keeps its existing columns and spacing, shows three readings, and offers expansion as the room action. The existing comparison scale has a center tick for the target. Humidity bands use the displayed whole percentage, with 30–60% as the middle band. The status shows Fresh through 29 seconds, then <1m, then a short age. Relabeling is driven by actual status changes so the shared clock does not refresh the label each second.

The API unit suite passed 23 tests, including wrong-topic rejection, independent observation timestamps, retained state, restart recovery, and the Bathroom mapping. Android passed six JVM tests and built a debug APK. An Android API 37 emulator displayed the fixture's low, medium, high, aged, and missing humidity at both phone and wide widths. A tap on the collapsed humidity readout opened details without an API write. The expanded +1 control sent exactly one mock request and changed only the Living room target from 21 to 22 °C. Both SVGs were rendered in Chrome and visually inspected. The changes still need commissioning against Silent and on the physical phone and tablet.

## Silent and S24+ commissioning

On 2026-12-10, the humidity-only API change was deployed to Silent after checking the existing runtime source against the Home Automation checkout. The deployment retained the existing runtime configuration and command gates. It verified the state response and event stream after reconnecting to Mosquitto. The prior runtime file is at `.local/share/home-automation-api/before-humidity.ruoxfq1k/state.py` on Silent.

The trusted HTTPS API supplied bedroom and kitchen humidity readings. The S24+ debug app was updated in place with a build scoped to Silent's CA and displayed **Silent online**, Bedroom **58%** and Kitchen **53%**. Living room, Office and Bathroom had no humidity reading in this check. They will display a percentage when their configured ambient sensor supplies a usable observation. The Android package remains version 0.7.0. The installed APK's SHA-256 was `ad7acaf4574cd530a97f7bc7aafaa31883722b01440fed8ca6e163b53920071d`. Physical tablet commissioning remains open.

## Valve recovery groundwork

Home Automation now has a read-only `zigbee2mqtt/valve_reports.py` collector. The existing `eurotronic_reconfigure.py` helper waits for its MQTT subscription to be acknowledged and matches each reply to its own unique transaction. Retained replies and unrelated results are excluded. Four tests passed for report classification, correlation, retained messages, and timeout versus a bridge error.

The collector identified 18 unsolicited thermostat attribute reports for `living heat` from 18:44:29 to 19:09:22 CET on December 9. The longest gap between captured reports was 566 seconds. The capture stopped at 19:15:50 across devices, so it cannot establish today's reachability or a normal reporting cadence. [Guided recovery design](guided-recovery.md)

The Home Automation checkout also contains `zigbee2mqtt/living_valve_telemetry.js` and its passing Node test. After explicit approval, Zigbee2MQTT's extension manager hot-loaded it on Silent on 2026-12-10 and saved the verified source at `/opt/zigbee2mqtt/data/extension/living_valve_telemetry.js`, where Zigbee2MQTT loads it on startup. The deployment verified a live observer heartbeat on MQTT. The observer publishes a heartbeat, a received frame timestamp, and a separate timestamp and count for unsolicited thermostat reports, all under `lzig/valve-diagnostics/livingroom/`. The collector and reconfigure CLI remain separate tools. No valve reconfiguration, setpoint change, gateway restart, or pairing action took place.
## Recovery rollout to all rooms

On December 10, Silent’s Zigbee2MQTT inventory identified the Living room, Bedroom, Kitchen, Bathroom and Office valves as Eurotronic SPZB0001. The Home Automation observer now publishes recovery evidence for each valve. Dedicated recovery heartbeat, frame and report topics preserve the existing Living room cadence observer and the per-attribute temperature and demand topics. The API refresh applies the five-room mapping to existing installs and keeps the existing write settings.

The two extension tests and all 30 Home API tests passed. Silent hot-loaded the extension and refreshed the API. All five recovery endpoints reported an enabled observer, a healthy bridge and an available connection check. Reconfigure reporting stayed conditional on recent contact and missing or overdue valve demand. No valve commands were sent during deployment verification. Home Console uses these capabilities in its existing Diagnostics popup.

The previous extension is in `~/.local/share/home-automation-api/valve-recovery-all-w0scmq5g/previous/` on Silent. The API refresh backed up the prior runtime and config in `~/.local/share/home-automation-api/before-lighting.M2kuWTrX/`.

## Audit of target sources

The December 10 audit found one shared Android heating card and one setpoint control path in the Home API. The server config migrates rooms individually. Office and Bedroom explicitly use `current_heating_setpoint` and consume the observer's per-attribute reports. Living room, Kitchen and Bathroom still inherit `occupied_heating_setpoint` from the primary heating configuration and consume the merged Zigbee2MQTT state.

A read-only connection check returned a Living room display target of 22 °C while the app held a stale occupied target of 19 °C. Kitchen and Bathroom did not respond to their directed reads. Their cached occupied targets were 21 °C and 14 °C respectively, so their actual display targets remain unverified. Office still showed its last verified display target of 22 °C and did not answer this check. Bedroom's 18 °C target had been confirmed in the preceding check. The follow-up is to make the current setpoint the common configuration for the five installed Eurotronic valves and verify setpoint confirmation and window overrides. The audit did not change the live configuration or any valve setpoint.

## Shared Eurotronic target rollout

Silent now sets one `eurotronic_display` policy for all five rooms. Every target card, control and confirmation uses the valve's independently timestamped `current_heating_setpoint`. A missing display target stays missing even when an older occupied target is in the state database. The refresh script removes the superseded per-room overrides. Window automation still owns mode, and both API command paths block target writes while the valve reports Off.

All 31 API tests and the isolated MQTT and two-client streaming smoke test passed. Silent's HTTPS snapshot and event stream showed Living room 22 °C, Bedroom 18 °C and Office 22 °C. A read-only check confirmed Living room at 22 °C after deployment. Kitchen and Bathroom did not answer, and both targets stayed missing. All five recovery endpoints remained enabled. Setpoint writes were exercised against a simulated valve. No live setpoint, mode or reporting configuration was changed. The previous API files and configuration are in `~/.local/share/home-automation-api/before-lighting.J6EgR9bq/` on Silent.

## Unexpected radiator heat and manual close

On December 16, Silent's user-level Home API gained a passive detector for Living, Bedroom and Office, which have independent radiator probes. The five registered Spirit valves have a manual close action. The service records the result locally and associates fresh mode and requested-position readbacks with the affected heater. An announce or later conflicting readback marks the override unverified or lost. The warning and thermal follow-up publish no heating commands.

The six radiator tests used a simulated valve and covered successful and partial readbacks, wrong-device replies, an in-progress action, an announce and stale detection evidence. The five reporting recovery tests, twelve Device Health tests and Android unit tests passed. Actual implementation replay of the archived Living trace raised warnings at 10:50, 13:40 and 17:20 CET, marked the intervening reporting gap stale, and raised no warning on the brief 16:14 rejoin spike. The detector starts collecting fresh samples when the API starts. The 45-minute window and temperature thresholds remain provisional.

Home Console 0.8.17 (30) was installed and version-verified on the Galaxy S24+. The running API returned all five heater rows and reported the Office close action available. The live Office Info dialog showed the enabled button, and its room-specific confirmation was opened and cancelled. Deployment and UI verification made no heating writes. Silent has previous runtime and config copies at `~/.cache/radiator-health-20261216/backup.ogOfNk/`.

### Supervised Office test

1. Record the existing Office target. Keep the valve in Auto, with the window closed, and wait for the radiator to warm normally. A temporary higher thermostat target is sufficient if it is cold. Wait for a fresh increase on the metal sensor and note the temperature before closing.
2. Expand Office in Heating, open its Info dialog and confirm **Force valve closed**. Expect **Close command verified** only after readback shows direct mode and a requested position of zero. Observe the radiator temperature separately. The sensor can keep rising briefly as heat reaches it, and infrequent sensor reports can delay visible cooling.
3. Before leaving, restore the original target in Zigbee2MQTT and set **TRV mode** to **2** (Auto). Verify fresh mode and target readback. If Auto is rejected, the operator at the valve can power-cycle it and verify again. The Office trial on December 16 accepted the remote Auto write.

