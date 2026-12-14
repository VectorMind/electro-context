# Zigbee switch consumer follow-up

Reviewed on Silent on 2026-12-14. Zigbee2MQTT still publishes presses to the device topic. The gesture is now in the JSON `action` field. Home Automation owns the consumer changes.

| Consumer | Evidence on Silent | Follow-up |
| --- | --- | --- |
| PC and Sonos buttons | A PC press reached `lzig/pc button` at 11:59:21 CET with `action: single`. Both buttons are paired. The handler update accepts `action` with a `click` fallback and is installed on Silent and in the Windows Home Automation checkout. A stubbed MQTT replay verified PC and Sonos ON/OFF commands for both formats, one toggle for a message carrying both fields, and no command for other gestures, telemetry, or an unknown PC socket state. | Restart `pc_power.service` to load the update. Verify with a physical press when toggling the PC socket is safe. |
| Hue | The running service loaded the [compatibility patch](hue-action-compat.patch). Its journal recorded an Office `action: single` at 11:59:07 CET followed by `office switches> ON`. | No migration restart required. |
| Watchbots Telegram | The service is running and configured to subscribe to `lzig/office switch`. Its Telegram publisher checks `click`. The only credentials file the launcher reads is absent from the checkout, and live Telegram delivery could not be verified. | If this notification is in use, update the publisher to read `action`, replay with a mocked Telegram client and check credentials before restarting. |
| Bathroom fan | The service is running. The dedicated button's single-press branch still requires `click`. Its hold branch and the double-switch handler already read `action`. Neither configured button topic appears in Silent's paired registry. The humidity automation has its own subscription. | Confirm the physical button and topic before changing the route or restarting. |
| Retro and blind controls | The PC service's retro handler and the legacy blind service require `click`. Their configured button names are absent from the registry, and the blind service is absent on Silent. | Check deployed names and gesture values if either control returns to service. |
| Legacy ESP32 and hover tools | Source has `click` readers. No matching launch process was found on Silent. | Check any separate deployment before reuse. |
| Other current apps and services | Home Console uses the Home API. Astro's shared API and legacy MQTT paths handle heating and power state. The Home API, heat-cut service, Influx collector and deployed dashboard/diagnostic paths have no identified dependency on a legacy click field for controls. | No migration restart identified. |

## PC service ownership

The current unit is a system service running as root. The PC compatibility change needs a one-time system restart on Silent. The rollback copy is at `/home/wass/.local/share/pc-button-compat/before.AFpb0X`. Restore `pc.js` and `specification.md` from that directory to `/home/wass/raspi/js/pc_control/` and restart the service again if rollback is needed.

For regular restarts without sudo, move PC Power to a user unit owned by `wass`. Lingering is already enabled. Give the user unit an explicit working directory or configure an absolute writable exception log path because the current relative path resolves under `/` when run by the system service. Check the daily log's ownership on the day of the switch. During the cutover, stop and disable the system unit before starting the user unit so only one process can command the PC socket. Verify the user unit receives PC socket state and stays active. Roll back by stopping and disabling the user unit, then enabling and starting the original system unit.

See the [payload audit notes](implementation.md#switch-compatibility-and-payload-audit) for the Zigbee2MQTT log comparison.
