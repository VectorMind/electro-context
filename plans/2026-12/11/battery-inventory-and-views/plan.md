# Battery inventory and Home Console views

Opened 2026-12-11. Build the first device inventory from Silent before changing the phone. The existing screen uses sample devices and offers Attention first and By room.

| Owner | Exit check |
| --- | --- |
| Home Automation | Maintain one YAML inventory of stable device IDs, room, device type, model profile and cell count. Keep historical aliases pending review. |
| Home Automation | Provide independent observations for battery percentage, voltage, and device contact. Keep unknown values and contact from older messages explicit. |
| Home Console | Keep Attention first and By room. Add Table with sorting by last seen, percentage, device type, and room. Put unknown values after known values. |
| Home Console | Show a device-type pictogram plus a text label, exact battery format and quantity, percentage, voltage where available, and freshness. Show a battery outline beside the replacement information for known formats. |

[Inventory](../../../../projects/home-automation/battery-inventory.md) · [Home Console handoff](handoff.md)
