# Zigbee reporting and network sanity

The first pass inventories Silent's saved reporting rules and version-pinned converter defaults, then measures direct Zigbee report gaps through the live post-cutover logs. Record model, firmware, IEEE identity, endpoint and evidence in the [reporting inventory](../../../../projects/home-automation/zigbee-reporting-inventory.md).

## Status and exit checks

- [x] Explain which devices appear in the Reporting table and the add-rule selector.
- [x] Identify the model defaults, all live device endpoints and their observed reporting evidence.
- [x] Compare actual reports with saved intervals. Record polling and contact/check-in findings independently.
- [ ] Check physical power and reachability for Balcony weather, then verify temperature and humidity cadence. Confirm whether Balcony window right is still in service.
- [ ] Validate configuration acceptance for any new endpoint/attribute the operator wants to manage. Capture the binding, attribute-level read-back when supported, and subsequent unsolicited reports.
- [ ] Establish recurring, report-only monitoring in Home Automation. The [handoff](handoff.md) defines the first checks.

The assessment uses existing logs, the retained device registry and installed converter code. Any follow-on radio writes or automatic repair require a separate implementation decision.

The [socket write audit](../../../../projects/home-automation/socket-inventory.md#influx-write-cadence-on-december-16) and Home Automation's `telemetry-policy.yaml` define per-device storage targets and reporting checks. The [rollout record](telemetry-rollout.md) tracks live collection and reporting verification.
