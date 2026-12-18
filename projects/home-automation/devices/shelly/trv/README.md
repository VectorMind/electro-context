# Shelly BLU TRV

Battery radiator valve used over Zigbee. It replaced the Eurotronic valve in the Living Room on 2026-12-18.

| Item | Value |
| --- | --- |
| Model | `SBTR-001AEU`, Zigbee model ID `BLU TRV` |
| Installed | `living trv`, `0xcca823fffe2a1ebc`, Living Room |
| Batteries | 2 × AA |
| Link | Zigbee. The Bluetooth link to a Shelly gateway is not used |
| Target range | 4 to 30 °C. The app allows 5 to 27 °C |

- [Behaviour](behaviour.md): sleep, polling, reports, response times
- [Control](control.md): attributes, commands and window handling
- [Integration](integration.md): where our code treats this model differently, and adding another one
- [Lessons](lessons.md)

Sources: [Zigbee2MQTT device page](https://www.zigbee2mqtt.io/devices/SBTR-001AEU.html) · [Shelly Zigbee reference](https://shelly-api-docs.shelly.cloud/docs-ble/Devices/BLU_ZB/trv) · [Installation evidence and captures](../../../../../plans/2026-12/18/living-shelly-valve/implementation.md)
