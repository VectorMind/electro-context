Status: Closed

Closed 2026-12-17: Level 1 timeline deployed in 0.8.15 and shown on live data. The timed transition check is verification only.

The selected HTML fixture in the Home Automation project cache now presents humidity above red temperature, then heating demand, then blue opening tracks. The opening summary expands to the contact report. The optional `?phone` query shows only the selected layout at phone width.

On December 13, built and installed the isolated native `io.github.homesmartmesh.homeconsole.historypreview` package on the attached Galaxy S24+. All 11 Android unit tests passed. The staged APK SHA-256 is `20f30f716cd8808befb98c9a433888408eef740f76c336c4164e28d6cc6f6eb5d`. The app uses the loopback Home snapshot fixture and labels the Level 1 chart data as simulated.

On the Galaxy, expanded Office and verified humidity, temperature, heating demand, and opening appeared in order. Opened the summary and verified the one-minute 07:42–07:43 contact report and the right-window unknown period. The captures are in the ignored project cache. The [incremental fixture patch](android-history-fixture.patch) applies to the current Home Console checkout with its local changes. The [shared deployment record](../../../../projects/home-automation/phone-test-deployment.md) has the package, signer and USB fixture details. The existing app packages were left in place.

The live InfluxDB bucket returned 172 contact observations and 1,165 legacy `pi_heating_demand` observations over a rolling day. The latter count does not establish spontaneous report provenance. The live history endpoint and production rollout are pending.

The revised preview adds min/max for humidity, temperature, and requested valve opening beside the chart labels. Heating demand and Opening omit legends. The emulator verified identical horizontal plot bounds for the two climate charts, demand, and both Office contact lanes. The [updated Android history patch](android-aligned-history.patch) enables fixtures only in a debug build with the `homeConsoleHistoryFixture` build property. The combined LAN test APK also contains the selected Services table.

Installed and verified the combined preview on the Galaxy S24+. All five Office chart lanes had identical plot edges on the actual device. Live Home history remains pending.

On December 15, after the Retro trial rollout, the owner noticed that the main app's Home lanes did not open. Verified on the Galaxy that the Office name was not clickable in the main 0.8.4 release. The earlier preview patch attaches the click handler only when the debug `HISTORY_FIXTURE` flag is enabled. The combined preview package was no longer installed during this check. Silent returned HTTP 404 for room-history route probes, so release expansion still needs the live room history integration. This check made no app or service changes.

## Live Home rollout

Deployed read-only `GET /api/home/v1/rooms/<room>/history` on Silent using the existing scoped Influx token and room mappings. All seven rooms returned real climate samples. Office returned 76 humidity and 76 temperature samples and two contact lanes at deployment. Opening counts suppress repeated state reports and room duration merges overlapping contact intervals. The first release applies a provisional three-hour contact coverage limit and marks longer gaps unknown. Historical demand is shown as unavailable until provenance is verified. Existing Lights, Retro and Health inventory checks passed. The rollback copy is at `~/.cache/home-room-history-20261215/deploy-nvxd87pf/server.before.py`.

Installed signed Home Console 0.8.6 (19) with the current launcher icon. On the Galaxy S24+, verified live Office and Bedroom expansion, the **24h ago → Now** axis and the Office contact report. Five focused server tests and all 13 Android unit tests passed. Offline release assembly skipped the unavailable vital lint dependency. [Phone screenshot](../../../../projects/home-automation/.cache/home-history/Live-Home-Office-Galaxy.png) · [APK record](../../../../projects/home-automation/phone-test-deployment.md).

Still pending are a timed physical contact open and close against the deployed client and verified historical valve-demand data.

## Silent InfluxDB audit on December 16

The live Living history response returned 73 points each for temperature and humidity, three contact lanes, and `demandConfigured: true` without a demand series. Android displays **Heating demand · History unavailable**. The Influx `mqtt` bucket does have legacy `heating.pi_heating_demand` for all five valves. The sampled 24 hours contained 926 demand field values. These counts match each valve's other stored fields because the writer uses merged MQTT state. A genuine incoming demand report or a directed read response with explicit provenance can support the chart. The merged series cannot establish its own observation times.

All eight registered Zigbee contacts have recent Boolean `network.contact` values. Seven are mapped to Home's room histories. The Hallway entrance door is stored and omitted from that display. The eight named feeds contributed 310 field values in the sampled day, and there were two more rows under the former IEEE-only topic for Balcony left. The history currently reads by name. Contact freshness and repeated cached fields remain relevant when interpreting coverage.

The seven-day schema query found no stored Zigbee mode, window flag or button action fields. The 24-hour service journal contained 30 heater mode writes and 80 nonempty action publishes across ten buttons and switches. The existing writer persists numeric heating snapshots and excludes those events. Record heater commands with reason and origin, and valve-reported mode and effective target as independently timestamped events. Persist physical button gestures separately from automation outcomes for flows such as PC power. For contact coverage, store genuine repeated state observations and derive transitions in the query.

