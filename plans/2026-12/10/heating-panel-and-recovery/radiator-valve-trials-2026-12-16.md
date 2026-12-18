# Radiator valve trials, December 16, 2026

The supervised trials on Silent used Zigbee2MQTT 2.14.4. Both Spirit SPZB0001 heads had software build `18181120`, application version 18 and hardware version 34. All times are CET.

## Bedroom direct opening

The Bedroom head (`0x00158d0001922d4f`) tested a direct full-open request from a cold radiator and the return to automatic regulation.

| Time | Recorded evidence |
| --- | --- |
| 16:04:36 | The independent Bedroom radiator sensor measured 18.72 °C. |
| 16:05:40–41 | Fresh thermostat reads confirmed automatic mode (`2`), valve position `0`, effective target 15 °C, local temperature 17.08 °C and window override clear. The Bedroom contact's latest reported state was closed. |
| 16:05:47–56 | Zigbee2MQTT sent direct mode (`1`) followed by position `255`. The valve read back mode `1` and reported 100% heating demand. Zigbee2MQTT decoded the position read response as `null`. The independent radiator sensor's directed read timed out. |
| 16:06:09–16:08:08 | Three writes of the documented automatic mode (`2`) returned `INVALID_VALUE`, including a retry after closure. |
| 16:07:29–49 | A direct close command (`valve_position: 0`) was followed by an unsolicited 0% demand report and a fresh position `0` read response. The effective target still read 15 °C. |
| 16:09:02–03 | After reapplying the original target and requesting `system_mode: auto`, the device still read back direct mode (`1`), position `0`, target 15 °C and window override clear. |
| 16:09:37 | The independent radiator sensor reported 21.73 °C, up 3.01 °C from baseline. This was about two minutes after reported closure and before the battery power-cycle. |
| 16:10:52–16:11:13 | A safe change to 14.5 °C and back to 15 °C was confirmed by fresh reports. Direct mode (`1`) and position `0` still read back at the original 15 °C target. |
| 16:11:41–45 | The user briefly removed and reinserted a battery. The head re-announced on Zigbee and read back automatic mode (`2`). Around startup, a fresh read showed 20 °C and 100% demand, followed within seconds by unsolicited 15 °C and 0% reports. The recorded Bedroom topic contained no new setpoint command during the restart. |
| 16:12:04–05 | Fresh reads confirmed automatic mode, position `0`, original 15 °C target and clear window override. |
| 16:14:38–16:15:24 | The independent radiator sensor reached 26.38 °C. A subsequent directed read confirmed thermostat demand was 0%. |
| 16:19:38 | The independent radiator sensor reached 28.95 °C. |
| 16:24:38–16:25:10 | The radiator sensor reached 30.01 °C. A directed read confirmed 0% demand, automatic mode, position `0` and the 15 °C target. |

The delayed independent samples showed warming after the open request. The sensor supplied no sample while the valve was commanded open, so the exact onset is unknown. The sensor was still warming about 17 minutes after the close request, with successive five-minute increases of 4.65 °C, 2.57 °C and 1.06 °C. The brief startup demand, thermal lag and continued flow can all affect this trace. The trial did not measure water flow. Over the preceding six hours, the median Influx temperature gap was roughly five minutes in Bedroom and twelve minutes in Office, with gaps up to thirty minutes in both rooms.

