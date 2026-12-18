# Silent user service cutover

Live inventory checked on December 14, 2026 at 14:03 CET. Lingering is enabled for `wass`.

| Manager and account | Running services |
| --- | --- |
| `wass` user manager | Home Automation API, Home Console HTTPS, MQTT-to-Influx collector, Silent Dashboard, Media Library, Media Library Drive |
| System manager, running as `wass` | Astro, Hue, Watchbots, Zigbee2MQTT |
| System manager, running as root | PC Power, Bathroom, Heat Cut, Loki, Promtail |
| System manager, dedicated service accounts | Mosquitto, InfluxDB, Grafana, Telegraf, Silent Dashboard HTTP ingress |

The old system MQTT-to-Influx unit is inactive and disabled. PC Power restarted at 14:01 CET and connected to MQTT. It still runs as root under the system manager. A physical press after that restart has not been verified.

## App units ready for cutover

Staged and verified the PC Power, Bathroom, Heat Cut, Watchbots and Astro unit definitions on Silent at `~/.local/share/home-automation-user-cutover.X65zEC/units/`. The staging step did not stop, start or enable a unit. The [cutover script](move-home-service-to-user.sh) installs one user unit at a time. It stops and disables the system instance before starting the user instance. It archives any same-day root-owned app log that the new process needs to recreate. It checks the new process owner and either MQTT connectivity or Astro's HTTP response. On a failed cutover, it stops the user unit before restoring the system unit.

Run the staged script as `wass` on Silent with one exact unit name. For example:

```sh
bash ~/.local/share/home-automation-user-cutover.X65zEC/move-home-service-to-user.sh pc_power.service
```

The same script accepts `bathroom.service`, `heat_cut.service`, `watchbots.service` and `astro.service`. The privileged operations are the system manager's `disable --now` and, on rollback, `enable --now`. Keep Heat Cut downtime brief and verify a physical window-open and window-close cycle after the move. For future service-only restarts, use `systemctl --user restart <unit>` from the `wass` account.

On 2026-12-18 the staged Heat Cut, Bathroom and PC Power units were set to restart 5 seconds after a failure. The previous copies are in `units-before-retry-fix/` in the staging directory. The Home Automation repository holds the new units in `py/heating/user/`, `py/bathroom/user/` and `js/pc_control/user/`. Watchbots is legacy and is no longer part of this cutover.

## Hue and Zigbee2MQTT

Candidate units for these two services are in `later/` in the staging directory. Hue currently runs at FIFO real-time priority 90. The `wass` user manager has a real-time priority limit of zero. The candidate uses normal scheduling. Confirm that change and update the Services dashboard collection scope before moving it.

Zigbee2MQTT is still in the 48-hour post-upgrade observation window that began at 11:27 CET on December 13. The existing migration rollback helper targets its system unit. Keep that path available through the observation window. For a later move, test the user unit with the same runtime and data directory, update the dashboard scope, and verify a coordinator health transaction and live reports before releasing the cutover. The system and user instances cannot run concurrently on the same coordinator.