The server metrics reported 7.263 GB of TSM files and 0.037 GB of WAL across all buckets. Within those totals, `mqtt` accounted for 3.945 GB of TSM and 0.029 GB of WAL. Filesystem indexes and metadata are outside those counters. Silent had 131 GiB free. The bucket has no automatic expiry. The day contained 248,455 field values of which 227,332 were in socket telemetry. A planning allowance of 5,000 added field values per day is about 2% at that baseline. At an assumed 100 stored bytes per value it equates to about 45 MB over 90 days. The estimate is illustrative pending actual writes and compaction.

Use the Living valve as the first pilot. Store observed demand with effective target and window state, retain short peaks when rendering the chart, and leave gaps visible beyond the verified reporting cadence. Add the radiator-side temperature to incident history and use bounded time-range queries with the existing room cache. Use stable device and event category tags and keep per-command IDs as fields. The checks were read-only and no collection changes were made.

After the telemetry rollout, genuine demand, window commands and override reports reached Influx. Home room history still has no demand series. During the TV cleanup verification, Living room history returned unavailable while Office and both socket-history endpoints remained available. A read-only reproduction against the deployed RoomHistory loader failed on the Influx timestamp `2026-12-16T12:51:19.49+00:00` in Python 3.10. The loader truncates long fractions but leaves two-digit fractions unsupported by that runtime. Timestamp normalisation needs a focused fix and replay before connecting Living's demand series.

## Live heating-demand history on December 16

Silent normalises fractional Influx timestamps to Python 3.10's supported precision. Its room endpoint reads only genuine demand reports and read responses from `heating_observation` for the room's configured valve. The `heatingDemand` spans cover the rolling 24-hour axis with at most 61 minutes of coverage per observation. Uncovered time is unknown. A bounded carry-in can cover the left edge, and short peaks remain separate. The previous deployed module is in `~/.cache/home-heating-history/before.NGFCVvx0`.

All eight history tests passed on Windows and Silent, including the Live timestamp shape and a two-second 100% peak. All seven live endpoints responded. Living returned 2%, Bedroom and Kitchen returned 0%, and Office returned 1%. Bathroom had no verified demand in the window, consistent with the separate Health reporting incident. Hallway and Balcony have no valve demand. On the Galaxy S24+, Home Console 0.8.12 (25) displayed Living's 2% demand track on the same axis as humidity, temperature and Opening. Thirteen Android unit tests passed. [Phone rollout and rollback](../../../../projects/home-automation/phone-test-deployment.md)

The heating history rollout is complete. A timed physical contact check is the remaining separate Home history acceptance case. Reporting verification belongs to the deployed Health workflow. Rogue-heating detection has no implementation changes in this rollout.

The [Galaxy capture](../../../../projects/home-automation/.cache/heating-history/living-demand-0.8.12.png) shows the verified Living chart. The signed LAN build used the existing local release procedure with vital lint skipped. A separate vital lint run reported the existing Fragment and LAN CA configuration errors in files outside this history change. The phone test lease was released after recording the installed build.

Home Console 0.8.13 keeps 0% at the neutral color and maps 1% to 40% of the color ramp. Higher demand ramps linearly to the full color at 100%. The same scale applies to short peaks. All 13 Android unit tests passed, and the [Galaxy Office capture](../../../../projects/home-automation/.cache/heating-history/office-demand-1pct-0.8.13.png) shows a visible 1% segment with the true percentage label.

## Lane value labels on December 16

Compared four lane-label layouts in a [mockup canvas](https://claude.ai/artifact/9Jg1iiSUa7xt6iht3N7aTD), using synthetic data shaped like the live Living room panel. The owner chose variant D, a narrow numbers gutter, over inline labels, because it is simpler and safer. The [handoff](handoff.md#lane-value-gutter-selected-december-16) defines the Home Console change. No app code was changed.

The Home Console change is implemented in its checkout as uncommitted work. The debug build succeeded and 16 of 16 unit tests passed on the desktop. Phone verification is pending, and the [Home Console live history packet](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/15/live-home-history/implementation.md#lane-value-gutter-on-december-16) records the details.

Deployed Home Console 0.8.15 (28) to the Galaxy S24+ under the shared phone lease, with the same signer and Silent's LAN CA. The first build, 0.8.14, clipped the Heating demand and Opening gutter labels at font scale 1.3. In 0.8.15, those labels are measured beyond the 13 dp lane height. On live Living room data, the screen showed humidity at 61,7 / 55,0 / 52,5, and temperature at 22,2 with the latest 22,1 pushed below the max, and 21,2. It also showed Heating demand at 2%, and closed / closed / open for the three contacts. Every lane had identical plot edges at font scales 1.0 and 1.3. At font scale 2.0, the whole app overflows, including the tabs, footer and time axis. That predates this change, and the gutter only narrows the axis slightly. The phone font scale was restored to 1.0. The APK identity and captures are in the [deployment record](../../../../projects/home-automation/phone-test-deployment.md).
