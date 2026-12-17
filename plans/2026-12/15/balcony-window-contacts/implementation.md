Status: Closed

Closed 2026-12-17: Balcony left reported a real contact change on 2026-12-17 16:27. Remaining spare and follow-up tests are physical checks with no code change.

# Balcony window contact investigation record

## 2026-12-15 · Planning

Identified both expected IEEE addresses from the Home Automation device map. The December 13 reporting inventory records inactivity for right and has no endpoint entry for left. Live registry status, host reachability, channel and physical test results are pending.

## 2026-12-15 · Passive baseline

SSH worked on Silent and the Sniffer Pi. Silent's system `zigbee2mqtt.service` was active on Zigbee2MQTT 2.14.4, channel 11. Permit join was closed at both checks. No join or sensor action was requested during the baseline. The Pi's exact placement relative to the windows was unverified.

Right (`0x00158d0002760208`) was still registered at `0xcad0`, with database last contact 2025-11-30 14:37:25 CET. Left (`0x00158d000272623b`) was absent from both the live registry and the database, so its current short address is unknown. The balcony door (`0x00158d0002518c83`, `0x231c`) had a confirmed Basic cluster attribute report at 10:39:39 CET, before the baseline, and can serve as the same-model control.

The full repeat ran from 10:08:51.830 to 10:13:52.647 UTC by the Pi clock. It captured 1,798 frames, including 422 with decoded APS clusters. No decoded address matched either window sensor or the balcony door. Silent logged 146 inbound Zigbee events in the same interval, with no device-specific event or fresh MQTT publication for either window or the door. This sample establishes that both receivers saw network traffic and that neither window was observed. It leaves device power, reachability and join behavior open.

The first attempt spent part of its timeout starting TShark and its packet timestamps ran ahead of the Pi clock near the end. It captured 1,912 frames with no matching window address. The repeat used direct Nordic extcap output and timed five minutes from the first observed traffic. Its packet timestamps agreed with the Pi during the run, with first and last packets at 10:08:51.767 and 10:13:47.372 UTC.

Both originals were copied to the private device Drive home under `zigbee/2026-12-15-balcony-window-contacts/` and verified against the Pi SHA-256 values.

| Trace | Original Pi path | SHA-256 |
| --- | --- | --- |
| Full baseline | `sniffer:/home/wass/capture/20261215T100851Z-balcony-window-passive-full-ch11.pcap` | `9021542128336feda9262864d63c5c63ad097c77cdaddee93d2df9405d6299af` |
| Shorter first attempt | `sniffer:/home/wass/capture/20261215T100332Z-balcony-window-passive-ch11.pcapng` | `d488b08c51243c538bf6c0269646c7e48306469da703cfba06fc10699a6f22eb` |

## 2026-12-15 · Short presses and physical contact transitions

The channel 11 capture ran from 10:22:24 to 10:25:14 UTC, with joining closed. The operator confirmed completion of the planned left, right and door short presses and openings. They reported the same LED response on all three during roughly one-second presses. Individual operator timestamps were unavailable.

The trace contains 1,185 frames, including 247 with decoded APS clusters. Silent logged 91 inbound Zigbee events during the window. Neither the left IEEE nor the right IEEE or short address matched a decoded frame. Silent logged no window event or new window contact publication. Left has no known current short address, which limits attribution.

The same-model balcony door sent two direct frames from `0x231c` to the coordinator `0x0000`. Both were ZCL attribute reports on cluster `0x0006` and matched Silent's journal and MQTT. Frame 749 at 10:24:18.552 UTC matched `onOff=1` and `contact=false`. Frame 838 at 10:24:25.215 UTC matched `onOff=0` and `contact=true`. No separate frame was attributable to its short press. The door control verified the physical opening and closing path for a working sensor. The Living room aperture display was not checked during this trial.

The original is `sniffer:/home/wass/capture/20261215T102223Z-balcony-contact-press-open-ch11.pcap`, SHA-256 `0eb75f6ae4094262645f130656c53d6a9e2756b285e90cec5ac1ade225e9d5a1`. The copy in the same private device Drive folder was verified against that hash.

## 2026-12-15 · Parent evidence before left join

