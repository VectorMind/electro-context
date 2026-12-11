# Home automation system overview

Home Console is the Android entry point. Silent runs the Home Automation services and hosts the web dashboard. Use the [workspace map](project.yaml) to resolve local checkouts.

## Repositories

| Organization / repository | Role |
| --- | --- |
| [VectorMind/electro-context](https://github.com/VectorMind/electro-context) | System overview, shared specifications, and cross-repository handoffs |
| [HomeSmartMesh/home-console](https://github.com/HomeSmartMesh/home-console) | Android app and client integration specification |
| [HomeSmartMesh/home-automation](https://github.com/HomeSmartMesh/home-automation) | Home API and services on Silent, where the checkout is named `raspi` |
| [MicroWebStacks/astro-home-control](https://github.com/MicroWebStacks/astro-home-control) | Browser dashboard |
| [VectorMind/audio-context](https://github.com/VectorMind/audio-context) | Media library and NFC tag metadata |

## At a glance

![Home Console and the browser exchange readings and commands with Silent, which integrates the home devices.](system-overview.svg)

## What runs where

![Component inventory grouped into controls, Silent services, device networks, and diagnostics and media.](system-inventory.svg)

The API and Zigbee2MQTT are separate services. A working Android-to-Silent connection, a healthy Zigbee coordinator, and a fresh report from a given thermostat are three independent checks. Astro's shared API mode and legacy MQTT mode are described in its repository. Check the owning deployment record for the current cutover state. [Home Console deployment](https://github.com/HomeSmartMesh/home-console/blob/main/specification/deployment.md) · [Astro runtime configuration](https://github.com/MicroWebStacks/astro-home-control#shared-light-and-heating-api)

| Area | Where to continue |
| --- | --- |
| Android screens, platform, integration contract | [Home Console specification](https://github.com/HomeSmartMesh/home-console/tree/main/specification) · [Android source](https://github.com/HomeSmartMesh/home-console/tree/main/android) · [Home Console plans](https://github.com/HomeSmartMesh/home-console/blob/main/plans/open.md) |
| Silent services and dashboard links | [Home Automation](https://github.com/HomeSmartMesh/home-automation) · [Service inventory](https://github.com/HomeSmartMesh/home-automation/blob/main/services.yaml) · [Web app inventory](https://github.com/HomeSmartMesh/home-automation/blob/main/webapps.yaml) |
| API, Caddy ingress, state and command tracking | [Home Automation API and deployment](https://github.com/HomeSmartMesh/home-automation/tree/main/home-api) |
| Browser dashboard and legacy heating | [Astro Home Control](https://github.com/MicroWebStacks/astro-home-control) · [Previous Next.js heating implementation](https://github.com/HomeSmartMesh/home-automation/blob/main/archive/home-next/pages/heat.js) |
| Zigbee, Thread, and service diagnostics | [Zigbee tooling](https://github.com/HomeSmartMesh/home-automation/tree/main/zigbee2mqtt) · [Thread tooling](https://github.com/HomeSmartMesh/home-automation/tree/main/matter) · [Watchbots](https://github.com/HomeSmartMesh/home-automation/tree/main/watchbots) |
| Power sockets and meter history | [Socket inventory](socket-inventory.md) · [Socket statistics plan](../../plans/2026-12/10/socket-power-stats/plan.md) |
| Media, tags and physical reader | [Audio Context](https://github.com/VectorMind/audio-context) · [NFC reader device and firmware context](../nfc-reader/spec.md) |

Current work is in the [heating panel and Eurotronic recovery packet](../../plans/2026-12/10/heating-panel-and-recovery/plan.md). The [panel handoff](../../plans/2026-12/10/heating-panel-and-recovery/handoff.md) contains the data sources and card sketch. The [guided valve recovery design](../../plans/2026-12/10/heating-panel-and-recovery/guided-recovery.md) explains what the app can do and which steps need someone at the valve.
