Status: Closed

Closed 2026-12-17: the ON-only rule is deployed and replay-verified. The remaining physical press and shutdown checks need no code change. Reopen if presses go missing again.

Read-only inspection of Silent on Dec 16, 2026. All times below are CET. `pc_power.service` has run since Dec 14 at 14:01:51. Its on-disk `pc.js` matched the local Home Automation checkout SHA-256 `7db4f2bc90c8063097e70733121d9610f8f060d2d3051b7b3a5d157b1f984420`. The process launched `/home/wass/raspi/js/pc_control/pc.js`. The handler toggles the relay by its last reported state. Its manual OFF branch has no PC power check.

| Time | Measured evidence |
| --- | --- |
| Dec 15 19:49:40 | The PC socket's electrical read response reported 110 W. |
| Dec 15 19:49:45 | The button's `genMultistateInput` report carried `presentValue: 1`. Zigbee2MQTT published `action: single` to `lzig/pc button`. PC Power logged the manual OFF decision. Zigbee2MQTT received OFF on `lzig/pc socket/set` and the socket reported `genOnOff.onOff: 0`. |
| Dec 15 19:50:06 | The next single press took the ON branch and the socket reported `onOff: 1`. |
| Dec 16 10:28:29 | The only Dec 16 gesture in the journal through the morning inspection was an inbound `presentValue: 1`, decoded as `single`. PC Power issued ON in the same second and the socket reported `onOff: 1`. |
| Dec 16 10:29:28 | The socket reported 142 W at the first positive-power report observed after startup. |

Assuming the reported four presses ended at 10:28:29, three attempts left no decoded button gesture or controller decision. The journal cannot establish whether the switch registered each press or whether Zigbee delivery failed. The successful gesture had link quality 114 and the device reported 100% and 3005 mV. Those readings cover received reports.

| Layer | Evidence available |
| --- | --- |
| Zigbee2MQTT | Debug in `journalctl -u zigbee2mqtt.service` and `~/.local/share/zigbee2mqtt-staging/2.14.4/live-data/log/` shows inbound frames, MQTT events, commands and relay feedback. `database.db` holds device metadata and `state.json` holds cached state. |
| MQTT | Mosquitto routes the device event and socket command. The investigation reconstructed traffic from the Zigbee2MQTT logs. |
| PC Power | Info-level journal and `~/share/pc_control 2026-12-14.log` record command decisions. The app log filename is based on process start. Raw receipts are debug and gesture handling is verbose. |
| Loki | Queried matching Zigbee2MQTT and PC Power journal streams through Loki. Found the three published single gestures across both incident dates and the manual OFF decision. |
| InfluxDB | Queried the `mqtt` bucket from Dec 15 midnight CET. `network` by `name=pc button` returned battery, voltage and link quality. `battery_observation` by `name=0x00158d0001e7a12b` returned direct battery voltage. `socket` by `name=pc socket` returned power, energy, current, voltage and link quality. The query returned no gesture, command or relay state fields for these devices. |

The automatic low-power branch also logged OFF decisions at Dec 15 09:32:40 and 20:57:46. Its current counter counts low-power messages instead of measuring elapsed idle time. The 19:49:45 command came from the manual branch.

Live services, settings and relay were inspected without changes.

## Automatic cutoff review

| Dec 15 CET | Zigbee2MQTT and PC Power evidence |
| --- | --- |
| 09:32:40 | In the preceding 12 minutes, the socket published 22 reports with relay OFF and 0 W. It then reported relay ON. PC Power immediately logged the automatic shutdown, Zigbee2MQTT received OFF, and the relay reported OFF in the same second. It reported ON again at 09:32:41 and measured 60 W at 09:32:45. The initiating source for the ON transition was not established. This sequence matches the automatic cutoff carrying low reports across the OFF-to-ON transition. |
| 19:49:45 | Fresh electrical read responses ranged from 94 to 131 W during the preceding 12 minutes, with 110 W at 19:49:40. The command followed the single press and PC Power's manual branch log. |
| 20:57:46 | The socket reported 57 W at 20:50:46, then fresh 0 W samples from 20:51:46 through 20:57:46. The relay was ON until the automatic cutoff. It fired after six minutes of observed low power against the specified seven minutes. Additional full-state messages carried the same low power. Whether the PC was asleep or shut down is unknown. |

