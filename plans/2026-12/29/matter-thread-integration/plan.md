# Matter over Thread, integrated like Zigbee2MQTT

Opened 2026-12-29. The owner asked how Thread/Matter devices can join the home the way Zigbee devices do through Zigbee2MQTT, with IKEA's new battery sensors first. This is an analysis from the repositories and public sources. Nothing was installed or measured, and no IKEA device has been tested here. [Devices, software and code findings with sources](research.md).

## Recommendation

Run the Open Home Foundation Matter Server, `matter-server` on npm, behind an OpenThread border router. Write one small bridge of our own that turns its WebSocket events into MQTT messages shaped like Zigbee2MQTT's. Prove it on temperature sensors. **Keep the window contacts that control the heating on Zigbee** until the IKEA contact has passed the test below.

![Matter devices reach an OpenThread border router over Thread. The Matter Server commissions them and passes attribute changes and events to our bridge, which publishes MQTT topics to Mosquitto on Silent. Zigbee2MQTT stays unchanged beside it. The Home API, Influx writer, Heat Cut and Hue service read from the broker.](matter-data-flow.svg)

| Zigbee today | Matter counterpart | Who writes it |
| --- | --- | --- |
| Sonoff coordinator | Thread radio and OpenThread Border Router | Existing software |
| zigbee-herdsman: joining, encryption, device database | Matter Server: commissioning, subscriptions, firmware updates | Existing software |
| zigbee-herdsman-converters: a definition per model | Matter's standard clusters: one mapping per cluster, not per model | Our bridge |
| Zigbee2MQTT topics and `telemetry_observer.js` | `matter/…` topics | Our bridge |
| Zigbee2MQTT frontend | Matter Server dashboard on port 5580 | Existing software |

The bridge stays small because Matter defines the units and the meaning of each cluster. It must not depend on Home Assistant.

## Why not something ready-made

