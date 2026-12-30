# Installed SDKs

Rule of the owner, 2026-12-30: on every Windows computer vendor SDKs and toolchains are in `C:\Projects\sdk\<vendor>`, below the root `old_projects` of [the path configuration](README.md). Before installing one, look there and in the table below, and reuse it. A new SDK goes there too, not into a repository or the vendor's default folder.

| Vendor folder | SDK | Computer | Use it for | Details |
| --- | --- | --- | --- | --- |
| `espressif` | ESP-IDF v5.5.7, all chips | omni | Any ESP32 project that uses ESP-IDF. PlatformIO projects keep their own tools | [matter-thread-devices](https://github.com/HomeSmartMesh/matter-thread-devices/blob/main/SDKS.md#esp-idf) |
| `nordic` | nRF Connect SDK v3.4.0 with Matter add-on v1.0.1 | omni | nRF52, nRF53 and nRF54, Thread and Matter. **Does not build yet**, Windows blocks the compiler | [matter-thread-devices](https://github.com/HomeSmartMesh/matter-thread-devices/blob/main/SDKS.md#nrf-connect-sdk) |
| `bosch`, `decawave`, `display-boards`, `dsr`, `eagle`, `nordic`, `qorvo`, `st`, `ti` | Older vendor kits | ryzen | The stored projects | `hosts/ryzen.md` in `drive_projects` |

State of 2026-12-30. Whoever installs, updates or removes an SDK changes this table. The host inventory lists the vendor folders of each computer, without versions.
