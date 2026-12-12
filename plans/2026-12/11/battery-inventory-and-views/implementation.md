Status: Closed

# Battery inventory and Home Console implementation

Superseded by [Battery change history and freshness](../../12/battery-change-history/plan.md) on 2026-12-12. Remaining verification moved to the new plan.

The [Markdown inventory](../../../../projects/home-automation/battery-inventory.md) records 43 configured devices and keeps 19 older Zigbee aliases under review. Its device table holds the room, name, category, model, transport and replacement cells. Home Automation owns the device definitions and metadata in `home-api/battery-inventory.yaml`.

`GET /api/home/v1/batteries` merges the YAML with separately stored percentage, voltage and contact observations. Battery percentage and voltage keep their observation ages when Zigbee2MQTT repeats a cached value. Hue matches the stable accessory ID and uses the bridge event time for contact. The Thread SensorTags expose reported voltage where available.

Home Console now has Attention first, By room and a sortable Table. Device details include replacement cell quantity and format, and keep percentage and voltage timing separate from device contact. A vector outline shows the shape of the known battery. Unverified cell formats are marked for a compartment check.

All 36 API unit tests and the Android unit suite passed. The emulator verified all three views and numeric and last-seen sorting at phone and wider screen sizes. After the switch to vector outlines, the emulator confirmed the cylindrical and coin-cell sketches in device details.

Deployed to Silent and installed Home Console 0.7.0 in place on the Galaxy S24+ on 2026-12-11. The trusted HTTPS endpoint returned 43 devices, with 33 available percentage readings and 26 available voltage readings at deployment. The Galaxy verified all three Batteries views, the expanded AA sketch and live last-seen sorting. Silent preserved the live configuration and retained the previous server at `~/.local/share/home-automation-api/battery-rollout.bUuR2x0J/before`. The installed APK matched SHA-256 `af1d9f017a91e01ed51687ccbfd85d0c11073199bc5793e84b579122d0693694`.

Later on December 11, verified both SONOFF SNZB-02B sensors in Silent's Zigbee2MQTT registry. The deployed bridge uses auto-generated definitions for both. InfluxDB already stored temperature and humidity in the `weather` measurement on the `mqtt` bucket under their exact names and `group=lzig`. The latest readings at 19:32 CET were 18.6 °C and 59.1% RH for `living window weather`, and 9.8 °C and 47.5% RH for `balcony weather`. The writer subscribes to `lzig/#` and derives the measurement and room tags from the payload and topic, so collection requires no per-device YAML entry.

Added both sensors to Home Automation's Batteries inventory using their IEEE addresses and a shared two-AAA profile. All three battery monitor tests passed. After activating the updated inventory on Silent, the trusted HTTPS endpoint returned 45 devices, including both new room entries with 100% battery reported. The rollback copies are in `~/.local/share/home-automation-api/before-weather-batteries.qJxS1c`.

Updated the Hue dimmer ending in `F7:D9:E8` to `Bathroom hue Switch` in Bathroom, using the name and room assignment verified on the Hue Bridge. After the Home API restart, its Batteries endpoint returned the corrected name and room among 45 devices. The bridge still supplied the previously observed 0% battery value. The rollback copies are in `~/.local/share/home-automation-api/before-bathroom-hue-s85js279`.

On December 12, removed the neighboring valve and the stored Hue accessory from the active inventory. Kept the Zigbee block on the valve. Assigned the square weather display to Hallway and the missing office light button to Office in the inventory and Home Automation room map. The Home Console HTTPS endpoint returned the new room assignments and 38 active inventory records, with 36 Zigbee devices and two Hue accessories. All 36 backend unit tests passed.
