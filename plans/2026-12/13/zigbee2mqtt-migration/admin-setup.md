# One-time sudo setup on Silent

The agent connects as `wass`. Install the adjacent reviewed [helper](silent-z2m-cutover) as a root-owned file on Silent. The helper is limited to the Zigbee2MQTT service and a fixed 2.14.4 staging directory. Its activate action creates one systemd drop-in. Rollback removes that drop-in and starts the original service. The staged application still runs as `wass`.

From the local workspace, copy the helper to your own temporary file on Silent.

```powershell
scp .\plans\2026-12\13\zigbee2mqtt-migration\silent-z2m-cutover silent:./silent-z2m-cutover.review
```

In your own terminal on Silent, review and install that file, then open a scoped sudoers entry.

```sh
sh -n ~/silent-z2m-cutover.review
sudo install -o root -g root -m 0755 ~/silent-z2m-cutover.review /usr/local/sbin/silent-z2m-cutover
sudo visudo -f /etc/sudoers.d/codex-zigbee2mqtt
```

Add these three exact invocations.

```sudoers
Cmnd_Alias CODEX_ZIGBEE2MQTT = /usr/local/sbin/silent-z2m-cutover stop, /usr/local/sbin/silent-z2m-cutover activate, /usr/local/sbin/silent-z2m-cutover rollback
wass ALL=(root) NOPASSWD: CODEX_ZIGBEE2MQTT
```

Validate with `sudo visudo -c`. This setup grants permission and leaves the running service alone. When the migration is ready, the agent will request explicit consent for the exact commands and downtime. The agent can test its permission without executing a state-changing action by running `sudo -n -l /usr/local/sbin/silent-z2m-cutover activate`.
