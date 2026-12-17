Status: Open

# Implementation record

## 2026-12-17 deployment

Viewer repository `HomeSmartMesh/smart_home_3d_webapp`, originally on branch `home-api`, now on `main`: [2deb82d](https://github.com/HomeSmartMesh/smart_home_3d_webapp/commit/2deb82d) (code, server, unit, deploy script) and [9e0158b](https://github.com/HomeSmartMesh/smart_home_3d_webapp/commit/9e0158b) (ignore bytecode only). On 2026-12-17 `home-api` was fast-forwarded into a new `main` branch (renamed from `master`, head `b0b0777`). `origin/master` still points at `ad5ac0e` until the operator switches the GitHub default branch and the Pages source.

- `src/home_api_app.js` replaces `hue_app.js` and `mqtt_app.js` in the default path. It opens `EventSource /api/home/v1/events` and re-emits API lights as the Hue-shaped `hue_all_lights` and `hue_light_state` events that `home_app.js` already renders (on, brightness ×2.55, `available` as reachable). Model lights match API lights by name, ignoring case. A model light group maps to the API group with exactly its lights, otherwise to the room holding them. Click toggles `on` (any light on → off). Hold-and-slide sends `brightness` 1–100 or `on: false` at zero, one command at a time, latest value first. Heaters take `sqrt(valveDemandPct/100)` through the `config.js` topic → heating room map. Floors take `(temperatureC − 15)/28` through the floor object → climate room map. The `Hue` and `MQTT` gateway models are hidden.
- `config.js`: `home_api` section added, `hue.enabled` and `mqtt.enabled` false, model `home.gltf`. `main.js` imports the legacy clients only when enabled.
- Silent: `~/apps/home-3d/site` (viewer files, `REVISION` 2deb82d), `~/apps/home-3d/serve/home3d_server.py`, `~/.config/systemd/user/home-3d.service`, enabled and running, bound to `10.0.0.91:8093`. No sudo was used; the Home API, Zigbee2MQTT and the broker were not touched.
- Dashboard: added a **Home 3D** card to `~/apps/silent-dashboard/site/index.html` under Everyday apps, with no `data-domain` (there is no `home3d.silent.home.arpa` route). Backup: `index.html.bak-2026-12-17`. The page is not tracked in any repository; the copy in this repository's ignored `.cache/silent-dashboard` is stale (it still lists the retired OpenThread entry).

Rollback: `systemctl --user disable --now home-3d.service; rm ~/.config/systemd/user/home-3d.service; systemctl --user daemon-reload; rm -rf ~/apps/home-3d`, then restore `index.html.bak-2026-12-17`.

## Verification

Measured on 2026-12-17 from Windows:

- `GET /` 200 `text/html`; `/config.js` and `/src/home_api_app.js` 200 `text/javascript`; `/3d_models/home.gltf` 200 `model/gltf+json` 523,920 bytes.
- `GET /api/home/v1/state` 200 with 8 lighting rooms; `/events` streamed `data:` snapshots.
- `GET /api/home/v1/device-health` and `POST /api/home/v1/heating/commands` → 404 from the proxy. A lighting POST with `Origin: http://evil.example` → 403.
- From the page origin in headless Edge, a lighting POST for the non-controllable corridor light reached the API and returned its 404 "No configured lights match this command". No light changed.
- Headless Edge render (Playwright, SwiftShader): model loaded from the `MainCamera` view with no page errors; Hallway Entrance 1–2 and Kitchen lit, living room and bedroom lights dark, matching `/state`; living room heater tinted at 13 % demand; floors tinted; gateway models hidden.
- Dashboard at http://10.0.0.91/ serves the `http://10.0.0.91:8093/` link, and the target answers 200.

### Fix: blank viewer when opened from the dashboard (b0b0777)

The operator reported that the direct link worked, but opening it from the dashboard showed every light black and the Hue and MQTT gateway models visible. `main.js` imported `home_api_app.js` lazily after starting the model load. A cached model then announced `three_list` before the client listened, so no light, heater or hide event was applied. `main.js` now imports the client statically and starts it before `home.init()`. The script query is bumped to `v=home-api-2`. Deployed with `serve/deploy-silent.sh` and pushed on `home-api`, now part of `main`.

Measured with Playwright and Edge in one browser context: clicking the dashboard's Home 3D card first with an empty cache, then with the model cached, both showed the gateway models hidden and 3 of 19 model lights lit (Kitchen, Entrance White 1–2). This matched `/state`. `Bathroom main` reads on in `/state` but its model bulb stayed dark. Not yet investigated.

Unverified: a real light toggle and dimming from a click (left to the operator so no light switched during testing), touch on a phone, and behavior after an API restart (EventSource reconnects by browser default).

## Known gaps

- Model lights `Office main` and `Toilet` are unavailable in the API, so they show unlit and refuse clicks. `office curtain`, `Office desk`, `Entrance White 3–5` and `Toilet1–2` have no model object.
- The model's `Hallway` group holds Entrance White 1–2 only, so clicking it switches the whole Hallway room (1–5).
- The corridor light is monitor-only in the API, so clicks there are refused.
- `Corridor_floor`, `Toilet_floor` and `Livingroom window floor` have no climate room and stay uncoloured.
- No colour temperature from the API: lights render at 2700 K as before.
- Heaters are display-only; window and door contacts, sockets and outdoor weather are not shown.
- The stats panels are on by default (press `s` to hide), as in the original.
