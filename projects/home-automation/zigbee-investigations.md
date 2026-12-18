# Zigbee investigations

Start with the [workspace map](project.yaml), [integration spec](spec.md), and [open plans](../../plans/open.md). The [reporting inventory](zigbee-reporting-inventory.md) has device identities, endpoint rules, and measured reporting gaps.

## Where to look

| Where | What is there |
| --- | --- |
| **Windows** | This checkout holds the integration spec, plans, and evidence references. The Home Automation checkout in `backend.path` owns the [Zigbee2MQTT tools, tests, and service docs](https://github.com/HomeSmartMesh/home-automation/tree/main/zigbee2mqtt). Resolve local paths and the private Drive home with the [host configuration](../../config/README.md). |
| **Silent** | `ssh silent` reaches the Home Automation integration checkout at `~/raspi` and the live `zigbee2mqtt.service`. The loopback broker publishes runtime version and channel in `lzig/bridge/info` and device details in `lzig/bridge/devices`. The recorded release uses `~/.local/share/zigbee2mqtt-staging/2.14.4/live-data` for `database.db`, `configuration.yaml`, and `log/`. Check the running release and the [deployment record](../../plans/2026-12/13/zigbee2mqtt-migration/implementation.md) when locating live state. |
| **Sniffer Pi** | `ssh sniffer` reaches the nRF52 dongle and TShark. The [workspace map](project.yaml) lists the capture directory, key file and variable, and extcap version. The verified setup used Nordic's `nrf802154_sniffer.py` v0.8.0 under `~/capture/.nrf802154-*`, with Python and pySerial. Find the dongle under `/dev/serial/by-id/`. The tested capture path is Nordic extcap → named pipe → TShark. Decode on the Pi with a temporary Wireshark profile and keep the key there. [Nordic extcap release](https://github.com/nordicsemi/nRF-Sniffer-for-802.15.4/releases/tag/v0.8.0) · [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html) |

## Quick start

[`tools/zigbee-sniff.sh`](tools/zigbee-sniff.sh) runs from this checkout and handles the dongle, the pipe and the key.

```bash
S=projects/home-automation/tools/zigbee-sniff.sh
bash $S capture living-trv 300        # run in background, act after CAPTURING appears
bash $S decode <file>.pcap 'zbee_zcl && zbee_nwk.src==0x9086'
bash $S decode <file>.pcap 'wpan.cmd==4 && wpan.src16==0x9086' frame.time_epoch   # sleepy device polls
ssh silent "mosquitto_sub -h localhost -t lzig/bridge/devices -C 1" | python -c "import json,sys; [print(hex(d['network_address']), d['ieee_address'], d['friendly_name']) for d in json.load(sys.stdin)]"
```

| To find | Filter or place |
| --- | --- |
| Commands and reports | `zbee_zcl`, with `zbee_nwk.src` or `zbee_nwk.dst` as the short address |
| Join and rejoin | `wpan.cmd==1 \|\| wpan.cmd==2 \|\| zbee_nwk.cmd.id==6 \|\| zbee_nwk.cmd.id==7` |
| Same events as the service saw them | Silent: `journalctl -u zigbee2mqtt -o cat`, `Received Zigbee message from '<name>'` |
| Frame never collected by a sleepy device | Same journal: `Data confirm error (<ieee>` |

Start with the journal. Capture only when the question is about what happened on air: polling, lost frames, joins or silence. Short addresses change after a rejoin. Only one capture can use the dongle. Place it near the device, because it hears that side of the link best.

When a command seems ignored, first measure the poll interval, then compare it with the time of the confirm error. The [Shelly valve](devices/shelly/trv/behaviour.md) is the worked example.

## Investigation loop

1. **Find the target and baseline.** Use the IEEE address as the stable identity. Get the live channel, current short address, relevant endpoint, and last actual inbound event from Silent. Pick the evidence that would answer the question.
2. **Capture and coordinate.** Start a bounded capture before a read, button press, or approved join or configuration change. Tell the operator when capture is live and record the action time. Use the [Zigbee2MQTT MQTT API](https://www.zigbee2mqtt.io/guide/usage/mqtt_topics_and_messages.html) for the applicable request and response topics.
3. **Correlate the trace with the service logs.** Identify the last confirmed step from the coordinator through the router to the device. A router MAC ACK confirms one hop. For reporting, look for the bind and configuration responses, read-back where supported, and subsequent unsolicited reports. For a rejoin, track the IEEE address through any short-address change.
4. **Leave a useful record.** Add the finding, frame numbers, and open questions to the relevant [dated plan](../../plans/README.md). Keep scratch files in the project cache. Store original captures in private project Drive with a checksum, or record the protected Pi path until archived.

The [Balcony weather investigation](../../plans/2026-12/13/zigbee-reporting/implementation.md#balcony-weather-2026-12-14) has worked examples of a successful rejoin and a bind timeout where the router ACKed the request and Zigbee2MQTT never sent Configure Reporting.

## Recovering a joined battery device

Use the IEEE address and verify the device's last real inbound message. Check the installed converter and a working peer for device-specific reporting requirements. For the MCCGQ11LM, peers send unsolicited contact events with zero configured reporting rows. Use a single targeted `bridge/request/device/interview` with joining closed to retry descriptor discovery without resetting the sensor. If a sleepy device misses the request, retry near a fresh device event or while the operator keeps the device awake. A parent MAC ACK only confirms delivery to the parent. [Zigbee2MQTT interview API](https://www.zigbee2mqtt.io/guide/usage/mqtt_topics_and_messages.html#zigbee2mqtt-bridge-request-device-interview) · [Sleepy end device polling](https://docs.silabs.com/zigbee/9.0.0/zigbee-concepts-network/end-devices)

Verify node and endpoint descriptor responses and an actual feature event. Zigbee2MQTT's LUMI fallback can mark an interview successful after a descriptor timeout. A persisted name and a success label alone leave contact delivery unverified. If a working peer sends the feature spontaneously, retry the feature test independently of the reinterview. [Balcony left reinterview evidence](../../plans/2026-12/15/balcony-window-contacts/implementation.md#2026-12-15--remote-balcony-left-reinterview)

## When the investigation needs a code change

Choose Windows or a staging checkout on Silent based on where the next test can run. Edit in one place at a time and transfer a diff over SSH or use commit/push/pull when a checkpoint is useful. Bring fixes from both stages into the final diff. Verify a live deployment separately from the checkout revision, and follow the [host operations rules](../../AGENTS.md#privileged-host-operations) if elevation is needed.
