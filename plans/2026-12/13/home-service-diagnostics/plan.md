# Home Console service diagnostics

Opened 2026-12-13. Show the difference between phone connectivity, automation readiness, service state and the result of an HTTP check.

Collect current CPU and memory for Home API, Zigbee2MQTT, Hue automation, Mosquitto, InfluxDB, and the MQTT-to-Influx writer. Calculate averages from samples within the past 24 hours and show how much of that window is available while collection starts. CPU is expressed relative to one logical core. Memory is total cgroup memory, which includes process memory and charged cache. Store these diagnostics separately from device event history.

Use the systemd journal for automatic restart counts and short reasons. Group related failure messages into a single restart. Report explicit status and response time for the fixed local Home API, Zigbee2MQTT web and InfluxDB HTTP checks. Keep raw logs and system access out of the phone endpoint.

The owner selected **Now and 24 h avg** after reviewing the three simulations. Use one Home-style table with Service, Now and 24 h avg columns. Stack CPU and memory in the latter two columns. Put state, HTTP check and restart count on the same row as the service. Reveal recent restart reasons in place.

Home Automation owns the sampler and read-only route. Home Console owns the Services UI and its compatibility with fixture and older backend builds. Verify the LAN HTTPS route and an isolated client before replacing any installed app package.

[Owner handoff](handoff.md) · [Verification](implementation.md)