Community users have observed some heads returning to automatic mode after an unspecified time in direct mode. That behavior remains unverified on this Bedroom head. [Home Assistant community report](https://community.home-assistant.io/t/eurotronic-error-messages-regarding-trv-mode-and-modes-switch-for-no-reason/341693/7)

## Office closure with a high target

The Office head (`0x00158d0001922d22`) was tested with an operator by the radiator after Bedroom was recovered.

| Time | Recorded evidence |
| --- | --- |
| 15:49:30 | The last pre-test Office radiator sample was 19.53 °C. The directed baseline read later timed out. |
| 16:17:43–44 | Fresh reads confirmed automatic mode, position `3`, effective target 18 °C and window override clear. Both contacts had recently reported closed. |
| 16:17:50–16:18:05 | Zigbee2MQTT sent target 23 °C, direct mode (`1`) and position `0` in order. All three values read back. |
| 16:18:30 | A directed read returned heating demand 1% (raw value `3`) while requested position was `0`. The user reported `1` on the TRV display during the hold. |
| 16:19:29–30 | `office heater weather`, attached to the radiator metal, measured 19.58 °C. A directed read confirmed the same value. |
| 16:20:10 | The Living radiator sensor measured 38.90 °C. |
| 16:20:44–48 | At the end of the roughly three-minute hold, the Office still read target 23 °C, direct mode and position `0`. The Office temperature read near the end timed out. The original 18 °C target and automatic mode were restored and read back remotely. The operator confirmed 18 °C on the display. |

The operator confirmed the Office radiator stayed cold during the hold. The Office temperature sample was 0.05 °C higher than the last pre-test reading. That baseline was 28 minutes old and the end read timed out, so the remote trace shows no appreciable warming at the sampled time. The Living reading confirms a warm radiator elsewhere during the trial.

These trials support tracking effective target, direct mode, reported demand and independent radiator temperature together. Use a room-specific cooldown interval and check the age of the radiator sample before interpreting disagreement. The two heads accepted direct control but differed in how they returned to Auto. Keep automatic mode changes out of a recovery routine until rollback is repeatable on the affected head.

## Living force-close capture

The user reproduced the unwanted Living heat and started a force-close on `living heat` (`0x00158d000192dd3e`, short `0x2cbf`). The radio capture was running on channel 11 from 18:11:21 to 18:19:50. The MQTT request comes from the Zigbee2MQTT journal on Silent.

| Time | Recorded evidence |
| --- | --- |
| 15:20–18:05 | `living heater weather` read 38.69–39.31 °C. `living weather` (room) read 21.9–22.1 °C. The valve reported target 12 °C, raw demand `5` and its own temperature 25.43 °C at 15:47 and 25.98 °C at 17:08. Raw host flags were `1` (window clear) at 16:57 and 17:57. |
| 18:12:30 | The MQTT read request `{"trv_mode":"","valve_position":""}` arrived. |
| 18:12:33.62–.69 | Frames 405–416: read-backs showed automatic mode (`2`) and **valve position `5`**. |
| 18:12:33 | `lzig/living heat/set` received `{"trv_mode":1,"valve_position":0}`. |
| 18:12:33.74–.82 | Frames 422–432: the valve accepted mode `1` and then position `0` (manufacturer `0x1037`, attributes `0x4000` and `0x4001`). |
| 18:12:34.36 | Frame 453: unsolicited report of its own temperature, **10.25 °C** (raw `1025`). |
| 18:12:40.84–.97 | Frames 491–501: read-backs showed mode `1` and position `0`. From 18:12:41 the head polled about every 100 ms for one second, then every 6 s. |
| 18:18:24–30 | Frames 2448 and 2470: error status `0` and an hourly report with raw demand `5` and the occupied and unoccupied targets 19 and 16 °C. |
| 18:20:10 | `living heater weather` read 38.71 °C. This was 8 minutes after the close, too early to judge cooling. |
| 18:22:19 | A directed read still returned 10.25 °C, mode `1` and position `0`. |

The close reached the head and is confirmed by read-back. Before the close, automatic mode with a 12 °C target and a 26 °C reading of its own still held the valve at raw position `5`. After the close, demand stayed at raw `5`. The head's own temperature fell by 15.7 °C at the mode change while the room stayed at 22.1 °C. Throughout, every published MQTT payload kept `window_open: true` from the December 15 override. Cooling will be checked from the Influx `living heater weather` series. At about one sample every 30 minutes, this needs samples until at least 19:20. The head is still in direct mode at position `0` and will not regulate until it is restored. The general lessons are in the [Eurotronic rogue-heating reference](../../../../projects/home-automation/devices/eurotronic/spirit-trv/rogue-heating.md).

| Evidence | Location | SHA-256 |
| --- | --- | --- |
| Radio capture, 2,873 frames | `sniffer:/home/wass/capture/20261216T171119Z-living-heat-force-close-ch11.pcap` | `3b4fb30ef6dcc6a9d689f8b7836d83d3a9371966bbb85ff76fc167ae4e48a5ef` |
| MQTT log, from about 18:13 | `silent:~/.cache/captures/20261216T171119Z-living-heat-mqtt.log` | `cd48048fbb454cac88d9ea2da88b9a39026d14cbd8fdb1f59b00d98196c4e2b5` |

These files are not yet copied to private Drive.

## Living open-then-close recovery

At about 18:30 the user measured 48–50 °C on the Living radiator, so the 18:12 close had not stopped the heat. A second radio capture ran from 18:33:25 to 18:42:20 on channel 11.

| Time | Recorded evidence |
| --- | --- |
| 18:34:10 | Frames 327/329: another position `0` was accepted. No demand report followed. |
| 18:34:29 | Frames 402/404: position `255` was accepted. |
| 18:34:42–54 | Frames 526 and 560: demand reports of raw `255`, then `232`. |
| 18:35:30 | Frames 771/773: position `0` was accepted. |
| 18:35:37 | Frame 851: demand report of raw `0`. |
| 18:36:13 | Frames 1080–1091: read-backs showed mode `1` and position `0`. |
| 18:38:33 | Frame 1828: error status `0`. |
| about 18:42 | The user measured 45–46 °C at the same spots as the 48–50 °C reading, and the head display showed `0`. |

The 18:12 close and the 18:34:10 re-send both left demand where it was. The open-then-close cycle produced the first demand `0` report of the day, and the radiator started cooling. This matches the user's earlier experience that the head closes only after a much higher target is set briefly and then a low one. `living heater weather` sent no extra report between its 30-minute reports. It read 38.71 °C at 18:20 and 37.50 °C at 18:50, the first drop since the morning. The room sensor stayed at 22.1 °C. At 18:44:52 the head's own temperature reported 25.43 °C again. At about 18:51 the user measured 35–36 °C on the radiator metal. That is 14 °C below the 48–50 °C reading about 20 minutes earlier, and confirms that the open-then-close cycle closed the valve. The single direct close at 18:12 had not.

| Evidence | Location | SHA-256 |
| --- | --- | --- |
| Radio capture, 3,059 frames | `sniffer:/home/wass/capture/20261216T173320Z-living-heat-desperate-close-ch11.pcap` | `41f492b191d256cfd4148725422c710a038a67c5a04e10112631396706405dd5` |

## Full-stroke Health action and Living automatic restore

At 19:05 the Home API `radiator_health.py` on Silent was replaced with the full-stroke close. The previous file is in `~/.local/share/home-automation-api/before-full-stroke-close-20261216T1905/`.

At about 20:05 the repositories were reconciled with what was running. `home-automation` commit `deeaaa1` records the deployed services. These include live-only files: `service_health.py`, the Zigbee2MQTT 2.x extensions and the `~/raspi` Hue click handling. Commit `352c65f` adds the full-stroke close and allows a repeat when the radiator stays warm. Both are pushed. `~/raspi` was fast-forwarded to `352c65f`. Its previous local edits are stashed and archived in `~/.cache/raspi-before-sync-20261216T2004.tar.gz`. `user/update-lighting.sh --refresh` then redeployed the Home API from `~/raspi`, with rollback files in `before-lighting.zIBP9Cy3`. The script now also ships device, radiator and service health and the telemetry policy. A dry run of its config merge changed no live key. All 80 backend tests passed on Silent. After the probe warmed up, all five heaters showed `canClose`. Home Console commits `4f1e2cd` (the installed 0.8.17 source), `47d9115` (0.8.18) and `d65d9af` (spec) are pushed. The 0.8.18 install is pending a connected phone. A third channel 11 capture ran from 19:06:13 to 19:12:16.

| Time | Recorded evidence |
| --- | --- |
| 19:06:24 | `POST /api/home/v1/heating/recovery` with `force_close` for `livingroom` returned `working`. The initial read showed mode `1` and position `0`. |
| 19:06:26 | Frames 72–82: mode `1` and position `255` were accepted. Frame 95: the head reported its own temperature as 0.01 °C. |
| 19:06:39 | Frame 265: demand `255`. The API published position `0`, which reached the head at 19:06:45 (frames 335/338). |
| 19:06:52 | Frame 414: demand `0`. |
| 19:06:58–19:07:00 | Read-back showed mode `1` and position `0`. The action was `verified` with `motor` `{"opened": true, "closed": true}`. |
| 19:07:17 | Frames 571/573: `{"trv_mode": 2}` was accepted. |
| 19:07:42 | The read showed mode `2`, position `0`, target 12 °C and the head's own temperature at 0.02 °C. |
| 19:09:08–19:11:54 | The head reported 24.26 °C. Four reads showed mode `2` and position `0`. Frame 2175 reported target 12 °C. |

`living heater weather` read 33.71 °C at 19:05 and the user measured 35–36 °C on the metal at about 18:51. The user considers the head mechanically suspect and will investigate later.

| Evidence | Location | SHA-256 |
| --- | --- | --- |
| Radio capture, 2,692 frames | `sniffer:/home/wass/capture/20261216T180608Z-living-heat-button-and-auto-ch11.pcap` | `d098f787d3cd841563f1226a30713e62bf9e69799ab0bdd2b3be70059545f6db` |

## Evidence archive

Original evidence is in private Drive under `home-automation/zigbee/2026-12-16-bedroom-valve-trial/`.

| File | SHA-256 |
| --- | --- |
| `rogue-heating-20261216-trial-v2.jsonl` | `3aa951766a75aaa86ebd504e0d141cbbe6154ce8a51d1b697e87800b827e687f` |
| `rogue-heating-20261216-bedroom-zigbee.log` | `aae870bc6feccf001c794860cac638b89dc85576b11593deaa1f9f0b5583ed32` |
| `rogue-heating-20261216-bedroom-recovery.log` | `b63f0735481f5c9420ebca86fde2862fd4a1041a2d40e78d310dd254b0eb8933` |
| `rogue-heating-20261216-bedroom-cooldown.log` | `93bb2c8bb523b6a48464223076fe6b368bcb01fd5e17de783ffefbc572a73e65` |
| `rogue-heating-20261216-office.jsonl` | `f901f7832fd92615d258bd4e51fde1448eff62a9c083f34a256c00033e363def` |
| `rogue-heating-20261216-office-zigbee.log` | `f1189a41e475d4591cf77bbae59441c2aa64c64d0e18b39bc9e9210f00813771` |

The documented control values are in the [Zigbee2MQTT device reference](https://www.zigbee2mqtt.io/devices/SPZB0001.html#trv-mode).
