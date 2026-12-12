Status: Closed

## Daylight and Moon follow-up

On 2026-12-12, deployed the weather strip with Daylight, the sunset countdown, civil Dusk, Night with a white moon phase, and the dawn and sunrise countdowns. Silent continues to use Open-Meteo for conditions. It caches daily Sun and Moon data from the U.S. Naval Observatory for the existing town-centre location. The live HTTPS endpoint returned the astronomy fields and the Galaxy S24+ rendered Night and `10 % Moon`. The six display states were also checked in the emulator. All 48 backend tests and 11 Android tests passed.

The installed Android APK SHA-256 is `bb61efda423ec9508d8e888a3399c0ce9b5831775a888f030306eea6cf566418`. The previous signed APK is retained in the ignored project cache. Silent's runtime backup is `~/.local/share/home-automation-api/astronomy-rollout.zziIueyc/before-outdoor_weather.py`.

## Original rollout

On 2026-12-12, implemented Rooms and the Sockets header in Home Console and the shared climate and weather payloads in Home Automation. The Android Gradle build and eight unit tests passed. The Home API suite passed 45 tests. A direct Open-Meteo request for rounded Unterschleißheim town-centre coordinates returned the current conditions and a sunset timestamp in `Europe/Berlin`.

On the Galaxy S24+, an isolated debug package opened Rooms first and showed all seven lanes, both quick actions, and the weather strip in one viewport. The loopback fixture confirmed the Bedroom room switch, All lights off, and Away for five heating rooms. Switching among the three Sockets periods kept `0 W` above the selector at the same vertical position. A legacy snapshot kept the heating-room observations and left the new readings unavailable. The final phone build exposed the missing and stale readings in its accessibility tree and rendered the rain and snow pictograms. A separate capture showed the real Unterschleißheim weather response alongside sample indoor values.

The separate debug package used the loopback fixture. The installed Home Console app and house state were unaffected by the verification.

2026-12-12 production API rollout. Installed the three reviewed Rooms runtime files, merged only the additional climate mappings into Silent's existing configuration, and configured Open-Meteo with rounded Unterschleißheim town-centre coordinates. The user service restarted and the API returned outdoor weather, sunset, and the expected heating, lighting, sockets and battery resources. Rollback files are in `~/.local/share/home-automation-api/rooms-rollout.I0uJyahI/before/` on Silent. The standard refresh script now carries the weather module and preserves configured climate room sources.

The live Zigbee registry matched both sensor aliases. The Balcony returned fresh 5.3 °C and 64.2% RH through its supported temperature and humidity read. The Hallway display exposes report-only fields. Its latest Zigbee cache entry was at 10:22 CET, before rollout. The new API entry is waiting for its first report.

A separate trusted HTTPS check confirmed the same Balcony values and the outdoor weather on the LAN endpoint used by Android. The thermometer revision is awaiting visual review. Its isolated emulator build uses Heating's main temperature type size and blue humidity drop, plus frameless room icons in Heating and Lights. All 11 Android unit tests passed. The emulator captured cool-weather, warm-weather, and missing-data examples at the Galaxy's logical viewport. No revised APK was installed on the phone.

Renamed the default tab Home, placed thermometer icons in a fixed column, and reduced the appearance of Home's light switches to 80% of their previous size. The Android changes are in the owning checkout. The build and all 11 unit tests passed. The emulator confirmed the same horizontal position for all seven thermometers across three weather and freshness scenarios. Taps just outside the smaller Bedroom switch outline still issued and confirmed the expected commands in the fixture. The Galaxy remains on its previous build.

Moved Balcony to the first row for easier comparison with Outside. The temperature digits now start beside the fixed thermometer column. The emulator confirmed the same close gap for single- and double-digit readings, including in the stale-reading fixture. The build and unit tests passed. The revised build remains in emulator review.

2026-12-12 phone rollout. Built Home Console 0.8.0, version code 13, with Silent's scoped LAN CA and the existing app signing key. All 11 Android tests passed. Installed it in place on the Galaxy S24+ and confirmed the installed APK SHA-256 `b516d0d39cbd64dce62cc167bb7f8d12eba8fa32eada12237664be609ceff7c6`. The live Home view opened first with Balcony at the top, the outside and sunset strip, and all seven climate lanes. The deployment check read Balcony at 5.2 °C and 65% RH and Hallway at 18.9 °C and 58% RH as displayed. The live 30-day Sockets chart kept the current watts above its period selector. The separate preview package was disabled and its USB reverse tunnel removed. The previous signed APK was retained in the ignored project cache for rollback.
