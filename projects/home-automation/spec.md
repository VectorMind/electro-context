# Home automation integration scope

This project indexes the home automation system across its Android, web, server, and device owners. Start with the [system overview](README.md).

The [battery inventory](battery-inventory.md) records device types, fixed cell formats and counts. Home Automation owns durable battery replacement events and reusable presets in the Home API SQLite database. InfluxDB supplies telemetry for replacement detection. Home Console displays replacement age and provenance independently of device contact and battery reading ages. High-confidence detections may create estimated replacements. User records and confirmations take precedence for the same change. The [battery change history and freshness packet](../../plans/2026-12/12/battery-change-history/plan.md) tracks implementation and verification.

The [Home Console product spec](https://github.com/HomeSmartMesh/home-console/blob/main/specification/spec.md) owns client behavior and shared interface expectations. The [Home Automation API](https://github.com/HomeSmartMesh/home-automation/tree/main/home-api) owns observation provenance, server state, and command confirmation. The browser page [Astro Home Control](https://github.com/MicroWebStacks/astro-home-control) was retired on 2027-01-01. Web pages of the home become part of Home Automation.

The [heating panel and thermostat recovery packet](../../plans/2026-12/10/heating-panel-and-recovery/plan.md) tracks the integration work and links the owner handoff.

## Zigbee2MQTT runtime on Silent

Silent runs Zigbee2MQTT 2.14.4 on Node 24.24.0 with the existing Z-Stack coordinator and `lzig` MQTT topics. The running release keeps its data under `~/.local/share/zigbee2mqtt-staging/2.14.4/live-data`. The Home API reads the battery state cache from that directory. The three local extensions load from files in the release data directory. MQTT-based changes to executable extension files are disabled on Silent's shared broker. [Migration and rollback record](../../plans/2026-12/13/zigbee2mqtt-migration/implementation.md)

The [Zigbee reporting inventory](zigbee-reporting-inventory.md) records converter defaults, saved endpoint rules, and measured report gaps. The [reporting assessment packet](../../plans/2026-12/13/zigbee-reporting/plan.md) tracks endpoint verification and ongoing monitoring.

The [Zigbee investigation workflow](zigbee-investigations.md) defines how to correlate radio captures with coordinator logs and verify reporting or join outcomes. Resolve hosts from the workspace map and confirm the active runtime and channel at the start of each investigation.

Home API samples service CPU and memory and serves them in a read-only Services feed with rolling 24-hour averages, journal restart reasons, and fixed local HTTP checks. Home Console uses one table with Now and 24 h avg columns and details on the service row. [Services verification](../../plans/2026-12/13/home-service-diagnostics/implementation.md)

## Office PC button

A single press on `lzig/pc button` is an ON-only request for the Office PC socket. If the socket is already on, pressing the button leaves the relay on. No gesture on this button may publish OFF. Silent's Home Automation service `pc_power.service` owns this behavior. The [incident and handoff](../../plans/2026-12/16/pc-button/plan.md) track the deployed fix and the remaining physical checks.

Automatic OFF requires a confirmed ON session, 120 seconds of startup grace, and then at least seven minutes of continuous observed power below 10 W. Count only fresh readings from actual socket frames. A gap over 90 seconds breaks the idle observation. OFF, a new ON session, or a button ON request clears prior idle observations. Sleep and shutdown can both read 0 W, so the socket alone cannot identify the PC's OS state.

## Window contacts and emergency setback

Silent records Zigbee window and door `contact` as a Boolean InfluxDB field under `mqtt` → `network`, tagged by device `name`. `true` means closed and `false` means open. The field records the contact state in live reports, so repeated values can appear.

Home uses one indicator for each monitored room's outside apertures. Living room includes the balcony door and both balcony windows. Office, Bedroom, and Kitchen use their heat-cut window contacts. The Balcony climate lane and the Hallway entrance door are outside this display. The Home API reports the current contact readings in `roomApertures`. The [Home aperture indicators packet](../../plans/2026-12/12/home-apertures/plan.md) records verification and rollout status.

**Window detection from temperature is parked and turned off since 2026-12-18.** The contacts are the only window signal, and heating pauses only on them. The trial rule was a fall of 1.0 °C within 10 minutes on the window-side sensor. From December 13 to 18 it had no false alarms in Bedroom and Office, but it missed 2 of 4 Office openings, which cooled slowly. In Living Room it missed 8 of 9 openings and gave 13 false alarms, because that sensor reports in 1 °C steps and the openings were at the balcony door. A future model needs to handle slow cooling, small indoor-outdoor differences, radiator heat and coarse or sparse sensors, and be tested on more openings. The rule stays in Home Automation's `home-api/window_drops.py` without any configured room. [Replay results](../../plans/2026-12/12/window-heating-protection/implementation.md#2026-12-18--calibration-and-warning-only-detector)

An automatic emergency heating setback is not built. It depends on reliable detection. If it is taken up again, it will use a validated window-side temperature drop and a fresh outdoor reading. Its target is the outdoor-equivalent temperature with a minimum of 5 °C. The thermostat stays in a heating-capable mode and keeps the reduced target on window closure. Monitoring will expose a warning with the observed drop and command result. The [window protection packet](../../plans/2026-12/12/window-heating-protection/plan.md) records the calibration and what was left out.

## Home room history

The expanded Home panel shares a rolling 24-hour time axis across room humidity, temperature, heating demand and contact lanes. The Home API reads thermostat demand from `heating_observation.pi_heating_demand` for the room's configured valve and includes genuine reports and read responses. Each observation covers at most 61 minutes, with unknown time shown between readings or before collection began. Heating demand is the valve's reported percentage. [Room history contract and verification](../../plans/2026-12/13/home-history-phone/implementation.md)

## Unexpected radiator heat

Health lists a heater for attention when fresh, sustained radiator temperature and thermostat readings indicate unwanted heat after allowing for normal cooldown. The expanded row and Heat Info offer the same confirmed, user-initiated force-close action for supported Eurotronic Spirit valves. The app shows verified command state and observed cooling separately. Detection is read-only. [Health handoff and validation](../../plans/2026-12/10/heating-panel-and-recovery/heating-health-handoff.md)

Spirit heads can leave the valve slightly open in automatic mode. A direct close sent alone can be accepted and read back as 0 without the motor moving. A force-close drives the valve to 255 and then to 0, and treats a fresh demand report of 0 as the sign that the motor moved. Radiator cooling remains the proof that the water stopped. The head's own temperature and the merged MQTT window flag are unreliable. A force-close leaves the head in direct mode at position 0 until a restore path proven for that head is used. The [Eurotronic rogue-heating reference](devices/eurotronic/spirit-trv/rogue-heating.md) lists the measured behaviour and requirements. The [Eurotronic failure modes](devices/eurotronic/spirit-trv/failure-modes.md) list each observed failure with its signature, detection and the recovery that worked.

## Rooms home panel

Home Console opens Home first and shows the seven configured climate locations. The Home API exposes one ambient temperature and relative-humidity observation per room. Hallway uses `lzig/weather squared display`. Balcony uses `lzig/balcony weather`. The outdoor strip uses Open-Meteo for weather and the U.S. Naval Observatory for daily civil twilight and lunar illumination at the configured town centre. The weather icon stays separate from the daylight, twilight and moon indicators. The two quick actions reuse the existing heating and lighting commands. The [Rooms packet](../../plans/2026-12/12/rooms-home-panel/plan.md) records verification and rollout status.

## Bathroom weather and Thread dormancy

The Bathroom Heat card reads ambient temperature and relative humidity from `lzig/bathroom weather`. The SONOFF SNZB-02B is registered as `0xa4c1382264e4ffff`. The bathroom fan uses humidity from the same feed. The valve continues to report its own temperature and target independently. Silent's Zigbee coordinator uses the serial-matched `/dev/silent-zigbee` alias.

Thread is dormant. Remove both Thingy:53 devices and all four custom SensorTags from active inventories and retire the UDP-to-MQTT bridge and OpenThread Border Router on Silent. The weather sensor selection prioritizes replaceable rechargeable cylindrical cells and dependable reporting. The custom Thread tags fell short of the expected battery life. Plugging in the larger units warmed the sensors, new devices required unreliable CLI commissioning, and the Nordic USB co-processor sometimes needed a physical reconnect. Zigbee already covers the room measurements.

Reactivation is opt-in. Use the [prior radio and recovery record](../../plans/2026-12/10/silent-thread-radio/implementation.md) and the [pinned pre-retirement device map](https://github.com/HomeSmartMesh/home-automation/blob/8c834c7/devices.yaml) to identify the Nordic radio and the six former nodes. Keep the saved Thread dataset in the private host backup and restore it only when rejoining the old network is intentional. Reinstall OTBR and its Thread-only radio rule and units, restore only the desired node aliases and bridge subscriptions, and confirm fresh MQTT readings through a USB reconnect and a server restart. Leave the Bathroom Zigbee feed selected unless a later cutover explicitly changes it. Verify commissioning and measure battery life and unplugged temperature accuracy before putting a Thread sensor back into room service. The [retirement packet](../../plans/2026-12/12/thread-dormancy/plan.md) tracks deployment evidence.

The [socket inventory](socket-inventory.md) records each room's Zigbee and Shelly Wi-Fi meters, hardware identifiers, and dated reporting checks. The [Sockets panel packet](../../plans/2026-12/11/sockets-panel/plan.md) tracks the Android layout. The [socket statistics packet](../../plans/2026-12/10/socket-power-stats/plan.md) tracks API and Android work on history metrics.

The [compact Sockets and relay controls packet](../../plans/2026-12/11/socket-controls-and-history/plan.md) tracks the confirmed relay command interface, meter allowlist, and selectable history periods.
