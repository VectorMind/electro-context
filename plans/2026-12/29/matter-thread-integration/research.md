# Research for the Matter integration

Collected on 2026-12-29. Web pages were read through a fetch service that partly returned stored copies some weeks old, so check a page again before relying on its status. Device facts come from the linked pages, not from our own measurements.

## IKEA devices

| Device | Function | Power | Thread role | Fits here |
| --- | --- | --- | --- | --- |
| TIMMERFLOTTE | Temperature, humidity, display | 2 × AAA | Sleepy end device | Room climate. First candidate |
| MYGGBETT | Door and window contact | 1 × AAA | Sleepy end device | Heat Cut, only after the test |
| MYGGSPRAY | Motion and light level, IP67 | 2 × AAA | Sleepy end device | Light. May answer the missing cheap light sensor of the SensorTag plan |
| KLIPPBOK | Water leak, own siren | 1 × AAA | Sleepy end device | New: washing machine, dishwasher |
| BILRESA | Remote, two buttons or scroll wheel | 2 × AAA | Sleepy end device | Hue and scene control |
| LILJEBAGGE | Radiator valve | 2 × AA | Not found | See below |
| ALPSTUGA | CO₂, PM2.5, temperature, humidity | USB | Full end device | Office air. One review found its CO₂ far off |
| GRILLPLATS | Plug with energy metering | Mains | **Router** | Extends the network, sockets panel |
| KAJPLATS | Bulbs, also Zigbee | Mains | Full end device | Low need, Hue is in place |

