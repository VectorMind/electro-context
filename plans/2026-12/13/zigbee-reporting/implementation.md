Status: Open

On 2026-12-13, inspected the Reporting widgets served by Zigbee2MQTT and the retained `lzig/bridge/devices` registry, plus the installed 26.139.0 converter definitions. Compared the saved attributes with direct receive events covering 11:27:12–15:18:00 CET, across both rotations of Silent's post-cutover log. The [inventory](../../../../projects/home-automation/zigbee-reporting-inventory.md) records the version, endpoint evidence and cadence results. The labelling of endpoint capability is based on saved rules, device descriptors, converter sources and received traffic. No on-air configuration read-back or writes were issued during the assessment.

The strongest observed violation was Balcony weather, which missed both configured hourly attributes and had no frames during the window. Valve and other hourly weather overruns were within 22 seconds. The assessment also found repeated Dryer response timeouts and frequent TV socket current frames. [Monitoring handoff](handoff.md)

Added `zigbee2mqtt/reporting-inventory.yaml` in the Home Automation checkout as an assessment and drift comparison input. Parsed it with the installed Zigbee2MQTT YAML library and checked all 44 IEEE identities, 16 models, 71 device endpoints and every saved reporting row against the retained registry.

The private project Drive archive `Projects/home-automation/2026-12-13-zigbee-reporting.zip` contains the captured registry, receive events, timeout extracts, converter excerpts and analysis script. The source log on Silent was `~/.local/share/zigbee2mqtt-staging/2.14.4/live-data/log/2026-12-13.11-27-09/log{1,}.log`. The archive SHA-256 is `88cbc9a96322cbc554cb409064027190b208a0f2355df62e4b4be710928944fe`.
