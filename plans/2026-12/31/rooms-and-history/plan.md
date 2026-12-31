# Rooms, replaced sensors and joined history

Opened 2026-12-31 and parked by the owner the same day. Rooms belong to the top level, above Zigbee and Matter, and cover all devices of the home. The work on [Matter devices](../../29/matter-thread-integration/plan.md) goes on without them.

## Today

| Topic | State |
| --- | --- |
| Rooms | No single place. The Home API configuration names one climate sensor per room, plus the contacts and valves. The battery inventory has its own room field. The Influx writer guesses the room mostly from the device name |
| Zigbee2MQTT and the Matter bridge | Know names, not rooms |
| Replaced sensor | Room history asks Influx for the group and name of the current sensor. The same name on Zigbee continues the history. A new name, or a move from `lzig` to `matter`, hides the older data from the room. It stays in Influx |

Sources: `home-api/config.silent.json`, `home-api/room_history.py`, `home-api/battery-inventory.yaml` and `name_room` in `py/influx/influx_client.py`, all in home-automation.

## Proposal

1. **One room list in the Home API.** Each entry says which device served which room, in which role, from when to when. It holds the transport and the permanent device ID.
2. **Replace a sensor** by ending one entry and starting the next.
3. **History joined by room.** The Home API combines the periods of all sensors of a room and role. Influx data is never rewritten.
4. **The other places read the room list:** climate, batteries, radiators, window warnings and the room tag in Influx.

## Open when this is taken up

- Where rooms are edited: the Home App or a web page
- How the first list is filled from the existing configuration
- Dates of sensors that were replaced in the past
- Points that carry only a name, because most Zigbee history is stored by name

## Next action

None until the owner takes it up.
