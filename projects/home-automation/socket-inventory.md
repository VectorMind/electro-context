# Socket inventory

Verified on Silent on 2026-12-11 and updated for Fridge/Freezer on 2026-12-15. Zigbee models and IEEE addresses come from the live Zigbee2MQTT registry. The Shelly models and Wi-Fi MACs come from the devices' local APIs, matched by MQTT ID. Home Console has 14 socket rows, including the read-only Entrance socket in Hallway at the end.

| Room | Socket | Connection | Model | Zigbee IEEE / Wi-Fi MAC |
| --- | --- | --- | --- | --- |
| Bathroom | Washing machine | Zigbee | Tuya `TS011F_plug_3` | `0xa4c138f28ef03998` |
| Bathroom | Dryer | Zigbee | Tuya `TS011F_plug_3` | `0xa4c13861d5eebaab` |
| Kitchen | Dishwasher | Wi-Fi | Shelly Plug S `SHPLG-S` | `98:F4:AB:B8:5D:8C` |
| Kitchen | Fridge/Freezer | Zigbee | SONOFF `MINI-ZB1GP` | `0x901f09fffe32976f` |
| Kitchen | Microwave | Wi-Fi | Shelly Plug S `SHPLG-S` | `98:F4:AB:B8:62:70` |
| Living room | TV | Zigbee | Tuya `TS011F_plug_1` | `0xa4c1384cac03c4d4` |
| Living room | Sonos Front | Zigbee | Tuya `TS011F_plug_1` | `0xa4c138ace79d4f0d` |
| Living room | Sonos Rear | Zigbee | Tuya `TS011F_plug_3` | `0xa4c1380bba7bd294` |
| Living room | Wi-Fi mesh | Zigbee | Tuya `TS011F_plug_1` | `0xa4c1382c1c02a24d` |
| Living room | Routers and servers | Wi-Fi | Shelly Plug S `SHPLG-S` | `98:F4:AB:B8:5C:A1` |
| Office | PC | Zigbee | Tuya `TS011F_plug_3` | `0x540f57fffe1667a2` |
| Office | LIFX lamp | Zigbee | Tuya `TS011F_plug_3` | `0x540f57fffe19e9f3` |
| Bedroom | Poster Light | Zigbee | Tuya `TS0121_plug` | `0xcc86ecfffe4e9bc0` |
| Hallway | Entrance socket | Zigbee | Tuya `TS011F_plug_1` | `0xa4c138cbd86e46eb` |

Zigbee2MQTT polls electrical measurements on `TS011F_plug_3` and configures device reports on `TS011F_plug_1`. Both variants expose the raw model `TS011F`.

The stored fields describe what InfluxDB can query for charts and statistics. The `socket` measurement stores power in W. Its Zigbee rows also carry current, voltage and link quality. Energy counters are in kWh for Zigbee and watt-minutes for Shelly. Relay state is available on MQTT. Zigbee2MQTT MQTT payloads can repeat cached readings, so a new Influx timestamp establishes receipt of a payload and individual measurements may be older.

## Fridge/Freezer on 2026-12-15

The SONOFF monitor appears under Kitchen with socket ID `fridge-freezer`. Home Console shows its switch as on and disabled because the monitor has no relay. Live power and Influx history use the case-sensitive topic `lzig/Fridge freezer sense`. The Influx writer maps this meter's cumulative consumption field `total_energy` in kWh to the standard `socket.energy` field.

The Home Console HTTPS endpoint returned a fresh 48.23 W reading. InfluxDB stored matching power and an initial 0 kWh counter. Both energy history endpoints accepted the new socket ID. Before 17:00 CET the hourly chart had no completed hour for this meter. Running the same query with its end time set to 17:00 CET returned the recorded 697.3 W peak for the first bucket. The energy charts retain the existing interval and coverage rules.

## Reporting checks on 2026-12-11

- **Microwave.** InfluxDB resumed storing power and energy at 09:20 CET under `shellies/shelly micro wave`, the existing Home API history key. Live MQTT showed the counter increasing and power near 1 W.
- **TV.** Zigbee2MQTT's Dec 10 journal shows repeated incoming metering frames from short address `26688` (`0x6840`) that it skipped as an unknown device. The coordinator backup has the TV at short address `48920`. The live registry and database now associate `26688` with the TV's IEEE address. This explains the observed dropped frames and points to a stale address mapping during the gap. After the user's relay toggle, fresh MQTT messages carried changing current and an updated energy counter, and InfluxDB resumed storing TV telemetry around 09:25 CET. The saved reporting configuration includes the active coordinator binding and a one-hour maximum interval for electrical and energy reports. Leave it in place while fresh reports continue. If the symptom returns, check the short-address mapping and live reports first.
- **Entrance.** The returning plug matches the original IEEE address and MQTT name `lzig/entrance socket`. The morning check saw voltage and link quality. The 11:37 CET check also saw 0 A, 0 W, and a 50.3 kWh cumulative counter. Home API now maps live power and the existing Influx history key `lzig/entrance socket`. The phone verified Hallway at the end with the relay read-only.

## Retired Fridge and Freezer meters

On 2024-05-30, the Shelly naming change removed the `power` and `energy` topic mappings for Fridge (`shellyplug-s-B86655`) and Freezer (`shellyplug-s-B86BAA`) from `devices.yaml`. It added short topic names for Microwave, Dishwasher, and Routers and servers. Fridge and Freezer remained in the Kitchen room list. The deployed Influx writer only stores Shelly readings when the exact topic appears in that mapping. Both rows also lack MQTT and history bindings in the Home API config. [Shelly mapping change](https://github.com/HomeSmartMesh/home-automation/commit/6c034979e1077dd00f7a68782a8c4e494cca13ab)

On 2026-12-10, neither historical `.local` hostname nor the older `fridge.shelly` and `freezer.shelly` aliases resolved from Silent. Neither name or device ID appeared in retained or live MQTT messages during a 34-second broker observation. Local discovery did find the known Dishwasher and Routers and servers Plugs, and both reported valid metering and an active MQTT connection through their read-only APIs. The two missing devices had no entries in Silent's network neighbor cache. Those checks leave their current Wi-Fi, MQTT and hardware state unverified.

The user recalled removing both Shelly plugs because of concerns about relay behavior after power loss. The active Home API and Raspi room lists now omit them. The live HTTPS API verified 12 rows and working history. Influx keeps the historic readings, last recorded on 2024-05-24.

## Historical series

Additional historical `lzig` names had the same five Zigbee fields: one unnamed series, `0xa4c1380b57478fe6`, `Test Socket`, `bathroom dryer socket`, `microwave toaster socket`, `new socket` and `washing machone socket`. Additional historical `shellies` names had power and energy: one unnamed series, `shelly bathroom fan`, `shelly bathroom light`, `shelly bed`, `shelly dryer`, `shelly entrance`, `shelly tv`, and `shelly washing machine`. These series were left under their original names. Hardware identity across old and new names has not been established.

Query basis in Flux

```flux
from(bucket: "mqtt")
  |> range(start: 1970-01-01T00:00:00Z)
  |> filter(fn: (r) => r._measurement == "socket")
  |> last()
  |> map(fn: (r) => ({_time: r._time, field: r._field,
      family: if exists r.group then r.group else "",
      device: if exists r.name then r.name else ""}))
```
