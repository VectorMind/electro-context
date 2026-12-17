Status: Closed

Closed 2026-12-17: running on 2.14.4 with about 216 MB process memory against 1.48 GiB before. Remaining physical and soak checks need no code change.

On 2026-12-13, read the running version from `lzig/bridge/info` and the installation manifest. Silent runs Zigbee2MQTT 1.37.1 at `cda867a3` in `/opt/zigbee2mqtt`, Node 20.11.0, and pnpm 8.14.1. The coordinator reports `zStack3x0` with firmware revision `20210708`. The current checkout modifies `data/configuration.yaml`. The coordinator backup, device database and cache exist. Only field names and file presence were inspected for the private configuration.

The upstream stable target is [2.14.4](https://github.com/Koenkk/zigbee2mqtt/releases/tag/2.14.4), published December 1. Its [package manifest](https://github.com/Koenkk/zigbee2mqtt/blob/2.14.4/package.json) pins pnpm 11.26.0. It supports the Node 24 line. Two existing thermostat extension tests passed against the current source. They do not cover the new loader signature or runtime compatibility.

The initial inspection made no changes to the service, runtime or coordinator.

On the subsequent deployment pass, verified the official Node 24.24.0 archive checksum, installed it alongside pnpm 11.26.0 under `~/.local/share/zigbee2mqtt-staging/2.14.4`, checked out upstream commit `11eb3b11ecf942e1668ffefa250dc039734e30c6`, and completed the frozen dependency install and TypeScript build. The original system Node and Zigbee2MQTT unit continue to serve production.

The staged build disables MQTT management of external executable files. Silent listens on port 1883 and permits anonymous MQTT traffic. The offline rehearsal verified that the 2.14.4 migration preserved the serial port, MQTT configuration, Zigbee network identity and device names. It exercised the three adapted extensions against the staged event bus and MQTT implementation with the network send stubbed. Verified a retained 50% demand report, a 22 °C display setpoint, an unretained 3000 mV battery report, and the Living room observation report. The rehearsal did not access the coordinator or publish to the broker.

The fixed-purpose sudo helper passed shell syntax checking during staging.

## Live cutover on 2026-12-13

The administrator installed the reviewed root-owned helper and the exact sudo allowlist. After explicit consent, stopped 1.37.1, copied the operational Zigbee data without the archived logs, rehearsed migration on the final copy, and activated 2.14.4 at 11:27:07 CET. The original installation and data remain at `/opt/zigbee2mqtt`. Its configuration matched the protected copy taken at shutdown. The unit and baseline registry were backed up in `~/.local/share/zigbee2mqtt-staging/2.14.4/cutover.OTBnRR`.

All 45 registry entries and the coordinator IEEE address matched the baseline. The coordinator remained on firmware revision `20210708`. A fresh, transaction-matched health request returned in 15.4 ms. Home API confirmed broker and coordinator health, seven climate rooms, four contact groups and Hue bridge reachability. All three local extensions were registered, and the two thermostat observers published new heartbeats.

Home API's `battery_zigbee_state_path` now points at the active release's `live-data/state.json`. Its prior configuration is backed up as `home-api-config.before.json` in the same private cutover directory. The state and battery endpoints both passed after the Home API user service restarted. The phone-facing Rooms API also passed its LAN HTTPS check with the existing trusted CA.

A 25-second startup sample observed 12 live MQTT reports on seven topics. Zigbee2MQTT used 1.2% of one logical CPU and Node RSS rose from 175 to 177 MiB. InfluxDB received new weather humidity, voltage and heating demand fields. These are startup observations. The retention of the old runtime and the 48-hour observation window remain in scope because the earlier failures appeared roughly daily.

The longer passive check found zero Zigbee startup errors, MQTT failures, extension load errors, or systemd restarts. No spontaneous contact change, extension demand or display-setpoint report, or direct battery-voltage report arrived in that 50-second sample. Physical contact, Hue switch and thermostat behavior remain open checks.

## Switch compatibility and payload audit

The Hue journal recorded Office and hallway presses after the cutover. Presses at 15:34–15:36 carried `action: single` or `action: double`. The same switches sent both `click` and `action` before the cutover. The deployed Hue handlers required `click` for those presses, so the events reached the process without triggering the corresponding light commands.

[Hue compatibility patch](hue-action-compat.patch) lets single and double presses use `action` and preserves legacy `click` handling. MQTT callback replay with stubbed Hue and socket commands passed for the Office, hallway and toilet routes, including both payload formats, hold events, repeated presses during fade-out, telemetry-only messages, and existing double-rocker routes. The patch was installed on Silent with a checksum check and a rollback copy at `~/.local/share/hue-switch-compat/hue.py.before`. The approved `sudo -n systemctl restart hue.service` requires a password on Silent. A manual restart and a fresh physical press are pending.

The payload audit compared 21,079 archived and 7,556 post-cutover MQTT publish records, with cached fields used to supplement the reports. It compared 44 device topics with data before and post-cutover reports. Other observed differences were missing `update` metadata on a subset of thermostats and sockets, added `dew_point` and `vpd` on two weather topics, and added `countdown` on the PC socket. The reviewed Home API, heating and socket control paths had no dependency on those differences. The old state cache lists the left balcony contact, while the old device database and current registry omit it. Treat it as a contact inventory issue.

Active consumers and inactive routes that still depend on `click` are listed in the [consumer follow-up](switch-consumer-follow-up.md).

Silent restarted Hue at 16:22:18 CET. The new process reached the Hue bridge, loaded its light objects and subscribed to MQTT. A physical switch-to-light confirmation remains pending. The [passwordless restart setup](hue-admin-setup.md) records how to run Hue as `wass` and grant permission for that unit's restart.
