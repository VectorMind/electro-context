"""Write README.md and project.yaml of each stored project in OneDrive/Projects. Used once, the files are edited by hand afterwards."""
import os, sys
P = os.path.expanduser('~/OneDrive/Projects')
WEB = 'https://homesmartmesh.github.io/'
T = {
'uwb-ranging': ('UWB ranging', 'UWB, nRF52, Zephyr', 'Distance and position measurements with Decawave DWM1001 and DW3000 boards, 2021.',
 [('captures/', 'UWB frames received over the serial console, May 2021. `putty.log` is an empty session'), ('edits/', 'Your changes to the Decawave and Zephyr examples, as files and as two patches. `rx_sniff` is your own sniffer example'), ('lib_cmd.txt, r2.0_cmd.txt', 'Command lists of the DWM1001 firmware library and of release 2.0')],
 [('examples', 'dev', 'Decawave/dwm1001-examples'), ('zephyr_examples', 'dev', 'foldedtoad/dwm1001'), ('vendor_kits', 'old_projects', 'sdk/decawave'), ('vendor_dw3000', 'old_projects', 'sdk/qorvo'), ('papers', 'drive_projects', 'Decawave')],
 [('Published article', WEB + 'protocols/ultrawideband/'), ('Your later code', 'https://github.com/nRFMesh/sdk-uwb-zephyr')],
 'Compare `edits` with `sdk-uwb-zephyr`. If that repository already does the same job, this project is done.'),
'thread-sensor-tag': ('Thread sensor tag', 'Thread, nRF52, power', 'Battery sensor for light, temperature, humidity and pressure with an nRF52840, 2021 to 2023.',
 [('recordings/', 'Current measurements with the Power Profiler Kit II and one packet capture, June 2023. The file names say what was tested'), ('edits/', 'Your changes to the Nordic SDK 2.0.0 and 4.1.0, and your MicroPython board definition'), ('firmware-builds/', 'Example firmware you built with SDK 4.1.0 in 2020 and 2021: CLI, NCP dongle and MQTT-SN publisher')],
 [('sdk_2_0_0', 'old_projects', 'sdk/nordic/nRF5_SDK_for_Thread_and_Zigbee_2.0.0_29775ac_current'), ('sdk_4_1_0', 'old_projects', 'sdk/nordic/nRF5_SDK_for_Thread_and_Zigbee_v4.1.0_32ce5f8.zip'), ('micropython', 'dev', 'micropython/micropython'), ('sniffer', 'dev', 'NordicSemiconductor/nRF-Sniffer-for-802.15.4'), ('parts_list', 'drive_projects', 'nrf52_thread_sensortag'), ('housing', 'onedrive', 'Models/nRF52_SensorTag')],
 [('Published article', WEB + 'microcontrollers/nrf52/thread_sensortag/'), ('Your later firmware', 'https://github.com/HomeSmartMesh/sdk-hsm-sensortag')],
 'Read the recordings with no parent in range. They show the tag draining the battery, the open problem of June 2023.'),
'matter-esp32': ('Matter on ESP32', 'Matter, ESP32', 'A copy of the Matter all-clusters example, adapted and built for an ESP32 in May 2021.',
 [('app/', 'Source and settings. The Wi-Fi name and password are removed from `sdkconfig`')],
 [('zap', 'dev', 'project-chip/zap'), ('run_log', 'drive_projects', 'Matter'), ('documents', 'onedrive', 'TechnicalDocs/Matter')],
 [('Published article', WEB + 'protocols/matter/')],
 'Start from a current Matter example. This one needs the `connectedhomeip` source of March 2021 (`1de2b73bb4`) around it and is useful only as a reference.'),
'gas-sensor': ('Gas sensor', 'gas sensing, ESP32', 'Smell recognition with the Bosch BME688: coffee, oil, good and bad air, 2023 to 2024.',
 [('ai-studio/', 'BME AI-Studio projects and one exported model. The two shortcuts point to places that no longer exist')],
 [('measurements', 'onedrive', 'Datasets/BME688_x8'), ('documents', 'onedrive', 'TechnicalDocs/BME688'), ('ai_studio', 'old_projects', 'sdk/bosch/bme-ai-studio-2.0.0'), ('devkit', 'old_projects', 'sdk/bosch/DevKit-HUZZAH32'), ('library', 'dev', 'boschsensortec/Bosch-BSEC2-Library')],
 [], 'Open one project in AI-Studio and point it to the measurements. They are in OneDrive, the old `D:` path in the shortcut is dead.'),
'thingy53-power': ('Thingy:53 power', 'nRF53, power', 'Current measurements of the Nordic Thingy:53, April 2023.',
 [('recordings/', 'Three Power Profiler recordings: the nRF5340 and the power management chip')],
 [('hardware_files', 'old_projects', 'sdk/nordic/thingy53-hardware-0.8.0'), ('documents', 'onedrive', 'TechnicalDocs/Thingy53')],
 [('Published notes', WEB + 'microcontrollers/nrf53/thingy53/'), ('Your firmware', 'https://github.com/HomeSmartMesh/sdk-hsm-thingy53')],
 'Nothing open is recorded. Keep as reference.'),
'zigbee-network': ('Zigbee network', 'Zigbee', 'Traces of your first Zigbee2MQTT installation, 2021 to 2022.',
 [('captures/', 'Pairing of an Ikea button, adapter buffer errors of June 2021, and a Eurotronic error of June 2022')],
 [('zigbee2mqtt', 'dev', 'Koenkk/zigbee2mqtt'), ('coordinator_firmware', 'dev', 'Koenkk/Z-Stack-firmware'), ('tools', 'old_projects', 'sdk/ti')],
 [('Published article', WEB + 'protocols/zigbee/')],
 'Current Zigbee work belongs to Home Automation in electro-context. Keep this as reference.'),
'nrf-esb': ('nRF radio protocol', 'nRF52', 'Diagrams for a custom radio protocol on Nordic Enhanced ShockBurst, 2017. An ancestor of Simple Mesh.',
 [('design/', 'One yEd graph and one presentation')], [],
 [('Published article', WEB + 'protocols/simple_mesh/'), ('Your code', 'https://github.com/nRFMesh/nRF52_Mesh')], 'Nothing open is recorded. Keep as reference.'),
'eagle-boards': ('Eagle boards', 'PCB, STM32', 'Circuit boards from 2015 to 2018: RF nodes and dongles for STM8 and STM32, servo and brushless motor controllers.',
 [('boards/', 'One folder per board, your parts library `MyLib`, `Gerbers` and `Orders`. `STM32RFNode_doNotUse` is named as a warning')],
 [('later_boards', 'dev', 'wassfila/STM32_IoT_Boards'), ('part_libraries', 'old_projects', 'sdk/eagle')],
 [], 'Convert a board to KiCad only when it needs a change. KiCad opens `.brd` and `.sch` files directly.'),
}
for id, (title, topics, what, files, paths, links, nxt) in T.items():
    d = f'{P}/{id}'; os.makedirs(d, exist_ok=True)
    t = f'# {title}\n\n{what}\n\n**State:** stored\n\n| Here | Content |\n| --- | --- |\n' + ''.join(f'| `{a}` | {b} |\n' for a, b in files)
    if paths: t += '\n[project.yaml](project.yaml) lists the related code, kits and documents outside this folder.\n'
    if links: t += '\n' + ''.join(f'- {a}: {b}\n' for a, b in links)
    t += f'\n## If you pick it up\n\n{nxt}\n'
    y = f'id: {id}\nstate: stored\ntopics: [{topics}]\n' + ''.join(f'{k}: {{root: {r}, path: "{p}"}}\n' for k, r, p in paths)
    for f, c in (('README.md', t), ('project.yaml', y)):
        if os.path.exists(f'{d}/{f}') and '--force' not in sys.argv: raise SystemExit(f'{d}/{f} exists')
        open(f'{d}/{f}', 'w', encoding='utf-8', newline='\n').write(c)