The 11:27 CET coordinator backup lists the balcony door as a direct coordinator child (`is_child: true`). The direct MAC hop to `0x0000` in frames 749 and 838 agrees. Neither balcony window appears in the backup. Right is still in the live Zigbee2MQTT registry at `0xcad0`, and left is absent. The available evidence establishes no current parent for either window. There was no retained network map response.

Sonos Front Socket is currently a router at `0x602c`. Yesterday's capture showed it accepting the nearby Balcony weather sensor's association. It is a candidate for a targeted first join trial at the left window's installed position. Verify the actual responder and association status in the capture. A separate coordinator-only attempt near the coordinator can test the direct path if the first trial is inconclusive. [Balcony weather join record](../../13/zigbee-reporting/implementation.md#balcony-weather-2026-12-14) · [Zigbee2MQTT targeted pairing](https://www.zigbee2mqtt.io/guide/usage/pairing_devices.html#pairing-via-a-specific-device)

## 2026-12-15 · Join policy check

The running 2.14.4 bridge reported two blocklist entries and an empty passlist. Neither window IEEE address matched the live blocklist or the matching list in the saved `configuration.yaml`. The saved passlist is unspecified and the runtime uses the empty default. The live `database.db` has the stale right record and no left record. The coordinator backup has neither entry, so it provides no rejection reason for either sensor.

The retained Zigbee2MQTT journal from December 13 at 11:26 CET through December 15 at 11:32 CET and the two saved service logs contained no confirmed rejection tied to either IEEE address. The right sensor appeared in the December 14 19:17 CET raw network map as a registry node without a neighbor link. Left was absent. The same map listed the door as a child of the coordinator and Balcony weather as a child of Sonos Front.

