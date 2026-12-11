# Battery inventory and Home Console implementation

The [Markdown inventory](../../../../projects/home-automation/battery-inventory.md) records 43 configured devices and keeps 19 older Zigbee aliases under review. Its device table holds the room, name, category, model, transport and replacement cells. Home Automation owns the device definitions and metadata in `home-api/battery-inventory.yaml`.

`GET /api/home/v1/batteries` merges the YAML with separately stored percentage, voltage and contact observations. Battery percentage and voltage keep their observation ages when Zigbee2MQTT repeats a cached value. Hue matches the stable accessory ID and uses the bridge event time for contact. The Thread SensorTags expose reported voltage where available.

Home Console now has Attention first, By room and a sortable Table. Device details include replacement cell quantity and format, and keep percentage and voltage timing separate from device contact. A vector outline shows the shape of the known battery. Unverified cell formats are marked for a compartment check.

All 36 API unit tests and the Android unit suite passed. The emulator verified all three views and numeric and last-seen sorting at phone and wider screen sizes. After the switch to vector outlines, the emulator confirmed the cylindrical and coin-cell sketches in device details.

Deployed to Silent and installed Home Console 0.7.0 in place on the Galaxy S24+ on 2026-12-11. The trusted HTTPS endpoint returned 43 devices, with 33 available percentage readings and 26 available voltage readings at deployment. The Galaxy verified all three Batteries views, the expanded AA sketch and live last-seen sorting. Silent preserved the live configuration and retained the previous server at `~/.local/share/home-automation-api/battery-rollout.bUuR2x0J/before`. The installed APK matched SHA-256 `af1d9f017a91e01ed51687ccbfd85d0c11073199bc5793e84b579122d0693694`.
