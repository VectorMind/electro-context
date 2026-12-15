# Office retro light recovery

Restore MQTT brightness control after the broker move. The [Home Automation design note](../../../../../../HomeSmartMesh/home-automation/retro-light.md) records the current MQTT and UART contract, channel semantics and the recovery sequence. From the configured dev root it lives at `HomeSmartMesh/home-automation/retro-light.md`.

The first change belongs to [ESP32Home/mqtt_serial](https://github.com/ESP32Home/mqtt_serial). Build for the M5 Atom Lite and use `silent.speedport.ip:1883`, which resolves to Silent at `10.0.0.91` on the LAN. Verify resolution on the Atom. Preserve the existing STM32 protocol and intentional low-brightness startup followed by a server boost. The ESP32 checkout is `ESP32Home/mqtt_serial` and the dimmer checkout is `STM32Libs/f103_serial_dimmer` under the dev root. Keep the remote broker configuration proposal pending bench results.

The [firmware SDD plan](../../../../../../ESP32Home/mqtt_serial/.plans/2026/12/15/broker-dns/plan.md) tracks the build, upload and Atom-side checks.

## Exit checks

- [x] Record the ESP32 revision, build and available rollback artifact. Upload the ESP32 build with USB access at the bench.
- [x] Observe a fresh `esp/dimmer` startup publication and a successful reconnect using `silent.speedport.ip`.
- [x] Observe the STM32's eight-channel status. After the Atom reconnected in place, the STM32 confirmed all eight channels at 1000 with sync present.
- [ ] Verify and restore a single-channel change, map installed lamps to their channel numbers and verify a grouped scene. Record any legacy 800-to-3000 startup write.
- [ ] Decide which service owns retro-light startup brightness and scenes. Adapt the startup rule before exposing scene writes. Revisit remote broker migration after confirming the direct MQTT workflow.
