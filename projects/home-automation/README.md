# Home automation system overview

Home Console is the Android entry point. Silent runs the Home Automation services and hosts the web dashboard. Use the [workspace map](project.yaml) to resolve local checkouts.

## Names

| Say | Meaning | Service on Silent | Repository |
| --- | --- | --- | --- |
| **Home App** | The Android app | none, it uses the Home API | `home-console` |
| **Home MCP** | Tools that let AI agents see and control the home, http://10.0.0.91:8094/mcp | `home-mcp` | `home-automation` |
| **Home Webapp** | Heating and switches in the browser, http://10.0.0.91:4000 | `home-web` | `astro-home-control` |
| **Home API** | Shared state and commands for all of them | `home-api`, and `home-api-gateway` as its secure entrance from the LAN | `home-automation` |
| **Home 3D** | 3D view, http://10.0.0.91:8093 | `home-3d` | `smart_home_3d_webapp` |
| **Media Library** | Audio catalogue and NFC tags, http://10.0.0.91:4322 | `media-library` | `audio-context` |
| **Silent start page** | Links to everything above, http://10.0.0.91 | `silent-dashboard` | none |

Repositories keep their names. Records from before 2026-12-18 call the Home App "Home Console", the Home Webapp "Astro" or "Home Control", and the API service `home-automation-api`. Its folders on Silent keep that name.

## Repositories

| Organization / repository | Role |
| --- | --- |
| [VectorMind/electro-context](https://github.com/VectorMind/electro-context) | System overview, shared specifications, and cross-repository handoffs |
| [HomeSmartMesh/home-console](https://github.com/HomeSmartMesh/home-console) | Home App and client integration specification |
| [HomeSmartMesh/home-automation](https://github.com/HomeSmartMesh/home-automation) | Home API and services on Silent, where the checkout is named `raspi` |
| [MicroWebStacks/astro-home-control](https://github.com/MicroWebStacks/astro-home-control) | Home Webapp |
| [HomeSmartMesh/smart_home_3d_webapp](https://github.com/HomeSmartMesh/smart_home_3d_webapp) | Home 3D viewer and model sources |
| [VectorMind/audio-context](https://github.com/VectorMind/audio-context) | Media library and NFC tag metadata |

## At a glance

![Home Console and the browser exchange readings and commands with Silent, which integrates the home devices.](system-overview.svg)

## What runs where

![Component inventory grouped into controls, Silent services, device networks, and diagnostics and media.](system-inventory.svg)

The API and Zigbee2MQTT are separate services. A working Android-to-Silent connection, a healthy Zigbee coordinator, and a fresh report from a given thermostat are three independent checks. The Home Webapp's shared API mode and legacy MQTT mode are described in its repository. Check the owning deployment record for the current cutover state. [Home Console deployment](https://github.com/HomeSmartMesh/home-console/blob/main/specification/deployment.md) · [Astro runtime configuration](https://github.com/MicroWebStacks/astro-home-control#shared-light-and-heating-api)

| Area | Where to continue |
| --- | --- |
| Android screens, platform, integration contract | [Home Console specification](https://github.com/HomeSmartMesh/home-console/tree/main/specification) · [Android source](https://github.com/HomeSmartMesh/home-console/tree/main/android) · [Home Console plans](https://github.com/HomeSmartMesh/home-console/blob/main/plans/open.md) |
| Silent services and dashboard links | [Home Automation](https://github.com/HomeSmartMesh/home-automation) · [Service inventory](https://github.com/HomeSmartMesh/home-automation/blob/main/services.yaml) · [Web app inventory](https://github.com/HomeSmartMesh/home-automation/blob/main/webapps.yaml) |
| API, Caddy ingress, state and command tracking | [Home Automation API and deployment](https://github.com/HomeSmartMesh/home-automation/tree/main/home-api) |
| Home Webapp and legacy heating | [Astro Home Control](https://github.com/MicroWebStacks/astro-home-control) · [Previous Next.js heating implementation](https://github.com/HomeSmartMesh/home-automation/blob/main/archive/home-next/pages/heat.js) |
| Zigbee and service diagnostics | [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee-data-flow.md) · [Zigbee investigation workflow](zigbee-investigations.md) · [Reporting inventory](zigbee-reporting-inventory.md) · [Zigbee tooling](https://github.com/HomeSmartMesh/home-automation/tree/main/zigbee2mqtt) · [Thread dormancy and reactivation](spec.md#bathroom-weather-and-thread-dormancy) |
| Device models: behaviour, control, lessons | [Device knowledge base](devices/README.md) |
| Real issues, candidates for the website | [Full list with sources and status](real-issues.md) |
| Power sockets and meter history | [Socket inventory](socket-inventory.md) · [Socket statistics plan](../../plans/2026-12/10/socket-power-stats/plan.md) |
| Silent: services, builds, photo page | [Working on silent](silent.md) |
| Media, tags and physical reader | [Audio Context](https://github.com/VectorMind/audio-context) · [NFC reader device and firmware context](../nfc-reader/spec.md) |

Current work is in the [open plans](../../plans/open.md). For the heating panel, the [panel handoff](../../plans/2026-12/10/heating-panel-and-recovery/handoff.md) contains the data sources and card sketch. The [guided valve recovery design](../../plans/2026-12/10/heating-panel-and-recovery/guided-recovery.md) explains what the app can do and which steps need someone at the valve.

## Home Console on Galaxy Watch

The proposed Wear OS companion uses the paired Android phone to reach Silent. The first test controls one Office light and checks the phone relay while the phone is locked. [Watch app overview](watch-app.md)

Home history and Wear OS share the same test handset. Use the exclusive test lease and record the installed builds in the shared deployment record. [Phone test coordination](phone-test-deployment.md)

## Agentic control

Home MCP lets AI agents see and control the home through five tools on top of the Home API. It runs on Silent at `http://10.0.0.91:8094/mcp`. [Agentic control](agentic-control/README.md)

The CLI agents on Silent, what starts them and how they connect to the services: [How the agents and the home services work together](agents-architecture.md)

## Home 3D

Silent serves the Home 3D viewer at http://10.0.0.91:8093/, linked from the [Web apps dashboard](http://10.0.0.91/). The `wass` user service `home-3d.service` serves the viewer's `main` branch and forwards the state, event stream and lighting commands to the Home API on the same origin. The browser needs no Hue bridge pairing or MQTT broker. Lights show and switch through the Home API. Heaters are coloured by valve demand and floors by room temperature. [Revival plan and gaps](../../plans/2026-12/17/home-3d-revival/plan.md)

The viewer repository holds the editable Blender model at `3d_models/home.blend` and the exported model at `3d_models/home.gltf`. Its `master` branch keeps the original browser Hue and MQTT clients for the [public GitHub Pages demo](https://homesmartmesh.github.io/smart_home_3d_webapp/). [Model sources](https://github.com/HomeSmartMesh/smart_home_3d_webapp/tree/master/3d_models) · [Silent deployment](https://github.com/HomeSmartMesh/smart_home_3d_webapp/tree/home-api/serve)

The [floor plan check](floor-plan/README.md) compares the model with a robot vacuum lidar map and lists the measured room sizes.
