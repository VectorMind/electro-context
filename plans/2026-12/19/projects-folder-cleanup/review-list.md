# What to do with each old folder

> **Not carried out.** On 2026-12-19 the owner declined the OneDrive archive and the deletion. The folders are sorted inside `C:\Projects` instead, see [the plan](plan.md). This list remains useful for sources, versions and which folders duplicate a zip.

One row per folder in `C:\Projects`, scanned on 2026-12-19: 513,985 files, 82.2 GB. Nothing has been moved or deleted. Change any proposal you disagree with.

| Proposal | Meaning | Size |
| --- | --- | ---: |
| **Keep** | Stays in `C:\Projects` | 39.7 GB |
| **Archive** | The vendor's original files move to OneDrive, because they may be hard to find again | 2.4 GB |
| **Delete** | Public downloads and unpacked copies. The source is in the table | 40.1 GB |

Your own files and your changes already have a checked second copy in `My Drive/Projects/old-projects`.

## Keep

| Folder | Size | Last change | Why |
| --- | ---: | --- | --- |
| `room_view_bot/yahboom-study` | 38.9 GB | 2025-10 | Yahboom robot material. **Your decision**, see below |
| `room_view_bot/ros_samples` | 606 MB | 2025-12 | ROS workspaces for the same robot |
| `NordicRF/nRF-Sniffer-for-802.15.4` | 3 MB | 2026-12 | Used this month. `NordicSemiconductor/nRF-Sniffer-for-802.15.4`, v0.8.0 |
| `eagle`, without `Eagle-Libraries-master` | 26 MB | 2018-06 | Your boards. Already copied, small enough to leave |
| Your files in `thread-tag`, `NordicRF/design`, `net_capture.log`, `putty.log` | 0.1 GB | 2023-06 | Already copied |

## Archive

| Files | Size | Last change | What it is |
| --- | ---: | --- | --- |
| Seven zips in `Decawave` | 2.1 GB | 2021-08 | MDEK1001 kit release 9 with its Raspberry Pi images, TREK1000, DW1000 and DWS3000 drivers, TDoA tag, Android app source |
| `Decawave/sources`, without the Git clones and the Android source | 239 MB | 2021-08 | DW3000 driver, TDoA tag source, host interface, board package |
| `Qorvo`, the zip and four PDFs | 46 MB | 2022-08 | DW3xxx and QM33 release XR6.0C with application notes |
| `Thingy53`, the two zips and the BME688 datasheet | 30 MB | 2023-04 | Hardware files 0.8.0 and firmware |

Decawave now belongs to Qorvo, so release 9 may no longer be offered. I compared the unpacked folders with these zips file by file. The zips contain everything, so the unpacked copies can go.

## Delete

