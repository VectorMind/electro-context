"""One table for the new layout of C:\\Projects. relocate.py moves by it, build_guide.py describes by it.

Rows run in order. A row that names a whole old folder comes after the rows that take things out of it.
(new path, old path, topics, what it is)
"""
MOVES = [
 # --- clones: public Git repositories, flat, with a date where two copies exist
 ("clones/BME68x-Sensor-API", "BME688/BME68x-Sensor-API", "gas sensing", "Bosch C driver for the BME688"),
 ("clones/Bosch-BME68x-Library", "BME688/Bosch-BME68x-Library", "gas sensing, Arduino", "Bosch Arduino library"),
 ("clones/Bosch-BSEC2-Library", "BME688/Bosch-BSEC2-Library", "gas sensing, Arduino", "Bosch library for trained gas models"),
 ("clones/dwm1001-examples", "Decawave/sources/dwm1001-examples", "UWB", "Decawave examples with their own nRF5 SDK 14.2. Holds changes and an `rx_sniff` example of yours"),
 ("clones/dwm1001-zephyr", "Decawave/sources/dwm1001", "UWB, Zephyr", "foldedtoad's Zephyr examples for the DWM1001. Holds changes of yours"),
 ("clones/uwb-apps", "Decawave/sources/uwb-apps", "UWB", "Decawave Mynewt apps"),
 ("clones/uwb-core", "Decawave/sources/uwb-core", "UWB", "Decawave Mynewt core"),
 ("clones/uwb-dw1000", "Decawave/sources/uwb-dw1000", "UWB", "Decawave Mynewt DW1000 driver"),
 ("clones/OpenWeather", "ESP32/OpenWeather", "ESP32, displays", "Weather client for Arduino"),
 ("clones/T5-Ink-Screen-Series", "ESP32/T5-Ink-Screen-Series", "ESP32, displays", "LilyGO e-paper boards. Holds two small changes of yours"),
 ("clones/TFT_eSPI_ttgo_t-display", "ESP32/TFT_eSPI_ttgo_t-display", "ESP32, displays", "Your ESP32Home fork of the display library, pushed"),
 ("clones/TTGO-T-Display", "ESP32/TTGO-T-Display", "ESP32, displays", "LilyGO T-Display examples"),
 ("clones/TTGO-TS", "ESP32/TTGO-TS", "ESP32, displays", "LilyGO TS board examples"),
 ("clones/arduino-esp32", "ESP32/arduino-esp32", "ESP32, Arduino", "Espressif Arduino core 1.0.5"),
 ("clones/epd-library-arduino", "ESP32/epd-library-arduino", "ESP32, displays", "E-paper library"),
 ("clones/esphome", "ESP32/esphome", "ESP32", "ESPHome 2023.12"),
 ("clones/platform-espressif32-v6.5", "ESP32/platform-espressif32", "ESP32, PlatformIO", "PlatformIO platform, 6.5.0"),
 ("clones/platform-espressif32-v1.12", "platform-espressif32", "ESP32, PlatformIO", "PlatformIO platform, 1.12.4"),
 ("clones/platform-nordicnrf52", "platform-nordicnrf52", "nRF52, PlatformIO", "PlatformIO platform for nRF52"),
 ("clones/connectedhomeip-2021-05", "connectedhomeip", "Matter", "Matter source, May 2021"),
 ("clones/connectedhomeip-2021-02", "connectedhomeip1", "Matter, nRF52", "Matter source, February 2021, with an nRF lighting build"),
 ("clones/zap", "zap", "Matter, Zigbee", "Cluster configuration tool for Matter and Zigbee"),
 ("clones/nRF-Sniffer-for-802.15.4", "NordicRF/nRF-Sniffer-for-802.15.4", "Thread, Zigbee, sniffer", "Nordic sniffer 0.8.0, used in December 2026"),
 ("clones/pylink", "NordicRF/pylink", "J-Link", "Python interface for J-Link"),
 ("clones/sdk-nrf", "NordicRF/sdk-nrf", "nRF52, Zephyr", "nRF Connect SDK 1.5 development version, without its modules"),
 ("clones/micropython", "micropython", "nRF52, MicroPython", "MicroPython 1.14. Holds your board `thread_sensor_tag`"),
 ("clones/Adafruit_MS8607", "thread-tag/Adafruit_MS8607", "sensors, Arduino", "Pressure and humidity sensor library"),
 ("clones/nRF-IEEE-802.15.4-radio-driver", "thread-tag/nRF-IEEE-802.15.4-radio-driver", "Thread, Zigbee, nRF52", "Nordic radio driver"),
 ("clones/openthread", "thread-tag/openthread", "Thread", "OpenThread, February 2021"),
 ("clones/ot-br-posix", "thread-tag/ot-br-posix", "Thread", "OpenThread border router, 2023"),
 ("clones/Z-Stack-firmware", "zigbee/Z-Stack-firmware", "Zigbee", "Coordinator firmware for TI chips, with unpacked hex files"),
 ("clones/zigbee2mqtt", "zigbee/zigbee2mqtt", "Zigbee", "Zigbee2MQTT 1.16.2. Its `data` folder holds an old network key"),
 ("clones/zigbee2mqtt.io", "zigbee/zigbee2mqtt.io", "Zigbee", "Zigbee2MQTT website, 2021"),
 ("clones/SparkFun-KiCad-Libraries", "kicad/SparkFun-KiCad-Libraries", "PCB", "SparkFun parts for KiCad"),
 ("clones/digikey-kicad-library", "kicad/digikey-kicad-library", "PCB", "Digi-Key parts for KiCad"),
 ("clones/STM32CubeF4", "stm/STM32CubeF4", "STM32", "ST package for the F4, 1.25.2"),
 ("clones/STM32F4_USB_MICROPHONE", "stm/STM32F4_USB_MICROPHONE", "STM32, audio", "USB microphone example"),
 ("clones/stm32-i2s-examples", "stm/stm32-i2s-examples", "STM32, audio", "I2S examples"),
 ("clones/Arduino_Tools", "stm/_packages-tool-stm32duino", "STM32, Arduino", "stm32duino tools 1.4.0"),
 ("clones/Arduino_Core_STM32", "stm/packages-framework-arduinoststm32", "STM32, Arduino", "stm32duino core 1.9.0"),
 ("clones/Arduino_STM32", "stm/packages-tool-stm32duino", "STM32, Arduino", "Roger Clark's older STM32 core"),
 ("clones/platform-ststm32", "stm/platforms-ststm32", "STM32, PlatformIO", "PlatformIO platform, 8.1.0"),
 ("clones/webrtc-working-example", "webrtc/webrtc-working-example", "WebRTC", "Small WebRTC demo"),
 ("clones/zephyr-2.7", "zephyrproject", "Zephyr, Thread", "Zephyr workspace 2.7.0-rc1 with all modules. Move only as a whole"),
 ("clones/zephyr-2021-05", "zp/zephyrproject", "Zephyr, STM32, audio", "Zephyr workspace of May 2021 with all modules. Holds one change of yours. Move only as a whole"),
 # --- work: what you made
 ("work/uwb-ranging/lib_cmd.txt", "Decawave/sources/lib_cmd.txt", "UWB", "Your command notes"),
 ("work/uwb-ranging/r2.0_cmd.txt", "Decawave/sources/r2.0_cmd.txt", "UWB", "Your command notes"),
 ("work/matter-esp32", "ESP32/chip", "Matter, ESP32", "Your copy of the Matter all-clusters example, with settings and build output"),
 ("work/nrf-diagrams", "NordicRF/design", "nRF52", "ESB diagrams, 2017"),
 ("work/tesseract-test", "VectorMind/tesseract-test", "computer vision", "Your text detection tests, a pushed repository"),
 ("work/logs-2021/net_capture.log", "net_capture.log", "unsorted", "Network capture, May 2021"),
 ("work/logs-2021/putty.log", "putty.log", "unsorted", "Serial console log, May 2021"),
 # --- vendor: downloads, one folder per supplier
 ("vendor/bosch/bme-ai-studio-2.0.0", "BME688/bme_ai-studio-v2-0-0-win", "gas sensing", "BME AI-Studio for Windows, unpacked, runs without installation"),
 ("vendor/bosch/bme-ai-studio-2.0.0.zip", "BME688/bme_ai-studio-v2-0-0-win.zip", "gas sensing", "Original download of it"),
 ("vendor/bosch/DevKit-HUZZAH32", "BME688/DevKit-HUZZAH32", "gas sensing, ESP32", "Firmware and files for the BME688 development kit"),
 ("vendor/bosch/bst-bme688-ds000.pdf", "Thingy53/bst-bme688-ds000.pdf", "gas sensing", "BME688 datasheet"),
 ("vendor/nordic/thingy53-firmware-2022-08-03", "Thingy53/2022-08-03-precompiled-application-firmware", "nRF53", "Thingy:53 firmware"),
 ("vendor/nordic/thingy53-firmware-2022-08-03.zip", "Thingy53/2022-08-03-precompiled-application-firmware.zip", "nRF53", "Original download of it"),
 ("vendor/nordic/thingy53-hardware-0.8.0", "Thingy53/thingy53---hardware-files-0_8_0", "nRF53, PCB", "Thingy:53 schematics and layout"),
 ("vendor/nordic/thingy53-hardware-0.8.0.zip", "Thingy53/thingy53---hardware-files-0_8_0.zip", "nRF53, PCB", "Original download of it"),
 ("vendor/segger/jLink", "NordicRF/jLink", "J-Link", "J-Link download, 2017"),
 ("vendor/nordic/sdk", "NordicRF", "nRF52, Thread, Zigbee", "nRF5 SDKs 15.0, Thread and Zigbee 2.0 and 4.1, border router image, setup, power profiler guide"),
 ("vendor/qorvo/decawave", "Decawave", "UWB", "Decawave kits MDEK1001 and TREK1000, drivers, TDoA tag, Android app, with the original zips"),
 ("vendor/qorvo/dw3000", "Qorvo", "UWB", "DW3xxx and QM33 release XR6.0C with application notes"),
 ("vendor/ti/cc2538-bsl-master", "zigbee/cc2538-bsl-master", "Zigbee", "Boot loader script for TI chips"),
 ("vendor/ti/cc2538-bsl-master.zip", "zigbee/cc2538-bsl-master.zip", "Zigbee", "Original download of it"),
 ("vendor/ti/flash-programmer-1.12.8.zip", "zigbee/flash-programmer-1.12.8.zip", "Zigbee", "TI flash programmer"),
 ("vendor/dsr/ZBOSS_Datasheet_v1.5.pdf", "zigbee/ZBOSS_Datasheet_v1.5.pdf", "Zigbee", "ZBOSS stack datasheet"),
 ("vendor/eagle-libraries/Eagle-Libraries-master", "eagle/Eagle-Libraries-master", "PCB", "Public Eagle part libraries"),
 ("vendor/eagle-libraries/Eagle-Libraries-master.zip", "eagle/Eagle-Libraries-master.zip", "PCB", "Original download of it"),
 ("vendor/display-boards", "ESP32", "ESP32, displays", "Demo packages for the 1.28 inch ESP32-2424S012 and the 4 inch ESP32-4848S040"),
 ("vendor/st", "stm", "STM32, audio", "USB audio streaming example and STM32H747 PDFs"),
 # --- work: what is left of a mixed folder is yours
 ("work/gas-sensor", "BME688", "gas sensing", "BME AI-Studio projects: coffee, oil, air. Two shortcuts to the datasets on `D:`, which this computer does not have, and to the documents"),
 ("work/thingy53-power", "Thingy53", "nRF53, power", "Power recordings of the Thingy:53, April 2023"),
 ("work/thread-sensor-tag", "thread-tag", "Thread, nRF52, power", "Power recordings and a packet capture of your sensor tag, June 2023"),
 ("work/zigbee-captures", "zigbee", "Zigbee", "Pairing capture and Zigbee2MQTT error logs"),
 ("work/eagle-boards", "eagle", "PCB, STM32", "Your boards, parts library, Gerbers and orders from 2015 to 2018. `STM32_IoT_Boards` inside is its own pushed repository"),
]
# Stays where it is
STAY = [("room_view_bot", "ROS, robot", "Yahboom robot material and ROS workspaces for Rovi. Left in place as you decided")]
# Old folders that are empty afterwards
EMPTY = ["ESP32/matter", "kicad", "webrtc", "zp", "VectorMind"]
# Your edits inside clones and SDKs are copied, so the trees they belong to stay whole
COPIES = [("work/uwb-ranging/edits", ["Decawave/"]), ("work/thread-sensor-tag/edits", ["NordicRF/nRF5", "micropython/"]),
          ("work/small-edits", ["ESP32/S3-Wall"])]
PATCHES = {"work/uwb-ranging/edits": ["Decawave-sources-dwm1001-examples", "Decawave-sources-dwm1001"],
           "work/thread-sensor-tag/edits": ["nRF5_SDK_Thread_Zigbee_2.0.0_29775ac"],
           "work/small-edits": ["ESP32-T5-Ink-Screen-Series", "zigbee-zigbee2mqtt.io", "zp-zephyrproject-zephyr"]}
NOT_COPIED = ["Decawave/sources/lib_cmd.txt", "Decawave/sources/r2.0_cmd.txt"]     # moved, so no second copy here
