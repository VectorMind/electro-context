"""One table for every folder of the old C:\\Projects. relocate.py acts on it, build_guide.py describes by it.

Roots: dev = C:/dev (repositories of others were moved on to C:/dev/public), projects = ~/OneDrive/Projects, sdk = C:/Projects/sdk
Rows run in order. A row that names a whole old folder comes after the rows that take things out of it.
"""
# Standalone public or own repositories: (old path, owner/repository, topics, what it is[, folder name])
DEV = [
 ("BME688/BME68x-Sensor-API", "boschsensortec/BME68x-Sensor-API", "gas sensing", "Bosch C driver for the BME688"),
 ("BME688/Bosch-BME68x-Library", "boschsensortec/Bosch-BME68x-Library", "gas sensing, Arduino", "Bosch Arduino library"),
 ("BME688/Bosch-BSEC2-Library", "boschsensortec/Bosch-BSEC2-Library", "gas sensing, Arduino", "Bosch library for trained gas models"),
 ("Decawave/sources/dwm1001-examples", "Decawave/dwm1001-examples", "UWB, nRF52", "Decawave examples with their own nRF5 SDK 14.2. **Holds your changes** and your `rx_sniff` example"),
 ("Decawave/sources/dwm1001", "foldedtoad/dwm1001", "UWB, Zephyr", "Zephyr examples for the DWM1001. **Holds your changes**"),
 ("Decawave/sources/uwb-apps", "Decawave/uwb-apps", "UWB", "Decawave Mynewt apps"),
 ("Decawave/sources/uwb-core", "Decawave/uwb-core", "UWB", "Decawave Mynewt core"),
 ("Decawave/sources/uwb-dw1000", "Decawave/uwb-dw1000", "UWB", "Decawave Mynewt DW1000 driver"),
 ("ESP32/OpenWeather", "Bodmer/OpenWeather", "ESP32, displays", "Weather client for Arduino"),
 ("ESP32/T5-Ink-Screen-Series", "Xinyuan-LilyGO/T5-Ink-Screen-Series", "ESP32, displays", "LilyGO e-paper boards. **Holds two changes of yours**"),
 ("ESP32/TFT_eSPI_ttgo_t-display", "ESP32Home/TFT_eSPI_ttgo_t-display", "ESP32, displays", "**Your fork** of the display library, pushed"),
 ("ESP32/TTGO-T-Display", "Xinyuan-LilyGO/TTGO-T-Display", "ESP32, displays", "LilyGO T-Display examples"),
 ("ESP32/TTGO-TS", "LilyGO/TTGO-TS", "ESP32, displays", "LilyGO TS board examples"),
 ("ESP32/arduino-esp32", "espressif/arduino-esp32", "ESP32, Arduino", "Espressif Arduino core 1.0.5"),
 ("ESP32/epd-library-arduino", "soonuse/epd-library-arduino", "ESP32, displays", "E-paper library"),
 ("ESP32/esphome", "esphome/esphome", "ESP32", "ESPHome, March 2024"),
 ("ESP32/platform-espressif32", "platformio/platform-espressif32", "ESP32, PlatformIO", "PlatformIO platform 6.5.0"),
 ("platform-espressif32", "platformio/platform-espressif32", "ESP32, PlatformIO", "Same repository at 1.12.4", "platform-espressif32-v1.12"),
 ("platform-nordicnrf52", "platformio/platform-nordicnrf52", "nRF52, PlatformIO", "PlatformIO platform for nRF52"),
 ("zap", "project-chip/zap", "Matter, Zigbee", "Cluster configuration tool for Matter and Zigbee"),
 ("NordicRF/nRF-Sniffer-for-802.15.4", "NordicSemiconductor/nRF-Sniffer-for-802.15.4", "Thread, Zigbee, sniffer", "Nordic sniffer 0.8.0, used in December 2026"),
 ("NordicRF/pylink", "square/pylink", "J-Link", "Python interface for J-Link"),
 ("micropython", "micropython/micropython", "nRF52, MicroPython", "MicroPython 1.14. **Holds your board** `thread_sensor_tag`"),
 ("thread-tag/Adafruit_MS8607", "adafruit/Adafruit_MS8607", "sensors, Arduino", "Pressure and humidity sensor library"),
 ("thread-tag/nRF-IEEE-802.15.4-radio-driver", "NordicSemiconductor/nRF-IEEE-802.15.4-radio-driver", "Thread, Zigbee, nRF52", "Nordic radio driver"),
 ("thread-tag/openthread", "openthread/openthread", "Thread", "OpenThread, February 2021"),
 ("thread-tag/ot-br-posix", "openthread/ot-br-posix", "Thread", "OpenThread border router, November 2022"),
 ("zigbee/Z-Stack-firmware", "Koenkk/Z-Stack-firmware", "Zigbee", "Coordinator firmware for TI chips, with unpacked hex files"),
 ("zigbee/zigbee2mqtt", "Koenkk/zigbee2mqtt", "Zigbee", "Zigbee2MQTT 1.16.2. Its `data` folder holds the key of your 2020 network. Do not push or sync it"),
 ("zigbee/zigbee2mqtt.io", "Koenkk/zigbee2mqtt.io", "Zigbee", "Zigbee2MQTT website, January 2021"),
 ("kicad/SparkFun-KiCad-Libraries", "sparkfun/SparkFun-KiCad-Libraries", "PCB", "SparkFun parts for KiCad"),
 ("kicad/digikey-kicad-library", "Digi-Key/digikey-kicad-library", "PCB", "Digi-Key parts for KiCad"),
 ("eagle/STM32_IoT_Boards", "wassfila/STM32_IoT_Boards", "PCB, STM32", "**Your boards**, pushed"),
 ("stm/STM32CubeF4", "STMicroelectronics/STM32CubeF4", "STM32", "ST package for the F4, 1.25.2"),
 ("stm/STM32F4_USB_MICROPHONE", "iliasam/STM32F4_USB_MICROPHONE", "STM32, audio", "USB microphone example"),
 ("stm/stm32-i2s-examples", "afiskon/stm32-i2s-examples", "STM32, audio", "I2S examples"),
 ("stm/_packages-tool-stm32duino", "stm32duino/Arduino_Tools", "STM32, Arduino", "stm32duino tools 1.4.0"),
 ("stm/packages-framework-arduinoststm32", "stm32duino/Arduino_Core_STM32", "STM32, Arduino", "stm32duino core 1.9.0"),
 ("stm/packages-tool-stm32duino", "rogerclarkmelbourne/Arduino_STM32", "STM32, Arduino", "Roger Clark's older STM32 core"),
 ("stm/platforms-ststm32", "platformio/platform-ststm32", "STM32, PlatformIO", "PlatformIO platform 8.1.0"),
 ("webrtc/webrtc-working-example", "pfertyk/webrtc-working-example", "WebRTC", "Small WebRTC demo"),
]
# Removed, because the same content is public or stays in a zip: (old path, where to get it again)
DELETE = [
 ("zephyrproject", "`zephyrproject-rtos/zephyr` at `42fccba48f` (2.7.0-rc1). `west update` brings its modules"),
 ("zp", "`zephyrproject-rtos/zephyr` at `757cd12e66` (April 2021). Your one change is in `unsorted/edits`"),
 ("connectedhomeip", "`project-chip/connectedhomeip` at `1de2b73bb4` (March 2021)"),
 ("connectedhomeip1", "`project-chip/connectedhomeip` at `71c5019b8d` (February 2021)"),
 ("NordicRF/sdk-nrf", "`nrfconnect/sdk-nrf` at `c584ab6b` (1.5 development version)"),
 ("NordicRF/nRF5_SDK_15.0.0_a53641a", "developer.nordicsemi.com, `nRF5_SDK/nRF5_SDK_v15.x.x/nRF5_SDK_15.0.0_a53641a.zip`. Link tested"),
 ("NordicRF/nRF5SDK1500a53641a.zip", "Same download. The online file has the same size"),
 ("NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_org", "Unchanged twin of `sdk/nordic/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current`"),
 ("NordicRF/nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8", "Its zip in `sdk/nordic`"),
 ("NordicRF/RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha", "Its zip in `sdk/nordic`"),
 ("NordicRF/jLink", "segger.com. 2017 version"),
 ("NordicRF/nrfconnectsetup361ia32.exe", "nordicsemi.com, nRF Connect for Desktop. 2021 version"),
 ("Decawave/v9", "Its zip in `sdk/decawave`"),
 ("Decawave/trek1000", "Its zip in `sdk/decawave`"),
 ("Decawave/DWM1001_TDoA_TAG_1_3", "Its zip in `sdk/decawave`"),
 ("Decawave/dw1000_api_rev2p14", "Its zip in `sdk/decawave`"),
 ("Decawave/sources/android_DRTLS_Manager_source_R2.0", "Its zip in `sdk/decawave`"),
 ("Qorvo/DW3xxx_XR6.0C_24Feb2022", "Its zip in `sdk/qorvo`"),
 ("ESP32/chip/build", "Build output"),
]
# Vendor kits that stay, in one place: (old path, new path under sdk, topics, what it is)
SDK = [
 ("BME688/bme_ai-studio-v2-0-0-win", "bosch/bme-ai-studio-2.0.0", "gas sensing", "BME AI-Studio for Windows, runs without installation"),
 ("BME688/bme_ai-studio-v2-0-0-win.zip", "bosch/bme-ai-studio-2.0.0.zip", "gas sensing", "Original download of it"),
 ("BME688/DevKit-HUZZAH32", "bosch/DevKit-HUZZAH32", "gas sensing, ESP32", "Firmware and files for the BME688 development kit"),
 ("Thingy53/bst-bme688-ds000.pdf", "bosch/bst-bme688-ds000.pdf", "gas sensing", "BME688 datasheet"),
 ("Thingy53/2022-08-03-precompiled-application-firmware", "nordic/thingy53-firmware-2022-08-03", "nRF53", "Thingy:53 firmware"),
 ("Thingy53/2022-08-03-precompiled-application-firmware.zip", "nordic/thingy53-firmware-2022-08-03.zip", "nRF53", "Original download of it"),
 ("Thingy53/thingy53---hardware-files-0_8_0", "nordic/thingy53-hardware-0.8.0", "nRF53, PCB", "Thingy:53 schematics and layout"),
 ("Thingy53/thingy53---hardware-files-0_8_0.zip", "nordic/thingy53-hardware-0.8.0.zip", "nRF53, PCB", "Original download of it"),
 ("NordicRF/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current", "nordic/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current", "nRF52, Thread, Zigbee", "Nordic SDK 2.0.0. **Holds your changes** for the sensor tag. No download link found"),
 ("NordicRF/nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8.zip", "nordic/nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8.zip", "nRF52, Thread, Zigbee", "Nordic SDK 4.1.0. No download link found"),
 ("NordicRF/RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha.zip", "nordic/RaspPi_OT_Border_Router_Demo_v4.1.0-1.alpha.zip", "Thread", "Raspberry Pi border router image for it. No download link found"),
 ("NordicRF/PPK2_User_Guide_20210226.pdf", "nordic/PPK2_User_Guide_20210226.pdf", "power", "Power Profiler Kit II guide"),
 ("Decawave", "decawave", "UWB", "Kits MDEK1001 and TREK1000, drivers, TDoA tag, Android app, as zips. `sources` holds the unpacked code"),
 ("Qorvo", "qorvo", "UWB", "DW3xxx and QM33 release XR6.0C with application notes"),
 ("zigbee/cc2538-bsl-master", "ti/cc2538-bsl-master", "Zigbee", "Boot loader script for TI chips"),
 ("zigbee/cc2538-bsl-master.zip", "ti/cc2538-bsl-master.zip", "Zigbee", "Original download of it"),
 ("zigbee/flash-programmer-1.12.8.zip", "ti/flash-programmer-1.12.8.zip", "Zigbee", "TI flash programmer"),
 ("zigbee/ZBOSS_Datasheet_v1.5.pdf", "dsr/ZBOSS_Datasheet_v1.5.pdf", "Zigbee", "ZBOSS stack datasheet"),
 ("eagle/Eagle-Libraries-master", "eagle/Eagle-Libraries-master", "PCB", "Public Eagle part libraries"),
 ("eagle/Eagle-Libraries-master.zip", "eagle/Eagle-Libraries-master.zip", "PCB", "Original download of it"),
 ("ESP32/1.28inch_ESP32-2424S012", "display-boards/1.28inch_ESP32-2424S012", "ESP32, displays", "Demo package for the round 1.28 inch board"),
 ("ESP32/1.28inch_ESP32-2424S012.zip", "display-boards/1.28inch_ESP32-2424S012.zip", "ESP32, displays", "Original download of it"),
 ("ESP32/S3-Wall-LCD-TFT", "display-boards/S3-Wall-LCD-TFT", "ESP32, displays", "Demo package for the 4 inch ESP32-4848S040"),
 ("stm/STM32_Examples", "st/STM32_Examples", "STM32, audio", "ST USB audio streaming example 1.0.0"),
 ("stm/STM32H747", "st/STM32H747", "STM32", "STM32H747 board and ST-Link PDFs"),
]
# The owner's own work: (old path, new path under projects). What is left of a mixed folder is the owner's
PROJECTS = [
 ("Decawave/sources/lib_cmd.txt", "uwb-ranging/lib_cmd.txt"), ("Decawave/sources/r2.0_cmd.txt", "uwb-ranging/r2.0_cmd.txt"),
 ("ESP32/chip", "matter-esp32/app"), ("NordicRF/design", "nrf-esb/design"),
 ("net_capture.log", "uwb-ranging/captures/net_capture.log"), ("putty.log", "uwb-ranging/captures/putty.log"),
 ("BME688/samples_projects", "gas-sensor/ai-studio"), ("BME688/BME688_x8 - Datasets.lnk", "gas-sensor/ai-studio/BME688_x8 - Datasets.lnk"), ("BME688/Doc-BME688.lnk", "gas-sensor/ai-studio/Doc-BME688.lnk"), ("Thingy53/current-scope", "thingy53-power/recordings"),
 ("thread-tag", "thread-sensor-tag/recordings"), ("zigbee", "zigbee-network/captures"), ("eagle", "eagle-boards/boards"),
]
# Copies of the owner's edits, from the safety copy. The edited trees keep them too: (start of path, new path under projects)
COPIES = [("Decawave/", "uwb-ranging/edits"), ("NordicRF/nRF5", "thread-sensor-tag/edits"), ("micropython/", "thread-sensor-tag/edits"), ("ESP32/S3-Wall", "unsorted/edits"),
          ("patches/Decawave-", "uwb-ranging/edits"), ("patches/nRF5_SDK", "thread-sensor-tag/edits"), ("patches/ESP32-T5", "unsorted/edits"), ("patches/zigbee-", "unsorted/edits"), ("patches/zp-", "unsorted/edits")]
NOT_COPIED = ["Decawave/sources/lib_cmd.txt", "Decawave/sources/r2.0_cmd.txt"]
STAY = [("room_view_bot", "ROS, robot", "Yahboom robot material and ROS workspaces for Rovi")]
EMPTY = ["BME688", "ESP32/matter", "ESP32", "NordicRF", "stm", "Thingy53", "kicad", "webrtc"]
