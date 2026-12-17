# Home 3D revival on Silent

The [Home 3D viewer](https://github.com/HomeSmartMesh/smart_home_3d_webapp) had not been deployed since the Raspberry Pi era. Its browser code paired with the Hue bridge through a button press and subscribed to a websocket MQTT broker on a retired host. Silent's dashboard had no Home 3D entry and `/3d/` returned 404.

## Result

Silent serves the viewer at http://10.0.0.91:8093/, linked from the [Silent dashboard](http://10.0.0.91/). The browser reads the home only from the Silent Home API: no bridge pairing and no broker connection. Step 1 matches the old behavior where the API offers the data. Later steps reuse the model as the home's geometric model.

## Inputs

- Viewer `main` branch: model `3d_models/home.gltf` (Blender custom properties in glTF `extras`), Home API client `src/home_api_app.js`, server and unit under `serve/`.
- Home API on Silent at `127.0.0.1:8077`: `/state`, `/events` (SSE), `/lighting/commands`. Lighting writes are enabled; the API accepts requests with no `Origin` or with its configured HTTPS origin.

## Decisions

| Decision | State |
| --- | --- |
| The Home API viewer is the main line: `home-api` was fast-forwarded into `main` (renamed from `master`) on 2026-12-17. The public GitHub Pages demo cannot reach a Home API, so it shows the model without live state once Pages serves `main` | Closed |
| Serve from a `wass` user service (`home-3d.service`, port 8093) that also proxies the API routes the viewer uses, so the browser stays same-origin and the Home API is unchanged | Closed |
| Forward only `GET` state, events, command status and `POST` lighting commands. Refuse commands whose `Origin` is not the viewer's own | Closed |
| Load `home.gltf` rather than `home_s.gltf`: only `home.gltf` tags the light groups and carries the `MainCamera` view. It lacks the retired UWB tag | Closed |
| Heating control from the 3D view | Open: deferred; read-only heater colours for now |
| Track the Silent dashboard source in a repository | Open: the page exists only live on Silent |

## Exit checks

- [x] Page, model and proxied `/state` and `/events` answer from Windows on 10.0.0.91:8093.
- [x] Headless render shows the model with API light states, heater and floor colours, and no Hue or MQTT gateway models.
- [x] The dashboard links to the viewer.
- [ ] An operator click toggles a real light and the 3D bulb follows within a few seconds.
- [ ] An operator hold-and-slide dims a light or group.

## Later steps

1. Export a versioned home geometry file from `home.blend`: room polygons and heights, walls with material and thickness, openings, device positions keyed by Zigbee IEEE address or Hue id. The API, the viewer and analysis read the same file.
2. Model windows and doors and tie them to the Home API `roomApertures` contacts. Show open state in 3D and derive opening areas.
3. Place the Zigbee coordinator, routers, sensors and contacts. Replace the retired `nrf/... tag` floor topics with room ids in the model.
4. Compare device-health `linkQuality` and parent links against distance and walls crossed to fit a simple wall-loss model.
5. Track the dashboard page in a repository and add heating control if the 3D view proves useful for it.
