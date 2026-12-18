# Control

| Purpose | Zigbee2MQTT property | Notes |
| --- | --- | --- |
| Target | `occupied_heating_setpoint` | The Eurotronic valves use `current_heating_setpoint` |
| Mode | `system_mode`: `off`, `heat`, `auto` | Normal operation is `heat`. The Eurotronic valves use `auto` |
| Valve opening | `pi_heating_demand` | Raw value is already 0 to 100%. The Eurotronic raw value is 0 to 255 |
| Thermometer | `local_temperature` | Sits at the radiator. Use the room sensor for room temperature |

Publish to `lzig/living trv/set` once. Read with `/get`. The extension repeats both until the valve answers, for at most 2 minutes, then logs a warning.

## Window open

The valve has no window function that Zigbee can use. Its own feature needs a sensor paired to the valve.

Heat Cut sends `system_mode: off` when a contact opens and `system_mode: heat` when all contacts of the room are closed. Off closes the valve fully and also switches it to manual position 0. Heat undoes both. The target is kept while off, and can be changed while off.

## Display while off

The display stays dark in off mode, and Zigbee2MQTT offers no setting to wake it. Three ways to check the valve:

- **App:** the Heating strip says "valve closed" once the valve itself has reported 0%. This is the valve's own report, not the command we sent.
- **Ring:** per Shelly, one short turn shows the current temperature. Keep it short. Shelly's firmware notes say the ring sets the valve opening by hand when the valve is disabled, and a fast turn means 100% or 0%. Not yet tried on our valve.
- **Identify:** wakes and blinks the display. See below.

## Blinking the display

Zigbee `identify` is the only display control the valve offers over Zigbee. It takes a number of seconds and nothing else: no text, pattern or brightness. Brightness and flip exist over Bluetooth only. Zigbee2MQTT lists `identify` with a fixed 3 s. To choose the time, publish to `lzig/living trv/set`:

```json
{"command":{"cluster":"genIdentify","command":"identify","payload":{"identifytime":10}}}
```

Tested on 2026-12-18 in normal and off mode. The valve acknowledged every command, after 4 to 9 s for the first of each series. In normal mode the owner saw two short blinks and a reading of about 21. After one 60 s command the valve's own timer read 55, 51, 48 and 45 s, so it keeps the requested time. Whether the display blinks for all of it, and whether it lights in off mode, still needs the owner's observation.

Sources: [Shelly Zigbee reference](https://shelly-api-docs.shelly.cloud/docs-ble/Devices/BLU_ZB/trv) · [Shelly firmware notes](https://shelly-api-docs.shelly.cloud/docs-ble/changelog_mg27)