| Option | Assessment |
| --- | --- |
| Existing `matter2mqtt` projects | Two were read. [webfrank](https://github.com/webfrank/matter2mqtt) covers all clusters but publishes one topic per numeric attribute, and had 5 commits and no users visible. [kaiplaketti](https://github.com/kaiplaketti/matter2mqtt) handles only on/off devices and power meters. Useful as references |
| Home Assistant between Matter and MQTT | Uses the same Matter Server and adds a second home system to maintain. A fallback for diagnosis |
| IKEA DIRIGERA hub as the bridge | Makes pairing and firmware updates easy, but adds a second hub, and reports of stalled sensors with it as border router exist. No MQTT |
| Zigbee mode of IKEA bulbs and remotes | KAJPLATS bulbs have Zigbee as well, and BILRESA has an undocumented Zigbee mode. Worth one try with Zigbee2MQTT before using Matter for them. The new sensors are Matter only |

## MQTT contract, as a proposal

The base topic is `matter`. It is not `lzig`, because Zigbee2MQTT owns the registry there and the Home API treats every device in it as Zigbee.

| Topic | Retained | Content |
| --- | --- | --- |
| `matter/<friendly name>` | yes | Merged state with Zigbee2MQTT's field names: `temperature`, `humidity`, `contact`, `occupancy`, `battery` |
| `matter/<friendly name>/set` | no | Commands, later, for plugs and valves |
| `matter/telemetry/observation` | no | Only the fields that just arrived, in the packet format of `telemetry_observer.js` |
| `matter/bridge/state`, `matter/bridge/devices` | yes | Bridge and server state, and the registry with model, firmware and availability |
| `matter/bridge/event` | no | Joined, left, available, unavailable |
| `matter/bridge/request/…`, `…/response/…` | no | Commission, remove, rename, interview, each with a `transaction` |

Rules carried over from the [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee-data-flow.md#rules-for-new-consumers):

- A value read from the server's cache at start goes only into the merged state, never into an observation.
- The bridge marks a device unavailable when the server does. An old contact value must not look current.
- A device is identified by its serial or unique ID and keeps its friendly name when it is commissioned again. The Matter node ID changes then.
- Button gestures are published once and never retained.

## What changes in the existing services

| Service | Change | Size |
| --- | --- | --- |
| Home API, room temperature and humidity | Set `ambient_topic` to `matter/<name>` | Configuration |
| Influx writer | Subscribe to `matter/#` and add a route. Without the route, `construct_generic` would name the measurement after the topic. Tag the group `matter`, which room history already derives from the topic | Small |
| Home API batteries | Accept the transport `matter` and add IKEA cell profiles. Automatic detection of battery changes reads only the group `lzig` | Small |
| Home API Health and the monitor | Both know only the Zigbee registry. Until they read `matter/bridge/devices`, a silent Matter sensor would only be noticed by its battery entry, after 7 days | Medium |
| Heat Cut | Topics and apertures are configuration. It has no rule for a stale contact | Configuration, plus a safety rule |
| Home API window state | The contact topic is built from `zigbee_base_topic` in `home-api/state.py`. It needs a topic per contact | Small |
| Hue service, PC control, bathroom | Buttons are matched by name or full topic, and need the bridge to publish the expected `action` words | Per button |

## Risks that shape the plan

1. **Late contact reports.** An [open issue](https://github.com/matter-js/matterjs-server/issues/1296) describes MYGGBETT contacts whose state stays stale for up to 30 minutes after a long idle time, on firmware 1.1.4 and 1.1.6. The last report we could read, of 2026-11-27, says it persisted with server 1.6.1. That setup used Apple border routers, so it may not happen here. In Heat Cut, a missed opening heats an open room, and a missed closing leaves the room cold.
2. **The host network.** Sleepy devices also go quiet when a firewall forgets their connection. The Matter Server documentation asks for IPv6, router advertisements, no NAT or VLAN between the parts, and `nf_conntrack_udp_timeout_stream` of at least 1800 s where connection tracking is active.
3. **Our own Thread history.** Thread was [retired on 2026-12-12](../../12/thread-dormancy/plan.md): commissioning over the command line was unreliable and the Nordic dongle sometimes needed a physical reconnect. Matter replaces that commissioning. The dongle risk remains.
4. **Range.** IKEA's battery sensors and bulbs do not extend the Thread network. Of the IKEA range checked, only the GRILLPLATS plug is a Thread router.
5. **Batteries.** Owners report anything from a few months to more than a year. Our Zigbee contacts are the standard to beat.

## Steps

1. **Bridge without hardware.** Write it in Node.js in `home-automation/matter/`, using the server's own client package, with tests against recorded or simulated messages.
2. **Test router.** Install a current border router with the Nordic dongle and current radio firmware, the Matter Server, and a Bluetooth adapter for commissioning. Start a new Thread dataset. The [SensorTag revival](../../26/thread-sensortag-revival/plan.md) needs the same router, so build it once.
3. **Four devices.** One TIMMERFLOTTE, one MYGGBETT, one BILRESA and one GRILLPLATS. Update their firmware first. Save each device's full attribute dump as a test fixture.
4. **Compare for two weeks.** Mount the MYGGBETT beside an existing Zigbee contact and the TIMMERFLOTTE beside an SNZB-02B. Log both.
5. **Connect the harmless consumers.** Influx writer, room climate, batteries, then Health and the monitor.
6. **Decide on contacts, buttons and valves** from the measurements. The [LILJEBAGGE](research.md#liljebagge-radiator-valve) valve is a separate step after that.

## Open decisions

| Decision | Options | Proposal |
| --- | --- | --- |
| Where the router, Matter Server and bridge run | A separate small Linux computer, or Silent | Separate for the trial. Only MQTT crosses to Silent, whose network settings and Zigbee stay untouched. It matches the proposal of the SensorTag plan |
| Radio | The Nordic nRF52840 dongle we own, or a new EFR32MG24 stick such as ZBT-2 | Start with the dongle. Buy a stick if it disconnects or commissioning fails |
| Bridge language | Node.js or Python | Node.js, because the server publishes a typed client package for it |

The Matter Server's WebSocket gives full control of the devices. We found no sign-in for it in its options, so bind it to localhost with `--listen-address` and keep the bridge on the same computer.

## Exit checks

| Check | Status |
| --- | --- |
| Bridge tests pass against recorded or simulated messages | Open |
| All four devices commissioned without the IKEA app or hub, and again after a factory reset | Open |
| Devices return by themselves after a restart of the router, the server and the dongle | Open |
| MYGGBETT: every opening of two weeks arrives, within 10 s, including after more than 30 minutes idle | Open |
| TIMMERFLOTTE history appears in the Home App beside the Zigbee reference | Open |
| A device without battery is reported by the monitor | Open |
| Battery trend recorded for at least three months | Open |
| Decision recorded for contacts, buttons and valves | Open |

[Implementation evidence](implementation.md)