Sources: [range and Thread roles](https://www.matteralpha.com/news/ikea-launches-21-new-smart-home-devices-with-native-matter-support), [cells](https://www.matteralpha.com/explainer/when-it-comes-to-an-ikea-smart-home-you-can-t-have-too-many-aaa-batteries), [MYGGSPRAY data](https://www.matteralpha.com/ikea-of-sweden/myggspray-wireless-motion-sensor-p3325), [review](https://appleinsider.com/articles/26/05/15/ikea-matter-over-thread-review-amazing-smart-home-tech-when-they-work).

**Firmware.** Update new devices first. The Matter Server gets the files from the public Matter ledger and sends them over Thread, slowly for sleepy devices.

| Device | Version | Change |
| --- | --- | --- |
| [TIMMERFLOTTE, KLIPPBOK](https://www.simon42.com/ikea-timmerflotte-klippbok-firmware-matter-1-5/) | 1.2.2 and 1.1.1, November 2026 | Matter 1.5, Thread 1.4, stability, serial number |
| [MYGGBETT](https://homekits.de/matter-update-fuer-den-ikea-myggbett-kontaktsensor/) | 1.1.4, May 2026 | Matter 1.4, better reachability |
| [MYGGSPRAY](https://www.matteralpha.com/ikea-of-sweden/myggspray-wireless-motion-sensor-p3325) | 1.1.4, April 2026 | Matter 1.4 |

**Battery life.** IKEA gives about 15 months for MYGGSPRAY with its LADDA cells. One owner loses [5 to 6 % a month on MYGGBETT](https://community.home-assistant.io/t/myggbett-door-window-sensor/988122), another reports [two to six months on KLIPPBOK](https://community.home-assistant.io/t/ikea-klippbok-icd/1017526). Battery percentages can assume alkaline cells and then read low with rechargeable ones, as [measured on BILRESA](https://github.com/tdamsma/ikea-bilresa-e2490).

**BILRESA scroll wheel.** [Measured by a user](https://github.com/tdamsma/ikea-bilresa-e2490): nine endpoints, three per group for the two directions and the click. A turn arrives as repeated presses and the final count is the number of steps. A short tap completes after about 0.5 s. Its author saw no live events unless the subscription asked for urgent delivery. The server's default subscription was not checked for this.

### LILJEBAGGE radiator valve

Released in autumn 2026, [€14.99 in German stores](https://matterhome.io/news/ikea-liljebagge-matter-radiator-thermostat) on 2026-12-02 with limited stock. It is interesting because the four Eurotronic valves currently have no batteries, and because of the [living room valve experience](../../18/living-shelly-valve/plan.md). Wait before using it:

- IKEA confirmed a fault that left radiators warm after heating was switched off. [Firmware 1.1.12 of 2026-12-21](https://smarthomeassistant.co.uk/articles/smart-heating/ikea-liljebagge-radiator-thermostat-uk) addresses it, and has no winter of evidence yet.
- It shows off and heat modes, target, current temperature, battery and temperature offset. We found no statement on valve opening, which our radiator health check uses, or on an external temperature sensor.

## Known trouble with battery devices

| Report | Finding |
| --- | --- |
| [Matter Server 1296](https://github.com/matter-js/matterjs-server/issues/1296), open when read | MYGGBETT reports arrive, but the replies do not reach the sensor after long idle. State stale for up to 30 minutes. Seen with Apple and eero border routers. Partly improved in 1.6.1 |
| [Matter Server 526](https://github.com/matter-js/matterjs-server/issues/526), closed | Sensors silent after minutes of idle. Fixed for several users by a longer connection tracking timeout on the host |
| [Home Assistant 4286](https://github.com/home-assistant/apps/issues/4286), closed without a fix there | MYGGSPRAY events missed with DIRIGERA as border router. Two users report it solved by DIRIGERA firmware 2.934.5 |
| [Home Assistant 4677](https://github.com/home-assistant/apps/issues/4677), closed without a fix | TIMMERFLOTTE commissioning fails with server 9.x of Home Assistant for some users |
| [Forum thread](https://community.home-assistant.io/t/ikea-bilresa-and-timmerflotte-thread-commissioning-problems/962416) | Commissioning failed because IPv6 was off, or because of the radio stick |

Users with one OpenThread border router and a good stick also [report stable operation](https://github.com/home-assistant/core/issues/158954?timeline_page=1) and [updates in under a second](https://community.home-assistant.io/t/myggbett-door-window-sensor/988122). This suggests one border router, placed well, and no mix of brands. It is a pattern in reports, not a proven cause.

Not read, because the fetch service was limited: [Matter Server 1411](https://github.com/matter-js/matterjs-server/issues/1411) on more urgent window reports, and the [Zigbee2MQTT discussion on Matter](https://github.com/Koenkk/zigbee2mqtt/discussions/21368). No Matter controller in Zigbee2MQTT was found in the searches. The known plugins go the other way, from Zigbee2MQTT to Matter.

## Matter Server

[matterjs-server](https://github.com/matter-js/matterjs-server/blob/main/README.md) replaces the Python Matter Server and is what Home Assistant's own add-on uses. Version 1.6.2 was current on npm on 2026-12-28. It needs Node.js 22.13 or newer.

Read from its published packages:

- `commission_with_code` takes the code from the device and `set_thread_dataset` the Thread credentials. Commissioning a new device needs Bluetooth near it, by a local adapter or a Bluetooth proxy.
- `start_listening` returns all nodes with their attributes, then sends `attribute_updated` as `[node, "endpoint/cluster/attribute", value]` and `node_event` for buttons.
- `attribute_updated` carries no time and is raised from changes in the server's state. A steady value therefore produces no message, and availability is the sign of life, not the age of a value.
- A contact also sends a `StateChange` event with the time of the device, if it supports that. In the test with a simulated device, a quick open and close showed only there.
- `node_event` carries a time and an event number, so a button press can be checked for duplicates.
- Availability follows the connection state without a grace period since 1.5.0.
- It also gives Thread topology, usable later in the Health view.

[Network requirements](https://github.com/matter-js/matterjs-server/blob/main/docs/os_requirements.md): one network without VLANs between the parts, IPv6, processed router advertisements, host networking in Docker.

## Who implements a Matter controller

| Language | Project | State | For us |
| --- | --- | --- | --- |
| C++ | [connectedhomeip](https://github.com/project-chip/connectedhomeip) | The official SDK of the standard. Has a command line controller, `chip-tool`, and no home server | Source of the dongle firmware, and a second opinion when pairing fails |
| Python | [python-matter-server](https://github.com/matter-js/python-matter-server) | Wrapped the C++ SDK for Home Assistant. Archived on 2026-06-23, final version 8.1.2 | Not for new work |
| Rust | [rs-matter](https://github.com/project-chip/rs-matter) | Official project too. Can be a controller, but states that its API is not stable | Worth another look later |
| Node.js | [matter.js](https://github.com/matter-js/matter.js) and [Matter Server](https://github.com/matter-js/matterjs-server) | Independent implementation. Its README says it is certified. Successor of the Python server in Home Assistant | Used |

Zigbee2MQTT: in the [issue about matter.js](https://github.com/Koenkk/zigbee2mqtt/issues/17167) its maintainer welcomed in 2023 a bridge that shows Zigbee devices to Matter. That is the opposite direction. No plan to control Matter devices was found.

## Radio

The Nordic nRF52840 dongle works as an OpenThread radio, [with a guide for a plain Linux setup](https://www.apalrd.net/posts/2025/ha_thread/). It was still attached to Silent on 2026-12-12. No endurance report was found. [A comparison of radios](https://smarthomescene.com/top-picks/best-thread-border-routers-for-home-assistant/) prefers USB sticks with an EFR32MG24 chip, such as ZBT-2, and advises against powered USB hubs.

The previous border router build was `b9e5b8047ba`. Build a current one instead of restoring it. The example dataset in `home-automation/matter/form.sh` contains a published network key and must not be used for the home.

## Field mapping

From the Matter specification as known, to be confirmed against the first attribute dump of each device.

| Cluster | Attribute | Field | Conversion |
| --- | --- | --- | --- |
| 0x0402 Temperature | MeasuredValue | `temperature` | ÷ 100 |
| 0x0405 Humidity | MeasuredValue | `humidity` | ÷ 100 |
| 0x0045 Boolean State | StateValue | `contact`, or `water_leak` by device type | true is closed, or leak |
| 0x0406 Occupancy | Occupancy | `occupancy` | bit 0 |
| 0x0400 Illuminance | MeasuredValue | `illuminance_lux` | 10^((value − 1) ÷ 10000) |
| 0x002F Power Source | BatPercentRemaining | `battery` | ÷ 2 |
| 0x002F Power Source | BatVoltage | `voltage` | mV |
| 0x003B Switch | events | `action` | `single`, `double`, `hold`, with the endpoint |
| 0x040D CO₂, 0x042A PM2.5 | MeasuredValue | `co2`, `pm25` | by the reported unit |
| 0x0006 On/Off | OnOff | `state` | `ON`, `OFF` |
| 0x0090, 0x0091 Power, Energy | ActivePower, CumulativeEnergyImported | `power`, `energy` | mW to W, mWh to kWh |

`contact` has the same meaning as in Zigbee2MQTT, true when closed. `occupancy` and `water_leak` are not in `influx_fields` of `devices.yaml` yet. Null means no reading and is not published.

## Where the services depend on Zigbee

Read in `home-automation` at `4b8f4d7`.

| Place | Finding |
| --- | --- |
| `home-api/state.py`, routes | `ambient_topic` can be any topic. Contacts are fixed to `{zigbee_base_topic}/{contact}` |
| `home-api/room_history.py` | Splits `ambient_topic` into Influx group and name, so `matter/<name>` works once the writer stores it |
| `home-api/battery_monitor.py` | MQTT is read only for the transports `zigbee` and `thread` |
| `home-api/battery_detection.py` | Queries only `r.group == "lzig"` |
| `home-api/device_health.py`, `zigbee_join.py` | Bound to the Zigbee2MQTT registry, network map and join window. Matter needs its own pairing flow, by code |
| `py/influx/config_silent.json` | Subscribes to `lzig/#`, `shellies/#`, `esphome/#` |
| `py/influx/telemetry_storage.py` | Reads `lzig/telemetry/observation` and writes the fixed group `lzig` |
| `py/heating/heat.py` | Uses the last part of a two-part topic, so `matter/<name>` works. Starts with every window assumed closed until a message arrives, which is why the state must be retained |
| `py/hue/hue.py` | Also matches the last part of a two-part topic |
| `js/pc_control/pc.js`, `py/bathroom/bathroom.py` | Compare the full `lzig/…` topic |
