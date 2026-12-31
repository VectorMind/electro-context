# Matter over Thread, integrated like Zigbee2MQTT

Opened 2026-12-29. The owner asked how Thread/Matter devices can join the home the way Zigbee devices do through Zigbee2MQTT, with IKEA's new battery sensors first. The analysis came from the repositories and public sources. The owner then decided the open points below. The bridge is written and works with a simulated device. Nothing is installed on Silent, and no real device has been tested. [Devices, software and code findings with sources](research.md).

## Recommendation

Run the Open Home Foundation Matter Server, `matter-server` on npm, behind an OpenThread border router. One small [bridge of our own](https://github.com/HomeSmartMesh/home-automation/tree/main/matter/bridge) turns its WebSocket events into MQTT messages shaped like Zigbee2MQTT's. Prove it with our own nRF52840 dongles first, then on temperature sensors. **Keep the window contacts that control the heating on Zigbee** until the IKEA contact has passed the test below.

![Matter devices reach an OpenThread border router over Thread. The Matter Server commissions them and passes attribute changes and events to our bridge, which publishes MQTT topics to Mosquitto on Silent. Zigbee2MQTT stays unchanged beside it. The Home API, Influx writer, Heat Cut and Hue service read from the broker.](matter-data-flow.svg)

| Zigbee today | Matter counterpart | Who writes it |
| --- | --- | --- |
| Sonoff coordinator | Thread radio and OpenThread Border Router | Existing software |
| zigbee-herdsman: joining, encryption, device database | Matter Server: commissioning, subscriptions, firmware updates | Existing software |
| zigbee-herdsman-converters: a definition per model | Matter's standard clusters: one mapping per cluster, not per model | Our bridge |
| Zigbee2MQTT topics and `telemetry_observer.js` | `matter/…` topics | Our bridge |
| Zigbee2MQTT frontend | Matter Server dashboard on port 5580 | Existing software |

The bridge stays small because Matter defines the units and the meaning of each cluster. It does not depend on Home Assistant.

Everything up to MQTT is Node.js. The server and its client library are pinned npm dependencies of the bridge, and run as two processes, so a restart of the bridge does not cut the connections to sleeping sensors.

### Independent of the device

Rule of the owner, 2026-12-30: the server side must not know whether a device was bought or built. The bridge and the services decide by Matter clusters and by what a device says about itself, never by vendor, model or our own firmware. IKEA devices and our dongles are only test cases. Accepting test certificates is a setting of the Matter Server for pairing any uncertified device.

## Why not something ready-made

| Option | Assessment |
| --- | --- |
| Existing `matter2mqtt` projects | Two were read. [webfrank](https://github.com/webfrank/matter2mqtt) covers all clusters but publishes one topic per numeric attribute, and had 5 commits and no users visible. [kaiplaketti](https://github.com/kaiplaketti/matter2mqtt) handles only on/off devices and power meters. Useful as references |
| MQTT feed inside matter.js | `MqttServer` in `@matter/node` publishes the attributes of all paired devices. Its source calls it read-only and lists events as a to-do, so buttons are missing. One topic per raw attribute, and it needs an MQTT 5 broker |
| Another language | See [who implements a Matter controller](research.md#who-implements-a-matter-controller) |
| Home Assistant between Matter and MQTT | Uses the same Matter Server and adds a second home system to maintain. A fallback for diagnosis |
| IKEA DIRIGERA hub as the bridge | Makes pairing and firmware updates easy, but adds a second hub, and reports of stalled sensors with it as border router exist. No MQTT |
| Zigbee mode of IKEA bulbs and remotes | KAJPLATS bulbs have Zigbee as well, and BILRESA has an undocumented Zigbee mode. Worth one try with Zigbee2MQTT before using Matter for them. The new sensors are Matter only |

## MQTT contract

The base topic is `matter`. It is not `lzig`, because Zigbee2MQTT owns the registry there and the Home API treats every device in it as Zigbee.

| Topic | Retained | Content |
| --- | --- | --- |
| `matter/<friendly name>` | yes | Merged state with Zigbee2MQTT's field names: `temperature`, `humidity`, `contact`, `occupancy`, `battery` |
| `matter/<friendly name>/availability` | yes | `online` or `offline` |
| `matter/<friendly name>/set` | no | Commands for plugs and valves |
| `matter/telemetry/observation` | no | Only the fields that just arrived, in the packet format of `telemetry_observer.js`, with `id` instead of `ieee` |
| `matter/bridge/state`, `matter/bridge/devices` | yes | Bridge and server state, and the registry with model, firmware and availability |
| `matter/bridge/event` | no | Joined, left, command failed |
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
| Home API batteries | Accept the transport `matter`. Take the cells from `matter/bridge/devices`, where each device states them, not from a profile per model. Automatic detection of battery changes reads only the group `lzig` | Small |
| Home API Health and the monitor | Both know only the Zigbee registry. Until they read `matter/bridge/devices`, a silent Matter sensor would only be noticed by its battery entry, after 7 days | Medium |
| Heat Cut | Topics and apertures are configuration. It has no rule for a stale contact | Configuration, plus a safety rule |
| Home API window state | The contact topic is built from `zigbee_base_topic` in `home-api/state.py`. It needs a topic per contact | Small |
| Hue service, PC control, bathroom | Buttons are matched by name or full topic, and need the bridge to publish the expected `action` words | Per button |

## Names and rooms

The bridge keeps the names in `devices.json` and renames over MQTT. The label that the Matter Server page can set is not used by the bridge. Matter readings carry the permanent device ID in Influx from the first day, beside the name, so that a rename does not split the history.

Rooms, replaced sensors and joined history cover all devices and have [their own plan](../../31/rooms-and-history/plan.md), which the owner parked on 2026-12-31.

## Managing the devices in a browser

Proposed on 2026-12-31, not decided and not built. Checked with Matter Server 1.6.2 and five simulated devices.

![Three phone screenshots of the Matter Server page as it is today: the list of nodes, one node with its actions and endpoints, and the pairing dialog.](server-page-today.png)

The server's page covers pairing, removal, firmware, sharing, raw values and the network map. It is made for debugging. It does not know our MQTT names, topics, readable values or last seen.

| Way to join both | Checked | Upkeep |
| --- | --- | --- |
| Link from our page to the device on the server's page | Works, each device has an address such as `#node/3` | Almost none |
| Embed the unchanged page through a proxy, under one address | Works, including its WebSocket and our color. Needs the server's option `--production-mode` | Small. A look after each server update |
| Our own page calls the server's API | The bridge does this already for pairing, renaming, removal and interview | Small, the API is versioned |
| Change or fork the server's page | Possible, Apache 2.0 licence. It has no plugins | High. There were eight releases between 2026-10-21 and 2026-12-17 |

![Mockup of the unified page on a phone: our device list, our page for one device, and the expert view with the server's own page inside.](unified-page-mockup.png)

**Recommendation:** one page, served by the bridge as Zigbee2MQTT serves its own. Everyday tasks are ours and use the API. Expert tasks and the network map are the embedded server page. No fork.

- **One name.** Matter devices can store a label. The bridge should take it as the friendly name and write it when a device is renamed, so a name set on either page counts on both. The label is limited to 32 bytes, and a device may not support it.
- **Access.** The proxy passes on full control without a sign-in, so the page listens on Silent's localhost only and is reached over SSH, like the server's page today.
- **Without a page of our own,** the label alone already gives one name everywhere. That is the smallest first step.
- Found on the way: the bridge lists cluster 101, Groupcast, as not translated. It is a utility cluster and should be left out.

## Risks that shape the plan

1. **Late contact reports.** An [open issue](https://github.com/matter-js/matterjs-server/issues/1296) describes MYGGBETT contacts whose state stays stale for up to 30 minutes after a long idle time, on firmware 1.1.4 and 1.1.6. The last report we could read, of 2026-11-27, says it persisted with server 1.6.1. That setup used Apple border routers, so it may not happen here. In Heat Cut, a missed opening heats an open room, and a missed closing leaves the room cold.
2. **The host network.** Sleepy devices also go quiet when a firewall forgets their connection. The Matter Server documentation asks for IPv6, router advertisements, no NAT or VLAN between the parts, and `nf_conntrack_udp_timeout_stream` of at least 1800 s where connection tracking is active.
3. **Our own Thread history.** Thread was [retired on 2026-12-12](../../12/thread-dormancy/plan.md): commissioning over the command line was unreliable and the Nordic dongle sometimes needed a physical reconnect. Matter replaces that commissioning. The dongle risk remains.
4. **Range.** IKEA's battery sensors and bulbs do not extend the Thread network. Of the IKEA range checked, only the GRILLPLATS plug is a Thread router.
5. **Batteries.** Owners report anything from a few months to more than a year. Our Zigbee contacts are the standard to beat.

## Our own test devices

The owner has many nRF52840 USB dongles. They take three roles: the Thread radio of the border router, test devices, and possibly the Bluetooth adapter if Silent has none.

The test firmware behaves like a device from a shop. It must not make anything easier than a real one would:

- It is paired with a QR or manual code over Bluetooth. No Thread credentials, node ids or addresses are built in.
- It uses only standard device types and clusters, with vendor and product id, serial number and battery.
- As a contact or climate sensor it is a sleepy end device with poll intervals like the IKEA ones. As a plug it is a Thread router.
- It loses its pairing only by a factory reset with the button.
- The bridge has no special case for it.

Two differences remain and are accepted. It carries test certificates, which the server accepts only with `--enable-test-net-dcl`. Firmware updates over Thread need external flash, which the dongle does not have, so it is flashed over USB.

The official Matter SDK lists the dongle as a target for its [lighting example](https://github.com/project-chip/connectedhomeip/blob/master/examples/lighting-app/nrfconnect/README.md) (`west build -b nrf52840dongle/nrf52840 --sysbuild`). That is the first image to flash, unchanged, to prove the chain. Our sensor firmware follows.

## Steps

1. **Bridge without hardware.** Done on 2026-12-29, see the [evidence](implementation.md).
2. **Survey Silent, read only.** Network interface and its manager, IPv6, firewall and connection tracking, Bluetooth adapter, Node.js version, Zigbee channel, free ports 5580 and 8081, and the state of the old Thread files.
3. **Reopen Thread on Silent.** Flash one dongle with current radio firmware. Build a current OpenThread Border Router without NAT64, DNS64 and its web page. Restore only the Thread line of the [radio rules](https://github.com/HomeSmartMesh/home-automation/tree/main/matter/silent-otbr) with the serial number of that dongle. Form a **new** Thread network on a channel away from Zigbee and Wi-Fi. This needs `sudo`, so the exact commands, their effect and the way back are shown to the owner first.
4. **Start the Matter Server and the bridge** as user services.
5. **Dongles as devices.** The unchanged lighting example first, then a sleepy contact and climate sensor, then a second router for range.
6. **Connect the harmless consumers.** Influx writer, room climate, batteries, then Health and the monitor.
7. **Shop devices.** One each of TIMMERFLOTTE, MYGGBETT, BILRESA and GRILLPLATS when the owner buys them. Update their firmware first. Mount the MYGGBETT beside an existing Zigbee contact for two weeks and log both.
8. **Decide on contacts, buttons and valves** from the measurements. The [LILJEBAGGE](research.md#liljebagge-radiator-valve) valve is a separate step after that.

### Keeping Zigbee undisturbed

Zigbee2MQTT and the Thread router share nothing but the USB bus, the 2.4 GHz band and the broker. The radios have separate names by serial number, and the topics have separate roots. What still needs care:

- The border router changes the IPv6 routing of Silent and may add firewall rules. The previous installation did both. Record the state before and after.
- The Thread channel must not overlap the Zigbee channel. Compare Zigbee link quality before and after for a day.
- Zigbee2MQTT is not restarted by any step.

## Decisions

| Decision | Result |
| --- | --- |
| Bought or built devices | The server side treats them alike. Owner, 2026-12-30 |
| Where the router, server and bridge run | On Silent, in parallel to Zigbee2MQTT. Owner, 2026-12-29. The first proposal was a separate computer |
| Radio and first devices | The nRF52840 dongles the owner has. Shop devices later. Owner, 2026-12-29 |
| Language | Node.js up to MQTT. Owner, 2026-12-29 |
| Bridge and server in one process or two | Two, with pinned npm packages. Can be changed later |

The Matter Server's WebSocket gives full control of the devices. We found no sign-in for it in its options, so it listens on localhost only.

## Exit checks

| Check | Status |
| --- | --- |
| Bridge tests pass against a simulated device | Passed 2026-12-29 |
| A dongle with the unchanged SDK example is paired by code and switches from MQTT | Open |
| A sleepy dongle sensor reports for a week without a gap in availability | Open |
| Zigbee link quality and message counts are unchanged a day after Thread starts | Open |
| All shop devices commissioned without the IKEA app or hub, and again after a factory reset | Open |
| Devices return by themselves after a restart of the router, the server and the dongle | Open |
| MYGGBETT: every opening of two weeks arrives, within 10 s, including after more than 30 minutes idle | Open |
| TIMMERFLOTTE history appears in the Home App beside the Zigbee reference | Open |
| A device without battery is reported by the monitor | Open |
| Battery trend recorded for at least three months | Open |
| Decision recorded for contacts, buttons and valves | Open |

[Implementation evidence](implementation.md)
