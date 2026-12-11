# Home automation integration scope

This project indexes the home automation system across its Android, web, server, and device owners. Start with the [system overview](README.md).

The [battery inventory](battery-inventory.md) records device types, replacement cells and the reporting snapshot. The [Batteries packet](../../plans/2026-12/11/battery-inventory-and-views/plan.md) tracks the metadata and proposed app views.

The [Home Console product spec](https://github.com/HomeSmartMesh/home-console/blob/main/specification/spec.md) owns client behavior and shared interface expectations. The [Home Automation API](https://github.com/HomeSmartMesh/home-automation/tree/main/home-api) owns observation provenance, server state, and command confirmation. [Astro Home Control](https://github.com/MicroWebStacks/astro-home-control) owns browser presentation and documents its migration from direct MQTT to the shared API.

The [heating panel and thermostat recovery packet](../../plans/2026-12/10/heating-panel-and-recovery/plan.md) tracks the integration work and links the owner handoff.

Silent's Zigbee and Thread radio naming rules match each adapter by USB serial. The [Silent radio and Bathroom Thread packet](../../plans/2026-12/10/silent-thread-radio/plan.md) tracks activation and verification of the room sensor feed.

The [socket inventory](socket-inventory.md) records each room's Zigbee and Shelly Wi-Fi meters, hardware identifiers, and dated reporting checks. The [Sockets panel packet](../../plans/2026-12/11/sockets-panel/plan.md) tracks the Android layout. The [socket statistics packet](../../plans/2026-12/10/socket-power-stats/plan.md) tracks API and Android work on history metrics.

The [compact Sockets and relay controls packet](../../plans/2026-12/11/socket-controls-and-history/plan.md) tracks the confirmed relay command interface, meter allowlist, and selectable history periods.
