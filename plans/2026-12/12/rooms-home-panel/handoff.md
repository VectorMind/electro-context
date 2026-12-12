# Home Console and Home Automation handoff

Resolve the two workspaces from the [device manifest](../../../../projects/home-automation/project.yaml). Home Console owns the native Android panel, the optional snapshot decoding, and the Sockets header. Reuse each global control in its original panel and Rooms. Check readability, feedback, and the 24 h, 30 d, and 365 d socket periods on the phone.

Home Automation owns climate observations in the shared snapshot. Reuse the five configured ambient readings. Add Hallway from `lzig/weather squared display` and Balcony from `lzig/balcony weather`, with independent observation freshness for temperature and humidity. Keep thermostat configuration and writes separate from these two rooms. Outdoor weather is a distinct optional feed using Open-Meteo. The owner supplied Unterschleißheim for the forecast location. Use rounded town-centre coordinates in Silent's private environment.

For live rollout, install the updated API runtime, merge `climate_rooms` into Silent's existing configuration, and set `HOME_API_WEATHER_LOCATION`. Verify a fresh observation from Hallway and Balcony, the weather payload, and the production app connection on the phone.
