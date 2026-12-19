# Closed plans

| Packet | Result |
| --- | --- |
| [Old Projects folder cleanup](2026-12/19/projects-folder-cleanup/plan.md) | [Done](2026-12/19/projects-folder-cleanup/implementation.md). Own work is in `OneDrive/Projects` with a refurbishing workflow, repositories of others in `C:\dev\public`, vendor kits in `C:\Projects\sdk`. Old SDKs deleted. |
| [Workspace follow-ups](2026-12/19/workspace-follow-ups/plan.md) | [Done](2026-12/19/workspace-follow-ups/implementation.md). Media Library and Home Webapp on Silent run from clean checkouts, `.agents` is retired, private-documents works with evidence-engine. |
| [Workspace architecture](2026-12/19/workspace-architecture/plan.md) | [Structure agreed](2026-12/19/workspace-architecture/implementation.md). Whale CAD source moved to model-projects and rebuilt identically. Four repositories committed and pushed. |
| [Window contact history and emergency heating setback](2026-12/12/window-heating-protection/plan.md) | [Contact history](2026-12/12/window-heating-protection/implementation.md#closed-2026-12-18) live. Temperature-based window detection parked and turned off, with notes in the [spec](../projects/home-automation/spec.md#window-contacts-and-emergency-setback). Automatic setback not built. |
| [Living Room Shelly valve](2026-12/18/living-shelly-valve/plan.md) | [Deployed and verified](2026-12/18/living-shelly-valve/implementation.md), with the InfluxDB field type migration. |
| [Silent user service cutover](2026-12/13/silent-service-priorities/plan.md) | [Completed](2026-12/13/silent-service-priorities/implementation.md#cutover-on-2026-12-18) for Heat Cut, Astro, Bathroom and PC Power. Window check passed. |
| [NFC reader V2 battery prototype](2026-12/14/nfc-reader-v2/plan.md) | [Enclosure ready to print](2026-12/14/nfc-reader-v2/implementation.md). Remaining bench and fit checks dropped. Reopen on demand. |
| [Office PC button](2026-12/16/pc-button/plan.md) | [ON-only rule](2026-12/16/pc-button/implementation.md) deployed and replay-verified. Physical press checks dropped; reopen if presses go missing again. |
| [Retro curve phone trial](2026-12/15/retro-curve/plan.md) | [Working](2026-12/15/retro-curve/implementation.md) on the Galaxy with 0.8.5. Reopen on demand. |
| [Office retro light recovery](2026-12/15/retro-light/plan.md) | [MQTT-to-UART command and STM32 readback verified](2026-12/15/retro-light/implementation.md). Reopen on demand. |
| [Balcony window contact recovery](2026-12/15/balcony-window-contacts/plan.md) | Balcony left reported a real contact change on December 17. Remaining spare tests dropped. |
| [Zigbee reporting assessment](2026-12/13/zigbee-reporting/plan.md) | Inventory complete. Report-only monitoring lives in Home Automation's `telemetry-policy.yaml` and Health. |
| [Zigbee2MQTT migration on Silent](2026-12/13/zigbee2mqtt-migration/plan.md) | Running 2.14.4 at about 216 MB process memory, down from 1.48 GiB. Soak and physical checks dropped. |
| [Home history Level 1 phone test](2026-12/13/home-history-phone/plan.md) | [Deployed in 0.8.15](2026-12/13/home-history-phone/implementation.md) and shown on live data. |
| [Home aperture indicators](2026-12/12/home-apertures/plan.md) | [Deployed in 0.8.0](2026-12/12/home-apertures/implementation.md). Later builds show live open and closed states. |
| [Socket power statistics](2026-12/10/socket-power-stats/plan.md) | kWh, hourly peaks, partial coverage and unaveraged 24 h power are live. No separate average-watts field. |
| [Heating panel and Eurotronic recovery](2026-12/10/heating-panel-and-recovery/plan.md) | [Deployed](2026-12/10/heating-panel-and-recovery/implementation.md) humidity, compact cards, valve recovery, force close and Restore Auto. Tablet and incident checks dropped. |
| [NFC figurine test prints](2026-12/06/nfc-frog-test-print/plan.md) | [Treefrog and owl sliced](2026-12/06/nfc-frog-test-print/implementation.md) and ready to print. |
| [NFC reader library files](2026-12/06/nfc-reader-library-files/plan.md) | [Deployed and verified](2026-12/06/nfc-reader-library-files/implementation.md) on the A13. Offline tap check dropped. |
| [NFC reader USB and BLE](2026-12/06/nfc-reader-ble/plan.md) | [BLE scans verified](2026-12/06/nfc-reader-ble/implementation.md) on the A13. USB belongs to the deprecated V1; V2 continues on BLE. |
| [NFC reader tag library](2026-12/05/nfc-reader-tag-library/plan.md) | Superseded by the [SQLite and file-by-file sync](2026-12/06/nfc-reader-library-files/implementation.md). |
| [NFC reader USB audio](2026-11/29/nfc-reader-usb-audio/plan.md) | Dropped with the deprecated wired V1 reader. |
| [NFC reader enclosure fit](2026-11/28/nfc-reader-enclosure/plan.md) | V1 Manta enclosure deprecated. V2 enclosure continues in the [V2 plan](2026-12/14/nfc-reader-v2/plan.md). |
| [NFC reader firmware bring-up](2026-11/22/nfc-reader-firmware/plan.md) | V1 C3 OLED bench checks dropped with the deprecated V1 reader. |
| [Home Console service diagnostics](2026-12/13/home-service-diagnostics/plan.md) | [Verified](2026-12/13/home-service-diagnostics/implementation.md) live Silent metrics in the selected Now and 24 h avg table on the Galaxy S24+ test build. |
| [Rooms home panel](2026-12/12/rooms-home-panel/plan.md) | [Deployed and verified](2026-12/12/rooms-home-panel/implementation.md) on Silent and Galaxy S24+. Home opens first with live climate and outdoor weather. |
| [Battery change history and freshness](2026-12/12/battery-change-history/plan.md) | [Deployed](2026-12/12/battery-change-history/implementation.md) on Silent and Galaxy S24+. Manual replacement history, presets, freshness and scheduled voltage detection are live. |
| [Battery inventory and Home Console views](2026-12/11/battery-inventory-and-views/plan.md) | The read API and three views are deployed. [Battery change history and freshness](2026-12/12/battery-change-history/plan.md) supersedes this packet and carries forward verification. |
| [Bathroom Zigbee cutover and Thread retirement](2026-12/12/thread-dormancy/plan.md) | [Verified](2026-12/12/thread-dormancy/implementation.md) fresh readings on both Heat endpoints, fan humidity and removal of the Thread stack from Silent. |
| [Silent USB radio names and Bathroom Thread](2026-12/10/silent-thread-radio/plan.md) | Stable aliases and Bathroom reports were verified on December 10. The [Thread retirement packet](2026-12/12/thread-dormancy/plan.md) supersedes the pending restart check. |
| [Compact socket rows, relay controls, and power history](2026-12/11/socket-controls-and-history/plan.md) | [Deployed and verified](2026-12/11/socket-controls-and-history/implementation.md) on Silent and Galaxy S24+. |
| [Sockets panel](2026-12/11/sockets-panel/plan.md) | [Implemented and checked](2026-12/11/sockets-panel/implementation.md) in Home Console at phone and tablet emulator widths. |
| [NFC reader melody library rollout](2026-12/06/nfc-reader-melody-rollout/plan.md) | [Deployed](2026-12/06/nfc-reader-melody-rollout/implementation.md) eight melody groups with sixteen tracks and archived the score and MIDI sources in private Drive. |
| [NFC reader local melody trial](2026-12/06/nfc-reader-local-melodies/plan.md) | [Local workbench](2026-12/06/nfc-reader-local-melodies/implementation.md#curated-local-versions) groups six instrumental versions under three melodies. |
| [NFC reader ZIP playback sync](2026-12/06/nfc-reader-playback-sync/plan.md) | Superseded by the deployed [SQLite and file-by-file sync](2026-12/06/nfc-reader-library-files/implementation.md). |
| [NFC reader intake](2026-11/22/nfc-reader-intake/plan.md) | Hardware decisions, as-built harness and outstanding bench checks recorded. Firmware bring-up has a separate packet. |