Offline replay of the matching `pc.js` used a stubbed MQTT client and a controlled clock. Ten OFF-state 0 W messages followed by the first ON/0 W report emitted OFF. A button-requested startup followed by 11 ON/0 W messages over 110 ms emitted ON then OFF. Eleven ON reports with explicit null power also emitted OFF because JavaScript evaluates `null < 10` as true. A 110 W report cleared ten accumulated low reports. A single press after an ON/110 W report independently emitted OFF through the manual branch.

The implementation counts MQTT messages rather than elapsed idle time. It can count stale power repeated on relay or unrelated attribute updates, and it has no startup grace. The 60-second cooldown starts after automatic OFF and does not protect the first ON transition. See the [Home Automation handoff](handoff.md#automatic-cutoff) for the corresponding checks.

## Installed fix and activation

The Home Automation checkout contains the ON-only handler, `js/pc_control/pc_power.js`, the MQTT connection handling, the socket-frame observer and `js/pc_control/pc_power.test.cjs`. The button sends an idempotent ON even with unknown relay state. It clears idle history immediately and waits for a new relay observation. The separate automatic cutoff waits out 120 seconds of startup grace. It requires seven continuous minutes under 10 W from actual power frames, a fresh relay observation, and no power gap over 90 seconds. Disconnect or Zigbee2MQTT state change discards evidence. PC commands are unretained and do not queue through disconnect.

All six tests passed in both the Windows checkout and Silent's isolated staging directory with its real PC Power config. A separate smoke test with an isolated Mosquitto broker on Silent verified that a retained gesture issued no command, a fresh gesture issued one ON, a relay observation confirmed the new session, and merged zero-watt messages issued no OFF. The installed `pc.js` SHA-256 is `5c52e457af8c1df159d25bdfab47369f157480e4b961a4ce7cb77aba660d9d9f`. The installed observer SHA-256 is `accc20a85b16e7393755753a88e2f9700ab65f52841f0b35f093b4ecd863e70c`. Both approved `sudo -n systemctl restart` commands returned `sudo: a password is required`. At the last process check, both old processes were active. The new files will load when an administrator restarts Zigbee2MQTT and PC Power.

The previous PC Power files are on Silent at `~/.local/share/pc-power-fix/20261216/before/`. Roll back by restoring `pc.js`, `mqtt.js`, and `specification.md` in `~/raspi/js/pc_control/`, moving `pc_power.js` and `pc_socket_observation.js` out of their runtime directories, and restarting both units under the host's approval procedure.

## Live verification after activation

The operator restarted both services at 11:02:58 CET. Silent's Zigbee2MQTT registry and journal confirmed the new socket observer loaded at 11:03:03. PC Power started with the ON-only handler and connected to MQTT. The observer published actual electrical readings of 83 W at 11:04:03, 68 W at 11:05:03 and 70 W at 11:06:03. The relay's read responses confirmed ON, and the controller logged the startup grace at 11:04:03.

The operator tried one physical press followed by two presses about five seconds apart. No new PC-button Zigbee message or gesture appeared in the post-restart journal for those attempts. The button registry still named the expected IEEE identity `0x00158d0001e7a12b`. This leaves the switch and radio path unverified independently of the deployed controller.

At 11:06:10 the already-ON socket was checked through one labeled synthetic MQTT gesture, `pc-power-live-verification-1797415569826`. The controller logged that it cleared idle history and issued exactly one ON command. Two fresh relay observations reported ON, and the controller started a new 120-second startup grace. The capture showed no relay OFF. No live low-power cutoff was induced. The timed cutoff remains verified only by automated replay until a coordinated physical PC shutdown.
