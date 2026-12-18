# Behaviour

Measured on 2026-12-18 with a packet capture and the Zigbee2MQTT log.

| What | Value |
| --- | --- |
| Poll interval while asleep | 20.14 s |
| Poll interval after it receives something | about 1 s, for a short while |
| Time the coordinator holds a frame for it | about 3 s, then `Data confirm error` |
| Chance that a single command arrives | about 15% |
| Longest interval between reports of target, demand, temperature and mode | 3600 s |

Zigbee2MQTT's converter stores a lost write in `device.zh.meta.shelly_trv_heating_setpoints_v4`, but only resends it after the valve sends a report by itself. A read response does not trigger it. Without help, one command took more than four minutes.

[`shelly_valve_delivery.js`](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee2mqtt/shelly_valve_delivery.js) repeats the command every 3 s, so a frame is nearly always waiting when the valve polls.

| Command, published once | Valve confirmed after |
| --- | --- |
| Target through the Home API | 5 to 12 s |
| Target through the web page | 14 to 17 s |
| Off, sent directly over MQTT | 19 s, already fully closed |
| Heat, sent directly over MQTT | 10 s, reopened about 52 s later |
| Window opened, through Heat Cut | off after 12 s |
| Window closed, through Heat Cut | heat after 3 s |

Expect up to about 20 s. The 3 s case is the valve still being awake.
