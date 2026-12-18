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

Heat Cut sends `system_mode: off` when a contact opens and `system_mode: heat` when all contacts of the room are closed. Off closes the valve fully and also switches it to manual position 0. Heat undoes both. The target is kept while off.
