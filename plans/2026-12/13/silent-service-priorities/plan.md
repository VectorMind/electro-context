# Silent service responsiveness and priorities

Opened 2026-12-13. Establish the baseline for adding Home history and try giving Zigbee2MQTT and Hue automation more CPU time when services compete. Home Automation owns the deployment.

Start with runtime CPU weights of 300 for `zigbee2mqtt.service` and `hue.service`, 50 for `influxdb.service`, and the default 100 for other services. Silent uses cgroup v2. These weights apply to sibling services under contention. InfluxDB shares its process across writes, queries and maintenance, so lowering its weight affects all three. Keep I/O settings at baseline while observed pressure is low and verify history requests and ingest alongside control responsiveness.

Investigate Zigbee2MQTT's Node heap failures separately. Record process and heap growth between restarts and compare it with extension activity before changing the heap limit.

Before adding lighting history, estimate daily change counts from the existing observation feeds, use stable device identifiers, and account for retention. The first storage slice would record state and brightness changes rather than polling every light at a fixed interval.

Exit when the owner has measured before and after the runtime trial, checked control responsiveness during ordinary history activity, and decided which weights to retain. Measure end-to-end control with an agreed light or sensor action.

[Owner handoff](handoff.md) · [Baseline and status](implementation.md)
