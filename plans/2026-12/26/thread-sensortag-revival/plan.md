# Thread SensorTag revival

Opened 2026-12-26. The four custom Thread SensorTags have been out of service since the [Thread retirement](../../12/thread-dormancy/plan.md). Zigbee covers the room measurements. The owner names three reasons for another test cycle:

- **Light.** There is no cheap light sensor at home. The tag has one, a VEML6030.
- **Battery life.** New firmware may extend it considerably. The old tags fell short of the expected life.
- **Interest in Thread itself.** The USB dongle crashed on its own after a few months of running.

This plan also covers better 3D printed cases. The tags stay a test until the exit checks pass. No room depends on them.

## What is known

| Subject | State | Source |
| --- | --- | --- |
| New firmware | By Informaticore, merged on 2026-12-25. nRF Connect SDK v3.4.3, one report every 30 s | [Repository](https://github.com/HomeSmartMesh/nrf52_thread_sensortag), [issue 7](https://github.com/HomeSmartMesh/nrf52_thread_sensortag/issues/7) |
| Current | Measured by its author at 3.0 V: 2.8 µA asleep, 5.5 µA on average. Not repeated here | [Power measurements](https://github.com/HomeSmartMesh/nrf52_thread_sensortag/blob/main/docs/power-measurements.md) |
| Battery life | Estimated by its author: 3 to 4 years indoors on a CR2032. Not proven by a long run | Same |
| Known old drain | An older firmware used about 6 mA when the tag found no network | [Issue 16](https://github.com/HomeSmartMesh/sdk-hsm-sensortag/issues/16) |
| Receiver | The new firmware sends to a Home Assistant integration. MQTT is no longer part of it | [README](https://github.com/HomeSmartMesh/nrf52_thread_sensortag#readme) |
| Border router | Needs Thread 1.3 or newer with a DNS-SD discovery proxy | Same |
| Case | Two STL files, top and bottom. No editable source found in the repository | [enclosure](https://github.com/HomeSmartMesh/nrf52_thread_sensortag/tree/main/enclosure) |
| Programming | The printed clip works, but its spring pins slip out easily | Owner, 2026-12-26 |

## Steps

1. **One tag on the bench.** Confirm the board version and its light sensor. Flash the new firmware. Improve the clip first if the pins get in the way.
2. **Receive its data.** Bring back a border router following the [reactivation route](../../../../projects/home-automation/spec.md#bathroom-weather-and-thread-dormancy). For the first test, the repository's own [test receiver](https://github.com/HomeSmartMesh/nrf52_thread_sensortag/tree/main/tools) prints each packet without Home Assistant. Settle the receiver decision below before the long run.
3. **Measure the current**, attached and with the router switched off. The second case is where the old firmware drained the battery.
4. **Dongle endurance.** Keep a log of the router and the dongle from the first day, so the next crash leaves evidence. Compare the dongle firmware version with the current one before the start.
5. **Long run.** One or two tags on fresh cells, with the voltage recorded.
6. **New case.** Start after step 1, because the measurements need a tag on the bench. It does not wait for the long run.

## Requirements for the case, as a proposal

- Light reaches the VEML6030 through an opening or a thin window. Its effect on the reading is measured.
- Air reaches the MS8607, away from the warm side of the board.
- The CR2032 can be changed without tools, and the programming contacts can be reached.
- The antenna of the module stays clear of metal and screws.
- It stands on a shelf and can be fixed to a wall.

The editable model belongs to model-projects, following the [ownership table](../../../../WORKFLOW.md#ownership-and-handoffs).

## Open decisions

| Decision | Options | Proposal |
| --- | --- | --- |
| Receiver | The Home Assistant integration, or a small bridge from the new packet format to MQTT | The bridge, because the home system already works with MQTT. It can start from the test receiver |
| Where the test router runs | Silent, or a separate machine | Silent, decided by the owner on 2026-12-29 for the [Matter plan](../../29/matter-thread-integration/plan.md), which builds the same router. The first proposal was a separate machine |
| Test length for the dongle | The crash came after a few months | Six months |

## Exit checks

| Check | Status |
| --- | --- |
| One tag reports light, temperature, humidity and pressure with the new firmware | Open |
| Average current measured here, attached and without a router | Open |
| Light reading compared with a reference, with and without the case | Open |
| Dongle and router ran for the agreed time, or a crash is explained by its log | Open |
| Battery voltage trend recorded for at least three months | Open |
| New case printed and tried on a tag | Open |
| Decision recorded: back in service as light sensors, or deprecated | Open |

When this plan ends, update the state and next ideas on the [Thread SensorTag page](https://homesmartmesh.github.io/projects/thread-sensortag/). Its data is in `data/projects/thread-sensortag.yaml` of HomeSmartMesh/homesmartmesh.github.io.

[Implementation evidence](implementation.md)
