# Control

| Purpose | Zigbee2MQTT property | Notes |
| --- | --- | --- |
| Target | `occupied_heating_setpoint` | The Eurotronic valves use `current_heating_setpoint` |
| Mode | `system_mode`: `off`, `heat`, `auto` | Normal operation is `heat`. The Eurotronic valves use `auto` |
| Valve opening | `pi_heating_demand` | Raw value is already 0 to 100%. The Eurotronic raw value is 0 to 255 |
| Thermometer | `local_temperature` | Sits at the radiator. Use the room sensor for room temperature |

Publish to `lzig/living trv/set` once. Read with `/get`. The extension repeats both until the valve answers, for at most 2 minutes, then logs a warning. A single red `Publish 'get' … TIMEOUT` error in Zigbee2MQTT is the first read missing the sleeping valve. It is harmless: the repeats are silent, and only the 2-minute warning means the valve did not answer.

## Window open

The valve has no window function that Zigbee can use. Its own feature needs a sensor paired to the valve.

Heat Cut sends `system_mode: off` when a contact opens and `system_mode: heat` when all contacts of the room are closed. Off closes the valve fully and also switches it to manual position 0. Heat undoes both. The target is kept while off, and can be changed while off.

## Display while off

The display goes dark in off mode. It blinks for 5 s when the valve switches off or back to heat. To check it later:

- **App:** the Heating strip says "valve closed" once the valve itself has reported 0%. This is the valve's own report, not the command we sent.
- **Ring:** per Shelly, one short turn shows the current temperature. Keep it short. Shelly's firmware notes say the ring sets the valve opening by hand when the valve is disabled, and a fast turn means 100% or 0%. Not yet tried on our valve.
- **Identify:** wakes and blinks the display. See below.

## Blinking the display

Zigbee `identify` is the only display control the valve offers over Zigbee. It takes a number of seconds and nothing else: no text, pattern or brightness. Brightness and flip exist over Bluetooth only. Zigbee2MQTT lists `identify` with a fixed 3 s. To choose the time, publish to `lzig/living trv/set`:

```json
{"command":{"cluster":"genIdentify","command":"identify","payload":{"identifytime":10}}}
```

Tested on 2026-12-18 in normal and off mode. The display lights and blinks, showing something like `21d`. Our guess is the temperature with `d` for disabled. The valve keeps the requested time, and the owner found 60 s far too long.

The delivery extension now sends a 5 s blink each time the valve confirms `off` or `heat`, whoever sent the command. It follows the confirmation by about 1 s, so the blink means the valve obeyed. If the valve has gone back to sleep, the extension tries for 30 s and then drops the blink.

Sources: [Shelly Zigbee reference](https://shelly-api-docs.shelly.cloud/docs-ble/Devices/BLU_ZB/trv) · [Shelly firmware notes](https://shelly-api-docs.shelly.cloud/docs-ble/changelog_mg27)
