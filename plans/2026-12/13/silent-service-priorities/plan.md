# Silent user service cutover

Opened 2026-12-13 as a service priority study. Reopened 2026-12-17 and narrowed to moving the remaining Home Automation app services from Silent's system manager to the `wass` user manager, so they can be restarted and deployed without sudo. Home Automation owns the deployment.

## Scope

Move Heat Cut, Astro, Bathroom and PC Power, one unit at a time, with the staged units and the [cutover script](move-home-service-to-user.sh). The [cutover record](user-service-cutover.md) gives the staging location on Silent, the checks the script runs and its rollback. Each move needs one privileged `systemctl disable --now` of the system unit, and `enable --now` on rollback. Ask for consent before each one, following the repo's privileged host rules.

On 2026-12-17 all five still ran under the system manager, and the staged files were still in `~/.local/share/home-automation-user-cutover.X65zEC/` on Silent. Zigbee2MQTT's post-upgrade observation window, which held the cutover back, ended on December 15.

## Out of scope

- Watchbots is legacy, as the owner confirmed on 2026-12-18. It stays as it is on the system manager.
- The CPU weight trial is dropped. No weights were ever applied, and Hue already runs at real-time FIFO priority 90.
- Hue and Zigbee2MQTT stay on the system manager. Hue would lose its real-time priority under the user manager. Zigbee2MQTT can move later in its own packet.
- The Zigbee2MQTT heap failures predate the 2.14.4 migration and have not recurred. Reopen a separate packet if they return.

## Exit checks

- Each of the four units runs under `systemctl --user` as `wass`, is enabled there, and its system instance is disabled.
- Each passes the script's owner check and its MQTT connection or Astro HTTP check after the move.
- Heat Cut is down only briefly, and one physical window open-and-close cycle is confirmed after its move.
- The Services dashboard and the Home Automation repository's unit files match the new placement.

[Baseline and history](implementation.md)
