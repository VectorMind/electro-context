# Proposed telemetry inventory

| Device type | Signal | Min (s) | Max (s) | Poll (s) | MQTT | InfluxDB |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Reporting Zigbee socket | Active power | 30 | 3600 | — | Yes | Yes |
| Reporting Zigbee socket | Cumulative energy | 60 | 3600 | — | Yes | Yes |
| Reporting Zigbee socket | RMS current | 600 | 3600 | — | Yes | No |
| Reporting Zigbee socket | RMS voltage | 600 | 3600 | — | Yes | No |
| Polled Zigbee socket (`TS011F_plug_3`) | Active power | — | — | 30 | Yes | Yes |
| Polled Zigbee socket (`TS011F_plug_3`) | Cumulative energy | — | — | 30 if supported | Yes | Yes |
| Polled Zigbee socket (`TS011F_plug_3`) | RMS current | — | — | 30 | Yes | No |
| Polled Zigbee socket (`TS011F_plug_3`) | RMS voltage | — | — | 30 | Yes | No |
| Poster socket (`TS0121_plug`) | Active power | 30 | 3600 | 30 | Yes | Yes |
| Poster socket (`TS0121_plug`) | Cumulative energy | 60 | 3600 | 30 if supported | Yes | Yes |
| Poster socket (`TS0121_plug`) | RMS current | 600 | 3600 | 30 | Yes | No |
| Poster socket (`TS0121_plug`) | RMS voltage | 600 | 3600 | 30 | Yes | No |
| Fridge/Freezer monitor (device-managed) | Active power | — | — | — | Yes | Yes |
| Fridge/Freezer monitor (device-managed) | Cumulative energy | — | — | — | Yes | Yes |
| Fridge/Freezer monitor (device-managed) | RMS current | — | — | — | Yes | No |
| Fridge/Freezer monitor (device-managed) | RMS voltage | — | — | — | Yes | No |
| Shelly Plug S (30 s MQTT period) | Active power | — | — | — | Yes | Yes |
| Shelly Plug S (30 s MQTT period) | Cumulative energy | — | — | — | Yes | Yes |
| Socket with a relay | Relay state | — | — | — | Yes | Yes |
| Non-temperature sensor device with configurable internal temperature reporting | Internal device temperature | 600 | 3600 | — | Yes | No |
| Non-temperature sensor device with device-managed internal temperature | Internal device temperature | — | — | — | Yes | No |
| Zigbee socket or power meter | Link quality | — | — | — | Yes | No |
| Eurotronic Spirit | Heating demand | 0 | 3600 | — | Yes | Yes |
| Eurotronic Spirit | Effective setpoint | 0 | 3600 | — | Yes | Yes |
| Eurotronic Spirit | Occupied setpoint | 0 | 3600 | — | Yes | No |
| Eurotronic Spirit | Unoccupied setpoint | 0 | 3600 | — | Yes | No |
| Eurotronic Spirit | Thermostat temperature | 0 | 3600 | — | Yes | Yes |
| Eurotronic Spirit | Window override feedback | 0 | 3600 | — | Yes | Yes |
| Eurotronic Spirit | System mode | 0 | 3600 | — | Yes | No |
| Eurotronic Spirit | TRV mode | — | — | — | Yes | Yes |
| Eurotronic Spirit | Direct valve position | — | — | — | Yes | Yes |
| Eurotronic Spirit | Error status | — | — | — | Yes | Yes |
| Shelly BLU TRV | Heating demand | 0 | 3600 | — | Yes | Yes |
| Shelly BLU TRV | Occupied setpoint | 0 | 3600 | — | Yes | Yes |
| Shelly BLU TRV | Thermostat temperature | 0 | 3600 | — | Yes | Yes |
| Shelly BLU TRV | System mode, stored as window override | 0 | 3600 | — | Yes | Yes |
| Heating automation | Window pause or resume command | — | — | — | Yes | Yes |
| Heating automation | Target or mode command | — | — | — | Yes | Yes |
| SONOFF `SNZB-02B` | Temperature | 10 | 3600 | — | Yes | Yes |
| SONOFF `SNZB-02B` | Humidity | 10 | 3600 | — | Yes | Yes |
| Other room, window, or radiator sensor (device-managed or unverified reporting) | Temperature | — | — | — | Yes | Yes |
| Other climate sensor (device-managed or unverified reporting) | Humidity | — | — | — | Yes | Yes |
| `LCZ030` (reporting configuration unverified) | Illuminance | 10 | 3600 | — | Yes | Yes |
| Battery-powered device with configurable battery reporting | Battery percentage | 3600 | 7200 | — | Yes | Yes |
| Battery-powered device with device-managed battery reporting | Battery percentage | — | — | — | Yes | Yes |
| Battery-powered device with battery voltage | Battery voltage | — | — | — | Yes | Yes |
| Window or door sensor | Contact state | — | — | — | Yes | Yes |
| Button or wall switch | Gesture | — | — | — | Yes | Yes |
