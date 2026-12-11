# Silent radio recovery evidence

On 2026-12-10, Silent initially enumerated only the Sonoff Zigbee coordinator on `/dev/ttyUSB0`. Zigbee2MQTT was active. OpenThread Border Router repeatedly tried the absent `/dev/ttyACM0`, and `wpan0` was absent. The UDP-to-MQTT tag bridge was active on port 4141. The Home API returned missing Bathroom temperature and humidity. The existing CH340 udev rule does not match these radios.

After the user reconnected the nRF52, it enumerated on `/dev/ttyACM0` as a Nordic Thread Co-Processor, VID:PID `1915:0000`. The router returned to active and created `wpan0`. Its journal recorded the leader transition at 20:09:26 CET and a child update response. Zigbee2MQTT and the tag bridge remained active. No tag environment reports arrived during the MQTT observation window. The latest recorded Bathroom `thingy02` environment report found in Silent's tag logs was February 18, 2026 at 16:31:31 CET. `thingy01` also reported on that date. A child response does not identify a Bathroom environment report.

The last six historical Bathroom reports arrived 30 seconds apart. The historical cadence gives a reference interval once the tag reconnects.

The Home Automation generator matches the Sonoff and Nordic by USB serial and interface, with an explicit physical-port option for replacement adapters lacking unique serials. It generated matching default and live-detected rules for both devices and rejected the Sonoff as a Thread selection. Both rules and the optional OTBR radio guard are staged on Silent under `~/.local/share/home-automation-radio/`. Activating the aliases and changing the root-owned service configuration requires interactive sudo. The investigation did not restart a working service or change any network credentials or device pairing.

After the user power-cycled the Bathroom Thingy by USB, Silent received a live `thread_tags/thingy02/env` report at 20:13:54 CET. The snapshot and app event stream both reported fresh temperature of 22.7 °C and relative humidity of 56.2%. Bathroom was the only tag observed during that capture. Zigbee2MQTT, OTBR and the tag bridge remained active.

## Raspi installer

The Raspi checkout on Silent uses the original `HomeSmartMesh/raspi` remote URL. It contains the exact udev rules, systemd guard, installer and runbook under `matter/silent-otbr/`. The installer verifies that each alias resolves to its expected USB serial link before changing service files, preserves the existing port options and backs up each changed file. Loading the aliases does not restart radio services. The live preflight passed. An isolated simulation exercised a successful install, repeat runs and restoration after an injected reload failure. The root step is `sudo python3 ~/raspi/matter/silent-otbr/install-radios.py`.

After the user ran the installer, the preflight found zero remaining file changes. The installed rule and guard matched their Raspi source files. `/dev/silent-zigbee` resolved to the Sonoff on `/dev/ttyUSB0`, and `/dev/silent-thread` resolved to the Nordic co-processor on `/dev/ttyACM0`. Both service configs use the aliases. Zigbee2MQTT, OTBR and the tag bridge remained running with the same restart counters. The Bathroom app reading at 20:22:24 CET was 22.7 °C and 54.6% relative humidity. The install backed up its prior files under `/var/backups/silent-radios-baxm43sn`.

GitHub redirects the Raspi checkout's old `HomeSmartMesh/raspi` origin to `HomeSmartMesh/home-automation`. Silent's four installer files are on shared `main` at `f06a1fb`. The local Home Automation checkout rebased onto that commit and merged the historical diagnosis into the installer documentation.