| Folder | Size | Last change | Source and version |
| --- | ---: | --- | --- |
| `Decawave`, unpacked folders and one duplicate zip | 7.4 GB | 2019-11 | Same content as the archived zips |
| `Decawave/sources`, five Git clones | 255 MB | 2021-08 | `Decawave/dwm1001-examples`, `uwb-apps`, `uwb-core`, `uwb-dw1000`, and `foldedtoad/dwm1001`. Changes to the two `dwm1001` clones saved |
| `BME688` | 2.9 GB | 2024-01 | Bosch BME AI-Studio 2.0.0, DevKit files and three Bosch libraries. Your sensor projects are saved |
| `Qorvo` and `Thingy53`, unpacked folders | 175 MB | 2023-04 | Same content as the archived zips. Your recordings are saved |
| `connectedhomeip1` | 3.4 GB | 2021-05 | `project-chip/connectedhomeip`, 71c5019b8d |
| `connectedhomeip` | 2.3 GB | 2021-05 | Same repository, 1de2b73bb4 |
| `zephyrproject` | 3.1 GB | 2021-09 | `zephyrproject-rtos/zephyr` v2.7.0-rc1 with its modules |
| `zp` | 2.6 GB | 2021-05 | `zephyrproject-rtos/zephyr`, 757cd12e66, with its modules. One changed file saved |
| `NordicRF/RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha`, with its zip | 2.2 GB | 2020-04 | Nordic border router image |
| `NordicRF/nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8`, with its zip | 1.5 GB | 2021-02 | Nordic SDK. The three changed files are saved |
| `NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current` | 898 MB | 2018-12 | Nordic SDK. Five changed files and one new source file saved |
| `NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_org` | 784 MB | 2018-09 | Same SDK, unchanged |
| `NordicRF/nRF5_SDK_15.0.0_a53641a`, with its zip | 806 MB | 2018-03 | Nordic SDK, identical to its zip |
| `NordicRF/sdk-nrf`, `pylink`, `jLink`, nRF Connect setup | 269 MB | 2021-02 | `nrfconnect/sdk-nrf`, `square/pylink`, SEGGER and Nordic downloads |
| `ESP32/arduino-esp32` | 2.6 GB | 2024-03 | `espressif/arduino-esp32`, 1.0.5-rc4 |
| `ESP32/1.28inch_ESP32-2424S012`, with its zip | 0.5 GB | 2024-02 | Display maker's demo package |
| `ESP32/S3-Wall-LCD-TFT` | 336 MB | 2024-02 | Display maker's package for the ESP32-4848S040 |
| `ESP32/T5-Ink-Screen-Series` | 345 MB | 2024-03 | `Xinyuan-LilyGO/T5-Ink-Screen-Series`, fce4695. Two changed files saved |
| `ESP32/chip` | 318 MB | 2021-05 | Your Matter project. Source saved, the rest is build output |
| `ESP32`, other clones | 135 MB | 2024-03 | `TFT_eSPI_ttgo_t-display` (yours, pushed), `TTGO-T-Display`, `TTGO-TS`, `OpenWeather`, `epd-library-arduino`, `esphome`, `platform-espressif32` |
| `stm/STM32CubeF4` | 1.5 GB | 2020-11 | `STMicroelectronics/STM32CubeF4` v1.25.2 |
| `stm`, the rest | 1.3 GB | 2021-10 | ST USB audio example 1.0.0, stm32duino tools and cores, two public examples, STM32H747 PDFs |
| `VectorMind/tesseract-test` | 1.4 GB | 2023-05 | `VectorMind/tesseract-test`, pushed. Mostly a Python environment. One change and one image saved |
| `zap` | 869 MB | 2021-02 | `project-chip/zap`, 12f922c |
| `micropython` | 863 MB | 2021-08 | `micropython/micropython`, d87f42b0e. Your board definition is saved |
| `thread-tag`, clones only | 732 MB | 2023-06 | `openthread/openthread`, `openthread/ot-br-posix`, radio driver, `Adafruit_MS8607` |
| `zigbee` | 455 MB | 2022-06 | `Koenkk/zigbee2mqtt` 1.16.2, its website, `Z-Stack-firmware`, cc2538-bsl. **See the note** |
| `eagle/Eagle-Libraries-master` | 66 MB | 2010-01 | Public Eagle part library |
| `kicad` | 37 MB | 2020-09 | SparkFun and Digi-Key KiCad libraries |
| `platform-nordicnrf52`, `platform-espressif32` | 38 MB | 2021-02 | `platformio`, d2e27c6 and e542df1 |
| `webrtc` | 1 MB | 2021-04 | `pfertyk/webrtc-working-example`, 72cf0bc |

**Note on `zigbee`.** `zigbee2mqtt/data/configuration.yaml` holds the key and password of the old 2020 network. I left it out of the copy. Delete it with the folder, unless you still need that network.

## Your decisions

| # | Question | Proposal |
| --- | --- | --- |
| 1 | Is the Delete table right? | Yes. With the archive moved to OneDrive this frees 42.5 GB |
| 2 | What happens to the 38.9 GB of Yahboom material? | Keep it while you work with the robot |
| 3 | Which projects get a manifest? | Rovi only. The others get one when you work on them again |
| 4 | Are the Eagle boards converted to KiCad? | No. Convert a board when you need to change it |

## How sure this is

- Clones were checked with Git: no unpushed commits, and every changed or extra file was reviewed.
- Vendor folders with a zip were compared by size and checksum.
- For vendor folders without a zip I looked for files changed later than the rest. An edit made on the day of the download would be missed there. This applies to `ESP32/S3-Wall-LCD-TFT`, `stm/STM32_Examples`, `BME688/DevKit-HUZZAH32` and `zigbee/cc2538-bsl-master`.
