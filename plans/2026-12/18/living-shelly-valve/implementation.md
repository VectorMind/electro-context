# Implementation

Deployed on 2026-12-18 from Home Automation commits `d288da6` and `905061d`.

## How the valve behaves

A packet capture next to the valve shows it polling the coordinator every 20.14 s. The coordinator drops a queued frame after about 3 s, so a single command reaches the valve about 15% of the time. Zigbee2MQTT's converter keeps a lost command but only resends it after the valve sends a report by itself. The first single command took more than four minutes.

`shelly_valve_delivery.js` runs inside Zigbee2MQTT and repeats a command or read every 3 s until the valve confirms, for at most 2 minutes. Senders publish once. Repeats stay inside Zigbee2MQTT, so the command history holds each command once.

The valve has no window function over Zigbee. Heat Cut closes it with `system_mode: off` and resumes it with `heat`. The valve keeps its target while it is off.

## Measured after deployment

Each command was published once.

| Command | Path | Confirmed after |
| --- | --- | --- |
| Target 25 °C, valve opened to 100% | Home API | 5.1 s |
| Off, valve closed | MQTT, as Heat Cut sends it | 19.1 s |
| Heat | MQTT, as Heat Cut sends it | 9.9 s, reopened about 52 s later |
| Target 21.5 °C, then 21 °C | Home API | 10.0 s and 12.2 s |
| Target 22 °C, then 21 °C | Astro page | 16.6 s and 13.5 s |

The valve was left at 21 °C in Heat mode.

The same morning, the office right window was opened and closed to check Heat Cut after its move to the user manager. The Eurotronic valve went to 5 °C 4 s after opening, and returned to 18 °C after closing.

## History

Room temperature history is unaffected. Valve history before the swap stays under the name `living heat` and new data is under `living trv`, both tagged with the room.

The work exposed an older fault. Influx rejected valve readings whose number type differed from the first one in the weekly shard, so whole and half degrees displaced each other. At least 21 readings were lost between December 4 and 18. Temperatures are now always stored as decimals, each in its own point. The current shard already holds `current_heating_setpoint` as an integer, so that one field from the four Eurotronic valves is rejected until the next weekly shard starts. Valve demand and temperature are stored normally.

## Other changes

- The app's Services page also lists Heat Cut, Bathroom, PC Power, Telemetry policy, Home Console HTTPS, Astro and Home 3D.
- Watchbots is in `archive/watchbots` and its service is disabled. `devices.yaml` now holds the installed valves by make, and `eurotronic_reconfigure.py` reads them there.
- The Astro change is committed locally in `astro-home-control` and not pushed, because an earlier local commit there is also unpublished. Silent runs the change as a working-tree patch.
- Force close and valve recovery on Health stay limited to the Eurotronic valves.

## Rollback

On Silent: Zigbee2MQTT extensions in `~/.cache/z2m-deploy/20261218-110037/`, Influx writer release `telemetry.iXciLpW3`, Home API in `~/.local/share/home-automation-api/before-lighting.b9IcchHw/`, Astro in `~/.cache/astro-before-trv.NQizDb/`. Restore the extensions, writer and Home API together.

## Captures

On the sniffer in `/home/wass/capture/`, channel 11:

| File | SHA-256 |
| --- | --- |
| `20261218T093735Z-living-trv-control-ch11.pcap` | `787371f3a85656c83a583c5968e4efedc63ecc3fc875b959c3d721da163e5d3c` |
| `20261218T094340Z-…` | `74a0e49cf17dce13c7768007a0af0034ef61c0ae6cef60fa5484bb060d0f6aa7` |
| `20261218T094612Z-…` | `1193bbdb08caebdbb6ba570128bf3e73864f1f7994a28d898f42b90519b89b8e` |
