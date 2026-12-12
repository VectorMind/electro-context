# Bathroom Zigbee cutover and Thread retirement

Opened December 12, 2026. The [home automation spec](../../../../projects/home-automation/spec.md#bathroom-weather-and-thread-dormancy) records the decision and the reactivation route.

- Home Automation owns the device inventory, MQTT subscriptions, bathroom fan and Heat API deployment. Replace the Bathroom ambient feed with the paired Zigbee sensor. Remove all six Thread devices and retire the Thread services, preserving a private rollback backup of the installation and dataset.
- Astro Home Control owns the legacy MQTT Heat mappings. Point the room's ambient subscription and view at the same Zigbee topic.
- Verify new temperature and humidity observations from the Zigbee sensor in the Heat API, confirm the fan receives humidity, and check that Zigbee2MQTT stays healthy and the Thread units, interface and listener are gone.

[Implementation and verification](implementation.md)
