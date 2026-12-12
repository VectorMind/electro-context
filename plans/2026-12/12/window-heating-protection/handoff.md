# Window heating protection handoff

## Home Automation

Use the active `influx_mqtt.service` release on Silent and preserve the existing battery observation path. Reuse its Zigbee ingestion and Boolean type handling. Query `mqtt` with `_measurement == "network"`, `_field == "contact"` and the `name` tag. The legacy Grafana panels select a separate measurement per sensor. A dashboard update should query the current schema.

Start the emergency detector with `lzig/bedroom window weather` and verify whether `lzig/office window weather` is suitable as the next feed. The contact sensor’s `device_temperature` is internal device telemetry. Use the separate window-side ambient reading for detection. Verify sample cadence and freshness against actual temperature drops before choosing a threshold and time window. Use a commissioned outdoor source such as the Rooms `outdoorWeather` temperature with observation freshness checks. A stale or missing input blocks actuation and can be recorded with the reason. Extend to another room only after mapping and validating its sensors.

First run the detector with command publication disabled. Replay an opening and ordinary daily data and log the temperature delta and interval. Distinguish spontaneous window temperature readings from Zigbee cached payloads. Treat a normal contact Open already handled by `heat_cut` as a normal cycle. For an emergency setback, use the existing confirmed target-write path or its shared command logic. Preserve the emergency target across ordinary close handling and restarts. A later normal contact cycle must preserve the emergency target until the user sets another target. Avoid repeated command writes and record failure or lack of confirmation. Exercise interaction with presets and Away so only intentional target changes clear an emergency hold.

## Home Console

Plan a Monitoring event list as a consumer of the Home API. Request a paged recent list in reverse chronological order using stable event IDs. Show time, room, severity, plain-language reason and the heating target reached or requested. Expanded details can include window and outdoor readings and command outcome. Use the same event contract for other service warnings later. Display an empty state and support older servers that have no events endpoint. Verify the list with sample confirmed, failed and unconfirmed events.
