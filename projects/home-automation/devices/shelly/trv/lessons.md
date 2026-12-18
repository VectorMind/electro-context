# Lessons

- **Judge by the valve's own report.** Zigbee2MQTT publishes the requested value before the valve has it.
- **Do not retry on a 20 s rhythm.** The valve polls every 20.14 s, so such retries stay out of step with it and keep missing. Use 3 s.
- **Keep retries in one place.** Delivery belongs in Zigbee2MQTT, so Heat Cut, the app and the web page can each publish once.
- **Resending `heat` to a valve that is already in heat causes no report.** Follow a delivered write with a read.
- **After an API restart the target is stale** until the next hourly report. The API therefore asks for it on every broker connection.
- **A room above its target hides the window test.** The valve is already closed. Raise the target first to see it close.
- **Check stored types when a new device starts writing history.** This valve's work exposed integers and decimals mixed in InfluxDB. [Field types](https://github.com/HomeSmartMesh/home-automation/blob/main/py/influx/telemetry.md#field-types)
