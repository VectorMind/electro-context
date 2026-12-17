Status: Closed

Closed 2026-12-17: MQTT-to-UART command and STM32 readback verified. Reopen on demand.

# Office retro light recovery record

The initial documentation pass reviewed the ESP32 bridge at `a5fa3a73c85a1bbf817535117091d64b50460d84`, the STM32 dimmer at `e37c778c7301fdc99d0ff9cd5e183681047ba403` and the Home Automation startup handler. Recorded the source-derived protocol, channel behavior, recovery sequence and broker-migration proposal in the owning Home Automation checkout at `retro-light.md`.

Added the bridge's NFC-style SDD workflow, specification and dated plan in `ESP32Home/mqtt_serial`. The [implementation record](../../../../../../ESP32Home/mqtt_serial/.plans/2026/12/15/broker-dns/implementation.md) records the verified USB upload, build and flash backup. The Wi-Fi MAC read over USB matched the router's `esp32-539D00` entry. Silent observed a fresh MQTT startup message after upload and again after a USB reset with `silent.speedport.ip:1883` compiled into the firmware. The Atom forwarded a status request to UART. The STM32 did not reply during the check, so the channel and lamp checks remain open.

After reinstallation, Speedport still resolved `esp32-539d00.speedport.ip` to `10.0.0.134`. Silent received no ping or ARP reply there, found no matching MAC in its refreshed LAN neighbor table, and saw no Atom MQTT session or response to the dimmer status request. Power and Wi-Fi association at the installed location remain unverified.

On the next powered check, Silent had an established MQTT session from `10.0.0.134`. Published one non-retained `{"all":1000}` command at the owner's request. The fresh STM32 reply reported `alive:true` and eight channel values of `1000`. This verifies the installed MQTT-to-UART command and readback path. Physical lamp mapping and visible output were not observed remotely.
