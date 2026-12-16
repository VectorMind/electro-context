# Office PC button

The operator reported that it took four presses to power the PC on Dec 16 and that an accidental press cut power on Dec 15. The [Office PC button requirement](../../../../projects/home-automation/spec.md#office-pc-button) is ON-only.

The [incident record](implementation.md) correlates inbound Zigbee frames, MQTT, the service's decision, the relay's own report and InfluxDB coverage. The logs show one recognized gesture on Dec 16 up to the investigation. The original symptom needs a timed physical sequence with passive capture to distinguish button actuation from radio delivery if it recurs.

The [Home Automation handoff](handoff.md) covers the button rule and evidence needed to verify it. Exit checks are an offline replay with no OFF command for any button gesture, a verified deployment and a coordinated physical press with the PC socket already on. Verify a subsequent startup when the operator confirms the PC is ready for that test.
