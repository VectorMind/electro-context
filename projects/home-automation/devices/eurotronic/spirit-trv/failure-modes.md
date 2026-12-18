# Eurotronic Spirit failure modes and recovery

This page lists the ways an Eurotronic Spirit Zigbee SPZB0001 head has failed in this house, how each one is recognised, and which recovery worked. Try automated recovery first and send a person to the valve only when the evidence rules it out. The heads run build `18181120` on Zigbee2MQTT 2.14.4. Valve mechanics and closing are covered in the [rogue-heating reference](rogue-heating.md). Capture practice follows the [Zigbee investigation workflow](../../../zigbee-investigations.md).

## Summary

| Failure | Signature | Automated recovery | Manual recovery |
| --- | --- | --- | --- |
| [Radio silent while the display works](#radio-silent-while-the-display-works) | Every field stops at once. Reads time out. The parent's frames to the valve go unacknowledged. The valve sends no frames, scans or rejoin requests. | None found. A read probe and a 180 s join window through the parent both failed. | Reseat the batteries. The head rejoins its old parent with its old address and resumes reporting without a join window. |
| [Reporting stopped while reachable](#reporting-stopped-while-reachable) | Tracked fields stop, but the device was heard recently or answers a read. | One directed `bridge/request/device/configure`, then wait for an unsolicited report. | Wake the head with local activity if configure cannot reach it. |
| [Valve stays open](#valve-stays-open) | Radiator stays hot while the head reports a low target or a closed valve. | Full-stroke force-close: position `255`, then `0`. | Keypad workaround: a much higher target for a few seconds, then a low one. |
| [Automatic mode rejected](#automatic-mode-rejected) | A write of `{"trv_mode": 2}` returns `INVALID_VALUE`. | None proven on the affected head. | Battery power-cycle. |

## Radio silent while the display works

**Observed:** Office heat (`0x00158d0001922d22`, short address `0x741b`), December 17, 2026.

| Time (CET) | Evidence |
| --- | --- |
| 13:29:55 | Last frame from the valve, an `errorStatus` report received at LQI 39. Earlier reports that afternoon arrived at LQI 39–48. |
| 13:30–18:09 | Nothing from the valve. No leave, rejoin request or device announce in the Zigbee2MQTT journal. |
| 16:34–16:39 | Directed reads of `trvMode` and `valvePosition` time out, including Zigbee2MQTT's retry. |
| 17:29 | A network map with routes lists the valve in no router's child table. On December 16 the LIFX socket listed it as a child at LQI 190. No router holds a route to `0x741b`. The LIFX socket stays reachable through the Poster socket and keeps two to four frames a minute with its other children. |
| 17:36–17:56 | Passive capture near the valve on channel 11: no frame with the valve's short or extended address. Three anonymous beacon requests at 17:37:05, 17:45:06 and 17:46:41 each drew beacons from about ten routers with end-device capacity and joining closed. No association or rejoin request followed. |
| 17:38:01 | Read probe of `local_temperature`. The coordinator delivers it to the LIFX socket. The socket sends 40 MAC frames to `0x741b` in 14 s and **receives no acknowledgement**. |
| 17:52:17–17:55:17 | Joining permitted through the LIFX socket for 180 s. No beacon request, association or rejoin request during the window. |
| 17:56–18:09 | Display shows a normal 18.0 °C. Pressing **+** lights the screen, a second **+** shows 18.5, **−** returns 18.0. The capture shows no frame from the valve. |
| 18:09:22 | After a battery reseat the valve sends its first frame, an NWK-layer frame encrypted with the network key, from `0x741b` to the LIFX socket. No beacon request precedes it. Zigbee2MQTT logs a device announce. |
| 18:10:38–18:10:55 | Startup reports, then the user presses Boost at `INS` and the head adapts. A report of 20 °C target appears briefly before 18 °C is restored. Reads of `trvMode` (`2`) and `valvePosition` (`0`) answer within 3 s. Health returns the device to **Registered**. |

**Interpretation:** the head's radio stopped while its display and keypad kept working. A radio-layer acknowledgement is automatic, so 40 unacknowledged frames mean the radio was not receiving. A head that is alive polls its parent every 6 s ([rogue-heating reference](rogue-heating.md#measured-device-behaviour)). A head that had lost its parent would scan and send rejoin requests. Neither happened. The parent had already dropped it from its child table. After power-up the head rejoined the same parent with the same short address without joining being permitted. The cause of the hang is unknown. Battery level was reported as 95% at 11:52, and the battery percentage comes from the head itself.

**Detection:** treat a head as **not responding** when every field and `last_seen` are older than the attention limit and a directed read times out. Do not label this "Field not updating" or offer **Reconfigure reporting**, which cannot reach the head. A normal display is no evidence that the radio works.

**Recovery:**

1. Send one directed read. If it answers, the head is reachable: go to [Reporting stopped while reachable](#reporting-stopped-while-reachable).
2. Look at the display. If it is blank or dim, replace the batteries.
3. Remove both AA cells for about 10 s and reinsert them. Keep joining closed. If the head shows `INS`, press Boost to start adaptation.
4. Confirm the device announce, a read response and an unsolicited report of a tracked field at the next reporting interval.

Keypad presses did not restore the radio. Opening joining near the head did not help while its radio was silent.

**Open questions:**

- Whether the saved reporting rules survived the power-cycle. The post-boot reports at 18:10 do not prove it. Check that `local_temperature` and `pi_heating_demand` report again by about 19:15 without a configure.
- What hangs the radio, and how often it happens on each head. Compare the drop-outs in Health history across all five valves.
- Whether the 20 °C target report at boot is a stored default or a transient value.

**Evidence:** sniffer captures `/home/wass/capture/20261217T163629Z-office-heat-silent-ch11.pcap` and `/home/wass/capture/20261217T165607Z-office-heat-manual-ch11.pcap` on the sniffer Pi, not yet archived to Drive. Network maps from December 16 17:53:28 and December 17 17:29:46 are in the Zigbee2MQTT logs on Silent under `live-data/log/`.

## Reporting stopped while reachable

**Observed:** Living heat, before December 10, 2026, recorded in the backend repository's [Zigbee2MQTT troubleshooting notes](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee2mqtt/troubleshooting.md). The head accepted commands while its reports stopped, with intermittent timeouts and announces.

**Detection:** a tracked field is past its attention limit while the device was heard in the last 15 minutes or answers a directed read. Health shows **Reporting stopped**.

**Recovery:** one directed `bridge/request/device/configure` while the head is reachable, then wait for an unsolicited report of each stalled field. Zigbee2MQTT skips configuration for a device it already marks as configured, so an explicit request is needed. See [recovery by symptom](../../../../../plans/2026-12/10/heating-panel-and-recovery/recovery.md#recovery-by-symptom). The incident did not isolate whether the configure or the renewed contact restored reporting.

## Valve stays open

The head reports a low target or a closed valve while the radiator stays hot. A direct close from a small opening is accepted and reads back as `0` without the motor moving. Detection, the full-stroke force-close and its evidence are in the [rogue-heating reference](rogue-heating.md).

## Automatic mode rejected

On December 16 Bedroom heat rejected three writes of automatic mode with `INVALID_VALUE`. Only a battery power-cycle restored it. Office and Living accepted the same write. See the [rogue-heating reference](rogue-heating.md#measured-device-behaviour).
