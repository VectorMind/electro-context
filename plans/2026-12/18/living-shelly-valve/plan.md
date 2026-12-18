# Living Room Shelly valve

Opened and closed 2026-12-18. The Living Room's Eurotronic valve `living heat` (`0x00158d000192dd3e`) was replaced by a Shelly BLU TRV, `living trv` (`0xcca823fffe2a1ebc`, SBTR-001AEU). Home Automation owns the deployment.

## Scope

- Move every consumer from the old valve to the new one: Zigbee2MQTT extensions, Heat Cut, Home API and app data, Influx writer, battery inventory and the Astro page.
- Make commands reach the valve within seconds although it sleeps.
- Keep window protection working.
- Park Watchbots, and keep the valve list it held in a central place.

## Exit checks

- [x] A target set through the Home API is confirmed by the valve.
- [x] System mode Off closes the valve, and Heat resumes the earlier target.
- [x] Health, Batteries, Services and the valve history show the new valve.
- [x] Opening a balcony window or door closes the Living Room valve, and closing it resumes heating.
- [x] Promtail restarted on Silent with the corrected filter, and InfluxDB enabled at boot.

[Implementation and measurements](implementation.md) · [Device knowledge base](../../../../projects/home-automation/devices/shelly/trv/README.md)
