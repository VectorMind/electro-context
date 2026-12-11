# Implementation and verification

Home Console polls live state every 12 seconds and socket history every five minutes during normal operation. The old layout added or removed a line when the power observation crossed the age threshold or changed verification state. It could also switch between full-chart and summary layouts when history became available or unavailable. The new rows keep age inline and reserve the mini-chart area. The last successful history survives a transient failed refresh.

The Android screen uses compact 24-hour sparklines and expands a selected meter into a bar chart. The API returns independent longer history windows on demand. The 24-hour and 30-day energy totals remain visible in both modes and marked when partial. A command in progress leaves the relay in its reported position until the server can confirm the new state.

The deployed meter IDs in scope for relay control are Sonos Front, Sonos Rear, Wi-Fi mesh, LIFX lamp, and Poster Light. The explicit server allowlist protects the seven requested read-only sockets. Controls also use the existing shared relay write gate, HTTP authorization, fresh reported relay state, and lighting command lock. Home API and Home Console source changes are in their owning checkouts.

Verification on 2026-12-11 passed 33 backend unit tests and eight Android unit tests. The API 37 phone fixture kept the Office and PC positions unchanged across a 12-second state poll that changed the freshness age and watts. A second check delayed the first history response and verified that replacing dashes with kWh values and sparklines kept the Office position fixed. The TV fixture switch stayed off limits, Sonos Front showed the confirmed fixture state, and the 24 h, 30 d, and 365 d selectors each rendered their bars.

Initial read-only queries on Silent returned 24 hourly buckets, 30 daily buckets, and 13 calendar-month buckets overlapping the trailing 365 days. The two edge months can be partial.

The final design keeps the compact hourly peak watts line in the expanded 24 h view and draws daily and monthly kWh bars in the 30 d and 365 d views. Opening a socket fetches the annual total and monthly bars together. Selecting 30 d requests the daily bars. Silent caches both per socket. The 30-day total and daily bars use the same completed UTC days, and totals preserve the coverage flag.

On 2026-12-11, deployed the four changed API files and socket allowlist on Silent, then installed the Silent-compatible Home Console 0.7.0 build on the Galaxy S24+. All 33 backend and eight Android unit tests passed. The live PC daily bars summed to 5.17 kWh and the annual bars to a partial 16.78 kWh before the restart. The phone verified the expanded 24 h watts line, daily and monthly kWh bars, the three footer totals, TV's read-only relay, and the available Sonos Front control. No household relay was switched during live verification.

Silent saved the previous configuration and four API files at `~/.local/share/home-automation-api/socket-rollout.sAc3eScB/before`.

A Home Console follow-up widened the socket summary tap target and made the expanded header collapsible through the up arrow. Only one socket expands at a time. Rooms appear as Bathroom, Kitchen, Office, Living room, then the remaining rooms. The Android build and emulator checks passed. Installed the follow-up on the Galaxy S24+ at 11:33 CET on 2026-12-11. The phone verified Bathroom, Kitchen, Office, Living room, and Bedroom in that order while connected to Silent.
