# Integration

Code is in [Home Automation](https://github.com/HomeSmartMesh/home-automation) unless noted. Search for `SBTR-001AEU`, `BLU TRV` or `shelly` to find every special case.

| Part | What is different for this valve |
| --- | --- |
| `zigbee2mqtt/shelly_valve_delivery.js` | Repeats commands and reads |
| `zigbee2mqtt/office_valve_attributes.js` | Maps the device name to a room, scales demand 0 to 100 |
| `zigbee2mqtt/telemetry_observer.js` | Reports mode Off as `window_override` |
| `py/heating/config.json` | `"type": "shelly"` |
| `home-api/config.silent.json` | `"valve": "shelly"`, `command_timeout_seconds` 30, `fresh_seconds` 7200, `target_field` under `radiator_health_rooms` |
| `telemetry-policy.yaml` | Report intervals Health checks |
| `devices.yaml` | Name, `valves.shelly`, `functions.heat` |
| `home-api/battery-inventory.yaml` | Device row and battery profile |
| `astro-home-control` repo, `src/config/heat_devices.json` | `"setpoint"` names the target property |

The app gives up on a heating command after 38 s. The API may first wait 6 s for a fresh reading, so keep the valve's timeout at or below 30 s.

## Adding or replacing a valve

1. Pair it, name it, and run the calibration at the radiator.
2. Change every row above. `home-api/user/update-lighting.sh` carries only listed keys of the main `heating` room into the live config, so check the live values of other rooms.
3. Deploy the extensions first, then `deploy-telemetry.sh`, then `update-lighting.sh --refresh`, then restart `heat_cut`.
4. Clear the retained `lzig/valve-diagnostics/<room>/…` topics the old valve left behind.
5. Test a target, Off, Heat and a real window. Judge by what the valve reports.

Force close and valve recovery on Health support the Eurotronic valves only.
