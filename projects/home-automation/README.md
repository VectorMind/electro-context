# Home automation system overview

Home Console is the Android entry point. Silent runs the Home Automation services and hosts the web dashboard. Use the [workspace map](project.yaml) to resolve local checkouts.

## Repositories

| Organization / repository | Role |
| --- | --- |
| [VectorMind/electro-context](https://github.com/VectorMind/electro-context) | System overview, shared specifications, and cross-repository handoffs |
| [HomeSmartMesh/home-console](https://github.com/HomeSmartMesh/home-console) | Android app and client integration specification |
| [HomeSmartMesh/home-automation](https://github.com/HomeSmartMesh/home-automation) | Home API and services on Silent, where the checkout is named `raspi` |
| [MicroWebStacks/astro-home-control](https://github.com/MicroWebStacks/astro-home-control) | Browser dashboard |
| [HomeSmartMesh/smart_home_3d_webapp](https://github.com/HomeSmartMesh/smart_home_3d_webapp) | Home 3D viewer and model sources |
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
| Zigbee and service diagnostics | [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee-data-flow.md) · [Zigbee investigation workflow](zigbee-investigations.md) · [Reporting inventory](zigbee-reporting-inventory.md) · [Zigbee tooling](https://github.com/HomeSmartMesh/home-automation/tree/main/zigbee2mqtt) · [Watchbots](https://github.com/HomeSmartMesh/home-automation/tree/main/watchbots) · [Thread dormancy and reactivation](spec.md#bathroom-weather-and-thread-dormancy) |
| Power sockets and meter history | [Socket inventory](socket-inventory.md) · [Socket statistics plan](../../plans/2026-12/10/socket-power-stats/plan.md) |
| Media, tags and physical reader | [Audio Context](https://github.com/VectorMind/audio-context) · [NFC reader device and firmware context](../nfc-reader/spec.md) |

Current work is in the [heating panel and Eurotronic recovery packet](../../plans/2026-12/10/heating-panel-and-recovery/plan.md). The [panel handoff](../../plans/2026-12/10/heating-panel-and-recovery/handoff.md) contains the data sources and card sketch. The [guided valve recovery design](../../plans/2026-12/10/heating-panel-and-recovery/guided-recovery.md) explains what the app can do and which steps need someone at the valve.

## Home Console on Galaxy Watch

The proposed Wear OS companion uses the paired Android phone to reach Silent. The first test controls one Office light and checks the phone relay while the phone is locked. [Watch app overview](watch-app.md)

Home history and Wear OS share the same test handset. Use the exclusive test lease and record the installed builds in the shared deployment record. [Phone test coordination](phone-test-deployment.md)

## Home 3D

The viewer repository holds the editable Blender model at `3d_models/home.blend` and the exported model at `3d_models/home.gltf`. The public GitHub Pages demo returned HTTP 200 on 2026-12-12. [Model sources](https://github.com/HomeSmartMesh/smart_home_3d_webapp/tree/master/3d_models) · [Open the public Home 3D demo](https://homesmartmesh.github.io/smart_home_3d_webapp/)

On 2026-12-12, Silent's [Web apps dashboard](http://10.0.0.91/) was live with no Home 3D entry. The old `/3d/` route returned HTTP 404 on both the dashboard and Home Control. A read-only filesystem check found the website's Home 3D documentation and the archived overview entry on Silent, with no viewer checkout or model files found in the accessible locations checked.

The previous Raspberry Pi overview embedded `http://10.0.0.31/3d/`. Its example Nginx deployment mapped `/home/pi/smart_home_3d_webapp` to `/3d/`. Keep Home 3D as a reference project for now. [Archived overview entry](https://github.com/HomeSmartMesh/home-automation/blob/main/archive/overview/content/docs/home3d.md) · [Historical Nginx example](https://github.com/HomeSmartMesh/home-automation/blob/main/example_run_docker.sh)
