Status: Closed

Silent's previous Home API health, coordinator, Hue bridge and three local HTTP checks were reachable during investigation. The old Services screen turned a stale phone-side health timestamp into Unavailable and the earlier History Test package was configured to use a loopback fixture. The new screen distinguishes an unavailable connection, stale measurements, certificate or local network issues, and fixture mode.

On December 13, enabled the read-only diagnostics route on Silent. The LAN HTTPS response showed all six units as running and HTTP 200 from all three local checks. The restart log identified the previous day's Zigbee2MQTT failure as JavaScript heap exhaustion. CPU and memory averages start with the live samples collected by the new sampler. They report their observed coverage during the first day.

The deployed Home and Batteries routes passed after restarting the user Home API. Rollback files are in `~/.local/share/home-automation-api/services-diagnostics.Twclze/before`. All 49 existing backend tests and 11 Android unit tests passed. The isolated Android APK SHA-256 is `bb1e00d91d22b1cf9eb83218afd4aa55d70ec81ec3440b0936220d604b3d8a83`.

The Android emulator rendered current and average CPU and memory against Silent's trusted LAN HTTPS endpoint, showed partial 24-hour coverage, and expanded the Zigbee2MQTT restart to show the heap-exhaustion reason. All three HTTP 200 responses rendered with timings. The physical phone was disconnected when ADB checked.

The owner asked to review a unified, Home-style service table before any phone deployment. Three simulated layouts are available in the project cache at `services-diagnostics/compare.html`.

The owner selected **Now and 24 h avg**. The combined Android test build shows live LAN diagnostics in one table with the restart reason expandable. Verified its three columns and HTTP checks on the emulator. All 11 unit tests passed. The staged APK is `services-diagnostics/HomeConsole-Services-HomePreview.apk` in the project cache, SHA-256 `f9cf9fdfd895fd4308b29f5b7052171735a7a49f7eeb50aba880e8228f2dc15c`. The Galaxy was disconnected.

Installed the combined build on the Galaxy S24+ on December 13 and verified the signed base APK matched the staged hash. The phone rendered live Silent metrics and the HTTP checks in the selected table. Its Office history preview showed the three sets of extrema, identical plot edges on all five lanes, and no Heating demand or Opening legend. The [shared phone record](../../../../projects/home-automation/phone-test-deployment.md) identifies both test packages.
