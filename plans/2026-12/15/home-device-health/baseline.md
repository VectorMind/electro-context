# Silent Zigbee device baseline

Read-only snapshot recorded 2026-12-15 12:31:49 CET from `lzig/bridge/devices` and the live Zigbee2MQTT `database.db`. Includes the coordinator, 35 end devices and 10 routers. The registry said `SUCCESSFUL` for all 46 entries. The database timestamps reflect device-level last-seen records. A timestamp can advance on traffic unrelated to the device's primary feature. Endpoint counts describe the saved inventory and are model-dependent.

## Verified cases for the Health panel

| Device | Registration and discovery | Feature evidence | Proposed summary |
| --- | --- | --- | --- |
| Balcony window left | Registered at `0x40c6`. Expected endpoint descriptor missing after an observed LUMI fallback. | Basic and battery reports after joining. No fresh open and close seen in the controlled test. | Joined · Interview incomplete · Contact change not seen |
| Balcony window right | Registered at `0xcad0`. Saved descriptor matches working peers. | Last device contact 2025-11-30. Current feature delivery unverified. | Last seen overdue |
| Balcony door | Registered with expected endpoint metadata. | Physical open and close observed on 2026-12-15 at 12:13 CET. | Contact verified |
| Office window right | Registered with expected endpoint metadata at `0x68c3`, including metadata preserved through an interview fallback. | Physical open and close observed on 2026-12-15 at 12:17 CET. | Contact verified |

The rows below establish registration and saved metadata for every current Zigbee entry. Feature-level classification for the other devices requires direct events or prior verification. Expected devices missing from the registry are detectable only by comparing against the maintained inventory.

## Registry snapshot

| Device | Type | Endpoints with cluster metadata / total | Database last seen CET |
| --- | --- | --- | --- |
| balcony door | End device | 1/1 | 2026-12-15 12:13:17 |
| balcony weather | End device | 1/1 | 2026-12-15 12:24:20 |
| balcony window left | End device | 0/1 | 2026-12-15 12:06:04 |
| balcony window right | End device | 1/1 | 2025-11-30 14:37:25 |
| bathroom heat | End device | 1/1 | 2026-12-15 12:23:12 |
| bathroom weather | End device | 1/1 | 2026-12-15 12:16:01 |
| bed light button | End device | 1/1 | 2026-12-15 12:11:38 |
| bedroom double switch | End device | 3/3 | 2026-12-15 12:08:38 |
| bedroom heat | End device | 1/1 | 2026-12-15 12:12:43 |
| bedroom heater weather | End device | 1/1 | 2026-12-15 12:04:43 |
| bedroom switch | End device | 3/3 | 2026-12-15 12:04:46 |
| bedroom weather | End device | 1/1 | 2026-12-15 12:24:25 |
| bedroom window | End device | 1/1 | 2026-12-15 12:08:17 |
| bedroom window weather | End device | 1/1 | 2026-12-15 12:03:50 |
| Coordinator | Coordinator | 2/14 | — |
| dryer socket | Router | 2/2 | 2026-12-15 12:26:29 |
| entrance socket | Router | 2/2 | 2026-12-15 12:25:12 |
| hallway corridor switch | End device | 3/3 | 2026-12-15 12:14:32 |
| hallway entrance switch | End device | 3/3 | 2026-12-15 12:26:23 |
| hallway living switch | End device | 3/3 | 2026-12-15 12:08:47 |
| kitchen heat | End device | 1/1 | 2026-12-15 12:14:19 |
| kitchen weather | End device | 1/1 | 2026-12-15 12:06:46 |
| lifx socket | Router | 2/2 | 2026-12-15 12:26:23 |
| living double switch | End device | 3/3 | 2026-12-15 12:11:32 |
| living heat | End device | 1/1 | 2026-12-15 12:24:42 |
| living heater weather | End device | 1/1 | 2026-12-15 12:20:19 |
| living weather | End device | 1/1 | 2026-12-15 12:17:36 |
| living window weather | End device | 1/1 | 2026-12-15 12:20:02 |
| office heat | End device | 1/1 | 2026-12-15 12:24:07 |
| office heater weather | End device | 1/1 | 2026-12-15 12:19:34 |
| office switch | End device | 3/3 | 2026-12-15 12:17:45 |
| office weather | End device | 1/1 | 2026-12-15 12:00:48 |
| office window left | End device | 1/1 | 2026-12-15 12:23:53 |
| office window right | End device | 1/1 | 2026-12-15 12:17:11 |
| office window weather | End device | 1/1 | 2026-12-15 12:22:50 |
| pc button | End device | 1/1 | 2026-12-15 12:03:54 |
| pc socket | Router | 2/2 | 2026-12-15 12:27:03 |
| poster socket | Router | 2/2 | 2026-12-15 12:26:36 |
| sonos button | End device | 0/1 | 2026-12-15 12:16:35 |
| sonos front socket | Router | 2/2 | 2026-12-15 12:25:26 |
| sonos rear socket | Router | 2/2 | 2026-12-15 12:26:49 |
| toilet switch | End device | 3/3 | 2026-12-15 12:26:44 |
| tv socket | Router | 2/2 | 2026-12-15 12:27:11 |
| washing machine socket | Router | 2/2 | 2026-12-15 12:26:32 |
| weather squared display | End device | 1/2 | 2026-12-15 12:00:00 |
| wifi mesh socket | Router | 2/2 | 2026-12-15 12:26:21 |
