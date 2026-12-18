Status: Closed

The existing heat-cut journal and the live MQTT test establish the December 12 Bedroom incident timeline. The test at 16:12 verified an Open, Off, 0% demand, Closed and restoration to 22 °C. The `mqtt` bucket returned no contact records over the preceding year. The collector field allowlist explains the gap.

Updated the owning Home Automation checkout's `devices.yaml` and `py/influx/influx_client.py`. On December 12, staged and activated `~/.local/share/influx-mqtt/releases/contact.sKFRMeQw` with the prior release at `~/.local/share/influx-mqtt/releases/battery.WP9msrs0`. The collector restarted and was active. Executed both native Boolean states for all eight configured contacts, including contact-only reports. Verified malformed, retained and stale contact values are excluded while the accompanying link quality remains eligible. No historical states were inferred or backfilled.

Verified the physical Bedroom test end to end on Silent. The `mqtt` bucket reported `_value` as native `boolean` and returned `false` at 16:26:30 and `true` at 16:26:51 CET. The heat-cut service logged the corresponding Open and Closed transitions. Physical end-to-end testing covered Bedroom. The other seven devices were covered by the collector checks.

Closed the missed-opening investigation on December 12. The service recorded no Bedroom Open transition around 16:00, and the original contact state cannot be reconstructed from InfluxDB because the field was excluded at the time. The available evidence leaves the cause unresolved between a missed sensor transition and a report that failed to reach the service. The live tests verified the current contact-to-valve path. The reported sensor placement explains a possible limitation of temperature-based detection and provides no additional evidence about the Zigbee contact event.

The Bedroom window-side TS0201 reported 18.17 °C at 16:00:52 on December 12, matching its prior reading. Its following reports rose (18.24 °C at 16:04:11 and 18.48 °C at 16:06:52). The 12-second opening at 16:12 also produced no cooling signal. Two longer logged openings did show cooling. On December 10, the reading dropped from about 17.5 °C to 15.95 °C during a 28-minute opening. On December 11, it dropped from 20.35 °C before opening to 19.73 °C near the end of a nine-minute opening.

Replaying the preceding seven days with a 0.6 °C drop over ten minutes and at least two earlier changed samples detected the longer openings after roughly seven and nine minutes. It also flagged five episodes outside recorded open intervals. The journal cannot establish whether those five episodes were genuine openings. Bedroom is a candidate for shadow monitoring. The result does not qualify the current placement and rule for automatic setbacks. The outdoor Rooms location setting was absent from Silent's active Home API environment. The Balcony ambient sensor reported 5.3 °C during the incident and needs placement and exposure verification before use as an outdoor reference.

The owner reported that the Bedroom temperature sensor sat on the stone panel directly above the radiator and will move the window-side temperature sensors next to the windows at handle height. Calibration is parked until a few days of history are available from the new positions. Emergency actuation and the Monitoring list remain open in the handoff.

## 2026-12-18 – Calibration and warning-only detector

The owner confirmed that the window-side sensors have been at handle height for days. The exact move times were not recorded.

Replayed the stored readings from December 13 to 18 against the contact history, with drops of 0.6 to 2.0 °C over 5, 10 and 15 minutes.

| Room | 1.0 °C in 10 minutes | Outside recorded openings |
| --- | --- | --- |
| Bedroom | All 4 openings of at least 4 minutes, after 95 to 333 s | 0 |
| Office | 2 of 4, after 70 and 119 s. The other two did not cool the sensor quickly: one was already open at the start of the period, and one had 10.4 °C outside. | 0 |
| Living Room | 1 of 9, after 319 s | 13 |

Living Room is excluded. Its sensor reports in 1 °C steps, and the openings there were at the balcony door. The sample is small, and Office in particular needs more openings.

`home-api/window_drops.py` applies this rule to Bedroom and Office and serves `GET /api/home/v1/warnings`. It recomputes the list from InfluxDB on each request, with a 60 s cache, and saves nothing. Drops that overlap a reported opening are left out. Home App 0.11.0 shows the list under **Health → Warnings**.

Run read-only against Silent's InfluxDB, it took 0.3 s and returned four warnings, all from December 12. Three predate contact recording. The fourth, Bedroom at 16:38, had a closed contact and may come from the earlier sensor position. With every contact treated as closed, the replay found six openings since December 13.

Deployed to Silent on 2026-12-18 at 13:49 from home-automation `0378d28`. The live API returned both sensors fresh and the same four warnings. No valve command exists in this code.

## Closed 2026-12-18

The owner closed the plan. Contact history is live. Changes to sensor placement or hardware, including a finer Living Room sensor, are out of scope. The automatic heating setback was not built. Later the same day, the owner parked temperature-based detection as not reliable enough. The configured rooms were removed, so nothing is watched, and Home App 0.11.1 hides the Warnings tab. The rule and its tests stay in the code. The [spec](../../../../projects/home-automation/spec.md#window-contacts-and-emergency-setback) holds the notes for a better temperature drop model.