The installed Zigbee2MQTT join handler logs its blocklist or passlist decision by IEEE address if it receives the join event. In the next trial, match that log to the association or rejoin request, responder and status in the trace. If the request gets no response or never reaches the handler, record that stage without inferring a blocklist rejection. [Zigbee2MQTT blocklist and passlist](https://www.zigbee2mqtt.io/guide/configuration/block-pass-list.html)

Silent reported coordinator type `ZStack3x0` and firmware revision `20210708` before the join trial. A stuck adapter is a hypothesis if permit-join commands time out, or if repeatable coordinator-only joins with a known-good spare also fail. Capture the Sonos Front trial first. If a later power cycle is warranted, compare the same join conditions before and after it and record any service interruption. Recovery after a power cycle would support a transient state problem. [Zigbee2MQTT adapter timeout troubleshooting](https://www.zigbee2mqtt.io/guide/faq/#zigbee2mqtt-crashes-after-some-time)

## 2026-12-15 · Coordinator load before left join

The registry had 34 end devices and 10 routers, excluding the coordinator. The 11:27 CET coordinator backup marked nine entries as direct children. The 11:37 CET Zigbee2MQTT health sample showed 216 MB process memory, an empty MQTT queue and 0.438 messages/s summed from the device counters. Those metrics describe the host process and traffic delivered to it. The dongle's free heap, routing-table occupancy and RF airtime were unmeasured.

The last 24 hours of Silent's service journal had 243 log lines matching request or transaction timeout terms, including any repeated attempts. It had zero matches for the tested adapter resource errors (`MEM_ERROR`, `BUFFER_FULL`, `NWK_TABLE_FULL`, `NO_RESOURCES` and `MAC_TRANSACTION_OVERFLOW`), serial timeouts for permit join, data request or ping, or adapter disconnects. These observations give no direct evidence of exhausted coordinator resources at the time of the check. Compare serial responses and radio traffic during the join trial if symptoms recur. [Zigbee2MQTT health metrics](https://www.zigbee2mqtt.io/guide/usage/health.html) · [TI ZNP interface](https://dev.ti.com/tirex/explore/content/simplelink_cc13xx_cc26xx_sdk_5_40_00_40/docs/zigbee/html/zigbee/znp_interface.html)

## 2026-12-15 · Left-window join trial through Sonos Front

The channel 11 capture ran from 10:41:45 to 10:43:55 UTC and contains 811 frames. At 10:42:01 UTC Silent received the targeted 254-second permit request for Sonos Front, recorded the Z-Stack serial response and ZDO success in the same second, and published `status: ok`. The operator used only the physical balcony-left sensor. Its LED began blinking after a roughly five-second hold. The operator then pressed about once per second to keep it awake and saw a blink about every third press. After the capture, the operator closed Sonos Front permit join. Silent confirmed the close at 10:44:16 UTC and the live bridge subsequently reported joining closed.

The device on the air was `0x00158d0004240973`, currently named `office window right`. Frame 193 at 10:42:24.456 UTC shows it sending a leave from `0x7130` to the coordinator. Sonos Front advertised permit join in frame 232. The device requested association with Sonos Front `0x602c` in frame 236 at 10:42:30.712 UTC. In frame 244, Sonos Front returned success (`0x00`) and assigned `0x68c3`. Device announce and Basic reports followed in frames 259 and 263, with frame 265 showing the report forwarded to the coordinator. Silent accepted this IEEE under its join policy. Both active endpoint requests timed out. Zigbee2MQTT used its LUMI interview fallback and marked the interview successful. The expected balcony-left IEEE `0x00158d000272623b` had no attributable frame and remained absent from the registry.

Re-examining the earlier opening trial with this IEEE identified a Basic report in frame 170 at 10:22:54.580 UTC and an On/Off attribute report in frame 414 at 10:23:41.207 UTC. Both matched Silent's `office window right` events, and the latter published `contact=false` before the balcony door opened. Together with the leave and association during the physical left-window button sequence, this points to a location-to-name mismatch. Verify it by repeating only the physical balcony-left open and close transitions with joining closed, tracking `0x00158d0004240973`. Confirm the physical office-right sensor separately before changing any mapping.

The original is `sniffer:/home/wass/capture/20261215T104145Z-balcony-left-join-sonos-front-ch11.pcap`, SHA-256 `1bf0d72aec70a2fcec59a2e2636bb4f90eb7ed1bd3a5416b249de1e80e08f1a3`. The private device Drive copy was verified against that hash.

## 2026-12-15 · Clean re-pair preparation

| Configured location | IEEE | Home Automation checkout name | Silent saved name and live registry |
| --- | --- | --- | --- |
| Balcony window left | `0x00158d000272623b` | `balcony window left` | Absent from both, also absent from the live state cache |
| Balcony window right | `0x00158d0002760208` | `balcony window right` | `balcony window right`, registered at `0xcad0` with cached state |
| Balcony door | `0x00158d0002518c83` | `balcony door` | `balcony door`, registered at `0x231c` with cached state |
| Office window right | `0x00158d0004240973` | `office window right` | `office window right`, registered at `0x68c3` with retained publishing enabled and cached state |

The operator prefers a clean re-pair over carrying the existing names forward. Before removal, confirm the exact IEEE list and save a private Zigbee2MQTT backup. For profiles included in the clean re-pair, clear the device cache and discard the old per-device config while leaving blocking disabled. The legacy left IEEE already has no corresponding live device or config to remove. Pair one physical position at a time, record the joining IEEE before assigning the final name, and verify one open and close cycle. Update the Z2M device mappings, backend `devices.yaml` and battery inventory after identifying the hardware. The existing heating and aperture consumers use the final MQTT names. No records were removed during preparation. [Zigbee2MQTT device removal](https://www.zigbee2mqtt.io/guide/usage/mqtt_topics_and_messages.html#zigbee2mqtt-bridge-request-device-remove)

## 2026-12-15 · Physical swap identified

The operator confirmed the Office right and Balcony left devices were physically swapped. This explains why the prior test from the balcony produced the Office right IEEE `0x00158d0004240973`. Return both sensors to their intended positions. Run the balcony test first, with Sonos Front permit join and a single long press on the original Balcony left device. The expected IEEE is `0x00158d000272623b`. This IEEE was already absent from the live registry and config, so there is no corresponding record to remove before this trial. Compare a fresh open and close with the trace if it joins. Check Office right's link or target a suitable parent in a separate trial after the balcony test.

## 2026-12-15 · Corrected Balcony left join trial

The operator put both swapped devices back and attempted to pair the physical Balcony left sensor. The channel 11 capture ran from 10:55:04 to 10:57:22 UTC. Silent received a targeted Sonos Front permit request at 10:55:12 UTC and logged ZDO success and `status: ok` at 10:55:13 UTC. The bounded permit window expired and the bridge reported joining closed at 10:59:37 UTC.

The trace has 738 frames, including 156 decoded APS clusters, 18 frames with Sonos Front as MAC source and 75 with the coordinator as MAC source. No frame matched expected IEEE `0x00158d000272623b`. The trace contained no beacon request, MAC association request or response, or Zigbee rejoin request or response. Silent logged no device join or interview and the IEEE remained absent. The operator confirmed this was a pairing attempt and that the IEEE never appeared in the dashboard. No LED pattern was recorded. These observations locate the gap before any visible association. They leave battery condition and radio reachability open.

The original is `sniffer:/home/wass/capture/20261215T105503Z-balcony-left-corrected-join-sonos-front-ch11.pcap`, SHA-256 `329236fea551157e906bf95c220639cb88af162a539d71d983630bf8186dbfba`. The private device Drive copy was verified against that hash.

## 2026-12-15 · Balcony left with fresh CR1632

The operator fitted a fresh CR1632 and repeated the trial in the original balcony-left position. Silent confirmed a targeted Sonos Front permit window at 11:05:18 UTC. The channel 11 trace contains 1,195 frames. In frame 224 the expected IEEE `0x00158d000272623b` requested association with Sonos Front `0x602c`. Frame 234 returned status `0x00` and assigned `0x40c6`. The device announced itself in frame 249 and sent a Basic report in frame 254, which Sonos Front forwarded in frame 256. Silent logged the join at 11:05:49 UTC and marked the interview successful at 11:05:59 UTC using the LUMI fallback after the node descriptor timed out. The first telemetry reported 3,005 mV. Permit join closed at 11:06:35 UTC.

The operator completed a physical open and close while capture was running. No On/Off contact report from the sensor appeared in the trace or the journal for those actions. Two early MQTT publications contained `contact=false` following Basic telemetry. No fresh `contact=true` or event pair verified the physical transitions. The last attributable radio frame was a MAC data poll to Sonos Front (frame 888 at 11:07:04.255 UTC by capture timestamp). The capture timestamps for the join run about two to three seconds ahead of the corresponding Silent logs.

The operator renamed the device to `balcony window left` at 11:08:04 UTC. Silent confirmed the live mapping for `0x00158d000272623b` and republished `contact=false` on `lzig/balcony window left` with the old 11:06:04 UTC observation time. The next test is to hold the original magnet next to the sensor and move it away with permit join closed, then look for fresh events on the restored topic.

The original is `sniffer:/home/wass/capture/20261215T110506Z-balcony-left-fresh-cell-join-sonos-front-ch11.pcap`, SHA-256 `aac7a9ff05db35e22eb5d20ea3441e3125d3be96b5b64bbbd565068c8e83755f`. The private device Drive copy was verified against that hash.

## 2026-12-15 · Battery observations and reporting comparison

The operator saw a dimmer LED with the original cell and a replacement from stored stock. In both cases pairing flashes stopped on button release. The known-good CR1632 made the LED brighter, continued blinking after release, and gave a clearer flash on short wake presses. The successful association followed the known-good cell swap with the same window and target router. LED behavior is a diagnostic cue from this trial. The unsuccessful cells' voltage under load and the cause of their condition were unmeasured.

All four devices are recognized as Aqara MCCGQ11LM. With Zigbee2MQTT 2.14.4, the installed converter handles Basic telemetry and unsolicited `genOnOff` contact reports. It does not configure a contact binding or a reporting interval. The fields below are from the live bridge registry and database. None of the four have a contact filter or debounce. Office right has MQTT retention enabled.

| Device | Saved endpoint 1 descriptor | Saved bindings / reporting rules | Actual inbound evidence |
| --- | --- | --- | --- |
| Balcony left | Endpoint placeholder with empty cluster lists after the interview fallback | 0 / 0 | New Basic telemetry after the fresh-cell join. No confirmed open or close event. |
| Balcony right | Matches Office right, including input `genOnOff` | 0 / 0 | Last recorded contact 2025-11-30 14:37:25 CET. |
| Office right | Input includes `genOnOff` | 0 / 0 | Fresh On/Off reports at 12:17:06 and 12:17:11 CET. |
| Balcony door | Input includes `genOnOff` | 0 / 0 | Fresh On/Off reports at 12:13:13 and 12:13:17 CET. |

No saved reporting rule is missing relative to the working controls. Left's descriptor discovery timed out and is still incomplete despite the successful interview label. Verify unsolicited contact traffic with a direct magnet test. The capture can distinguish between a device that sends only Basic telemetry, a contact frame that fails to reach the coordinator and one that reaches Silent without a fresh MQTT update. A reinterview while the sensor is kept awake can be considered independently to recover descriptor metadata. Right's saved descriptor already matches the working controls. [MCCGQ11LM device reference](https://www.zigbee2mqtt.io/devices/MCCGQ11LM.html)

## 2026-12-15 · Remote Balcony left reinterview

The operator confirmed the magnet had already been tested and worked at the installed position. At 11:23:30 UTC, with joining closed and no physical action, sent one `lzig/bridge/request/device/interview` for `0x00158d000272623b`. The coordinator's node descriptor request appeared in frame 152 from `0x0000` via Sonos Front `0x602c` toward `0x40c6`. Frame 153 was the matching MAC ACK from the router. No forwarding transmission toward the sensor, sensor poll, or descriptor response was identified in the capture.

After ten seconds Silent logged `nodeDescRsp` timeout. The LUMI fallback again returned API `status: ok` and registry interview `SUCCESSFUL`. Endpoint 1 still had empty input and output cluster lists. This verified the remote request path to the parent and showed that the success label can coexist with an incomplete interview. It did not establish why radio transfer stopped after that hop or whether endpoint discovery would restore contact reports.

The original is `sniffer:/home/wass/capture/20261215T112301Z-balcony-left-remote-interview-ch11.pcap`, SHA-256 `f58ecf546f330313084c021cf7dd34faac69b107c5eb5df82c98c2a72e234b8e`. The private device Drive copy was verified against that hash. [Remote interview API](https://www.zigbee2mqtt.io/guide/usage/mqtt_topics_and_messages.html#zigbee2mqtt-bridge-request-device-interview)

## 2026-12-17 · Left reported open while closed

The operator reported that Balcony left shows open while the window is closed. Read-only checks on Silent at 14:41 UTC found Zigbee2MQTT 2.14.4 active. Left was still `0x40c6` and interview `SUCCESSFUL`. Endpoint 1 now lists `genOnOff` like the door and right, which replaces the empty lists recorded after the December 15 reinterview. Right had moved from `0xcad0` to `0x4536`, so it rejoined at some point after December 15. The journal does not yet show when.

From December 15 11:00 UTC through December 17 15:14 CET, the journal has 66 Basic attribute reports and 9 Basic read responses from left. It has zero `genOnOff` reports. Every Basic report carries the Xiaomi `0xFF01` struct with key `100` = `1`, which the converter decodes as `contact=false`. Key `10` = `24620` (`0x602c`) names Sonos Front as parent. The device itself therefore reports its reed input as open at each check-in. Zigbee2MQTT is not replaying a stale value. Check-ins arrive about every 50 minutes with LQI 129 to 147. Voltage was 3235 mV at the latest check-in. The power-outage counter changed from 282 to 283 between 12:06 and 12:57 CET on December 15. No `contact=true` was published in the period.

The `bridge/health` device counters cover only a short recent window: left was absent and the door showed one message. Use journal counts by IEEE, message type and cluster for before-and-after comparisons.

## 2026-12-17 · Wake and window transitions at the installed position

The channel 11 capture started at 14:55:33 UTC and ran with joining closed. The operator woke Balcony left with a short press, then opened and closed the window twice, about 5 s between actions. The trace has 736 frames when read at 14:57 UTC. All 12 frames involving `0x40c6` come from the wake press. Frames 188, 204 and 249 at 14:56:13.83, 14:56:16.57 and 14:56:19.48 UTC are Basic attribute reports with sequence numbers 71 to 73. Sonos Front `0x602c` forwarded each to the coordinator within 8 ms in frames 190, 206 and 251. MAC data polls follow. Silent logged all three, each with `100: 1`, and published `contact=false`. No frame from `0x40c6` follows the wake sequence. Silent logged no `genOnOff` report.

The radio path from the sensor through Sonos Front to Silent worked during the test. The window transitions produced no transmission. At the installed position, the sensor does not detect a change in its reed input. That points to magnet position or gap, or to the reed switch or its input. The next check holds the magnet directly against the sensor's marked side, off the window.

The original is `sniffer:/home/wass/capture/20261217T145533Z-balcony-left-wake-open-close-ch11.pcap`. Archive it to private Drive with its SHA-256.

## 2026-12-17 · Magnet test off the window

No capture was used. The operator removed the sensor and moved the magnet around it in all directions. Silent's journal logged 34 `genOnOff` attribute reports from Balcony left between 15:04:06 and 15:04:49 UTC. They alternated `onOff` 0 and 1, about one per second. The last report, at 15:04:49, was `onOff: 0`, which published `contact=true`. These were the first contact reports from this sensor since it joined on December 15.

The reed switch, sensor input and contact reporting path work. The failure on the window is mechanical: at the installed position, the magnet does not reach the reed switch. Remount the sensor and magnet with their marks aligned and the gap within the specified range. Verify one window open and close on `lzig/balcony window left`.

## 2026-12-17 · Installed test after remounting

After the operator remounted the sensor and magnet, they opened and closed the window twice. Silent logged alternating `genOnOff` reports at 15:27:21 (`1`, open), 15:27:24 (`0`, closed), 15:27:26 (`1`) and 15:27:29 (`0`) UTC. A fifth report at 15:27:32 UTC, `onOff: 1`, published `contact=false`. At 15:27:35 UTC, `onOff: 0` followed when the operator closed the window again. Silent finished on `contact=true` with the window closed. Three open and close cycles were verified at the installed position. Confirm the next hourly check-in reports `100: 0`.

## Test log

| Trial | UTC window and operator actions | Sensor, cell and location | Capture reference and SHA-256 | Frames, Silent logs and fresh contact state | Finding and next check |
| --- | --- | --- | --- | --- | --- |
| Passive baseline | 10:08:51.830–10:13:52.647 UTC, no actions requested | Left and right in place per test plan | Full baseline above | 1,798 frames and 146 Silent inbound events. No frames attributable to either window, and no new window contact state. | Proceed to separate short presses and physical contact transitions with the balcony door as control. |
| Short presses and physical transitions | 10:22:24–10:25:14 UTC, operator confirmed completion | Left, right and balcony door, installed | Coordinated trace above | No attributable window traffic or fresh window states. Door frames 749 and 838 matched open and closed MQTT reports. | Proceed to a coordinated left permit-join attempt. |
| Left permit join | 10:41:45–10:43:55 UTC, Sonos Front permit opened at 10:42:01 UTC | Physical balcony left per operator | Join trace above | Frames 236 and 244 confirmed association through Sonos Front for the IEEE named `office window right`. No frame matched the configured left IEEE. | Verify the physical-to-IEEE mapping with contact transitions while joining is closed. |
| Corrected Balcony left permit join | 10:55:04–10:57:22 UTC, Sonos Front permit enabled | Original Balcony left after physical swap corrected | Corrected join trace above | Permit acknowledged. No observed association or rejoin attempt. Expected IEEE remained absent. | Retry with a known-fresh CR1632 and record the LED response. |
| Fresh battery and repeat join | 11:05–11:07 UTC, Sonos Front permit closed after join | Balcony left, fresh CR1632 | Fresh-battery trace above | Frames 224 and 234 confirm join as `0x40c6`. No fresh contact transition from the physical test. | Test the magnet with joining closed. |
| Remote reinterview | 11:23:30–11:23:40 UTC, joining closed | Balcony left, no physical action | Remote-interview trace above | Frames 152 and 153 confirm one hop to Sonos Front. No descriptor response. Registry remains `SUCCESSFUL` with empty cluster lists. | Retry on confirmed activity before considering another join. |
| Unopened spare | Pending | Record test identity and location | | | |
| Installed follow-up | Pending | Record final device for each window | | | |

## Conclusions

Record the last confirmed stage and supporting evidence for each sensor, compare with the control and spare, and capture any lessons for subsequent investigations.
