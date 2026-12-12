# Home Automation and Home Console handoff

Resolve the backend and Android checkouts through the [project manifest](../../../../projects/home-automation/project.yaml). The Home Automation source is `home-api/battery-inventory.yaml`. The [room inventory](../../../../projects/home-automation/battery-inventory.md) records the first audit. The [Home Console battery plan](https://github.com/HomeSmartMesh/home-console/tree/main/plans/2026-12/09/batteries) covers the fixture and earlier history sampling.

## Data contract

Load identity and replacement metadata from YAML. Join Zigbee by IEEE address and Hue by accessory identity with its bridge resource for reads. Treat aliases as routing and history keys. Keep the older Zigbee aliases out of the default views until the installation and model are confirmed.

Return reported percentage, battery voltage and device last seen as independent observations. Use explicit units, timestamps and provenance. Preserve measured zero, voltage-only reports, stale data and missing fields. Use packet or bridge event time for the contact column and keep it independent of the last battery observation. A replay or a newly stored Influx point may be carrying old Zigbee battery fields.

For Hue accessories, use the display name returned by the bridge and match it by the stable accessory ID. Keep the hardware identity, replacement-cell profile and explicit room mapping in YAML. Remove the Hue name fields when the API supports bridge names. Keep the last known bridge name during an outage and use the model and ID if a device has never been observed. Verify that a Hue app rename reaches Batteries on refresh and preserves its telemetry history.

## Android

In By room, use the shared room icons and device pictograms for light switch, weather sensor, radiator valve, button and contact sensor. Keep the type in text. Place exact cell quantity and designation near the reading, for example `2 × AAA`. Draw the known cell shape beside the replacement label in the expanded row and show unresolved types as `Check battery compartment`.

Add Table as a third view using the same API records. On a wide screen, use sortable Room, Device, Type, Cells, Battery %, Voltage and Last seen columns. On a phone, use a sort field and direction control if the columns need more than the screen width. Sort percentages numerically and contact by timestamp, with unavailable values last in either direction. Keep the initial Attention first behavior and existing replacement-history design.

Verify Zigbee and Hue examples, a low battery, voltage-only, no battery data, an old report and a device with an unverified cell. Confirm that names which represent the same hardware appear once. Check all three views on a phone-width preview before deployment.
