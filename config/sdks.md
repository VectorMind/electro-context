# Vendor SDKs

Rule of the owner, 2026-12-30: **SDKs are in Linux, Windows only flashes.** It holds for all projects and computers. On a Windows computer Linux is Ubuntu under WSL2.

| What | Where |
| --- | --- |
| SDKs and compilers | `~/sdk/<vendor>` in Linux |
| Builds | `~/build` in Linux |
| Flashing tools | `C:\Projects\sdk\<vendor>` on Windows, below the root `old_projects` of [the path configuration](README.md) |
| Older vendor kits of stored projects | `C:\Projects\sdk` on ryzen, unchanged |

Smart App Control stays on in Windows. On omni it blocks Nordic's compiler, the `matter-ble-proxy` launcher and some Python environments. Run such a tool in WSL instead of switching it off.

**Before installing an SDK**, look into `SDKS.md` in `drive_projects`. It shows version and disk space of every vendor SDK on every computer. Reuse what is there. A new SDK goes into the same folders, not into a repository or the vendor's default folder.

Each vendor folder holds an `sdk.json` with its versions, such as `{"ESP-IDF": "v5.5.7"}`. Whoever installs, updates or removes an SDK keeps that file right and runs the [inventory](README.md#what-each-computer-has) again. On Windows the inventory also looks into WSL.

| Vendor | Use it for | Install, build and flash |
| --- | --- | --- |
| `espressif` | Any ESP32 project with ESP-IDF, also Matter. PlatformIO projects keep their own tools on Windows | [matter-thread-devices](https://github.com/HomeSmartMesh/matter-thread-devices/blob/main/SDKS.md) |
| `nordic` | nRF52, nRF53 and nRF54, with Thread and Matter | [matter-thread-devices](https://github.com/HomeSmartMesh/matter-thread-devices/blob/main/SDKS.md) |
