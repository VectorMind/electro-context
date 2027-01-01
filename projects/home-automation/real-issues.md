# Real issues, the full list

Collected on 2026-12-19 from plans, fixes and device notes. This is the source for the website page [Real Issues](https://homesmartmesh.github.io/projects/home-automation/real-issues/), kept in `content/projects/home-automation/real-issues.md` of the website repository.

**How to use it:** pick open rows, write them for readers of the website, then set the status to "On the website". Add a row here when something new goes wrong. Leave out device addresses and host names on the website.

**Good first picks:** 5, 6, 9, 11 and 14, because others can run into them too.

## Candidates

| No. | Issue | What we know | Source | Status |
| --- | --- | --- | --- | --- |
| | **Valves and heating** | | | |
| 1 | A valve's own thermometer jumps after a mode change | 25.98 °C, then 10.25 °C within a second, later 0.01 °C. The room had 22.1 °C. Wrong for up to 30 minutes | [Rogue heating](devices/eurotronic/spirit-trv/rogue-heating.md) | Open |
| 2 | A valve refuses automatic mode | Three writes rejected. Only taking the batteries out helped. Other valves with the same firmware accepted it | [Failure modes](devices/eurotronic/spirit-trv/failure-modes.md#automatic-mode-rejected) | Open |
| 3 | The radiator sensor does not measure the metal | It showed about 38.7 °C while the surface had 48 to 50 °C, and it reports only every 30 minutes | [Rogue heating](devices/eurotronic/spirit-trv/rogue-heating.md#requirements-for-detection-and-force-close) | Open |
| 4 | "Window open" a day after it was closed | The merged message repeated a flag of the previous day | [Rogue heating](devices/eurotronic/spirit-trv/rogue-heating.md#measured-device-behaviour) | Open |
| 5 | A stuck window sensor could lock the user out of heating | While paused, every change was refused. Now "Heat anyway" exists, and a silent sensor never blocks | [Home Console plan](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/18/window-heating-state/plan.md) | Open |
| | **Sensors and buttons** | | | |
| 6 | A window contact was silent for a year | Last contact on 2025-11-30, found on 2026-12-15 | [Balcony contacts](../../plans/2026-12/15/balcony-window-contacts/implementation.md) | Open |
| 7 | A contact reports "open" at every check-in | More than two days of check-ins, never a change. It reported a real change again on 2026-12-17 | [Balcony contacts](../../plans/2026-12/15/balcony-window-contacts/implementation.md) | Open |
| 8 | Two identical sensors were swapped | The test on the balcony produced the address of an office sensor | [Balcony contacts](../../plans/2026-12/15/balcony-window-contacts/implementation.md) | Open |
| 9 | Four button presses, one arrived | Link quality 114 and battery 100% on the one that arrived. Where the others were lost is unknown | [PC button](../../plans/2026-12/16/pc-button/implementation.md) | Open |
| 10 | A device loses its reporting settings | The server still believes they are set, so it never sends them again by itself | [Troubleshooting](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee2mqtt/troubleshooting.md) | Short mention on the Android page |
| | **Sockets and power** | | | |
| 11 | The PC was switched off right after it was switched on | The rule counted messages, not time, and old "0 W" messages counted too | [PC button](../../plans/2026-12/16/pc-button/implementation.md#automatic-cutoff-review) | Open |
| 12 | A plug reports 0 W about a minute late | The converter held a zero back, 61 s for power. A steady zero current never arrived | [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/doc/zigbee-data-flow.md#converter-behaviour) | Open |
| 13 | One TV socket filled the database | 97 million values since May 2024, reduced to 359 thousand without losing the hourly peaks | [TV history cleanup](../../plans/2026-12/13/zigbee-reporting/tv-history-cleanup.md) | Open |
| 14 | A smart socket powers the Wi-Fi mesh | Switching it off could cut off the network it is controlled with. Agents can see sockets but not switch them | [Agentic control](agentic-control/README.md) | Open |
| | **Server** | | | |
| 15 | A USB radio was missing | Only one of two radios was found, so the Thread sensors were silent. Reconnecting helped, and fixed names now protect against a swap | [Thread radio](../../plans/2026-12/10/silent-thread-radio/plan.md) | Open |
| 16 | Zigbee2MQTT used 1.48 GiB of memory | 216 MB after the update from 1.37.1 to 2.14.4 | [Migration](../../plans/2026-12/13/zigbee2mqtt-migration/implementation.md) | Open |
| 17 | The database rejected readings without notice | Whole and decimal numbers were mixed in one field. 23 readings were restored from the log | [Shelly valve, History](../../plans/2026-12/18/living-shelly-valve/implementation.md#history) | Open |
| 18 | An open window cannot be detected reliably by temperature | Parked. Do not publish before the work continues | [Window plan](../../plans/2026-12/12/window-heating-protection/plan.md) | Hold |

## On the website

| Issue | Page |
| --- | --- |
| Eurotronic Spirit heats when nobody asked | Real Issues |
| Eurotronic Spirit disappears without notice | Real Issues |
| Shelly BLU TRV sleeps, and a single command is often lost | Real Issues |
| A device changes to a weak parent | Real Issues |
| The link quality shown is the one of the last hop | Real Issues |
| Paired, but the window contact never reports | Real Issues |
| An old value looks fresh | Real Issues |
| Batteries in five steps: 100% until dead, weak cells, old stock, 1.2 V, regulated 1.5 V | Home Automation |
| The server address was fixed in the ESP32 of the lamp | Retro Light |

"On the website" includes pages that are written and wait for publication.
