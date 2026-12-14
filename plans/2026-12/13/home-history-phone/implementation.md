Status: Open

The selected HTML fixture in the Home Automation project cache now presents humidity above red temperature, then heating demand, then blue opening tracks. The opening summary expands to the contact report. The optional `?phone` query shows only the selected layout at phone width.

On December 13, built and installed the isolated native `io.github.homesmartmesh.homeconsole.historypreview` package on the attached Galaxy S24+. All 11 Android unit tests passed. The staged APK SHA-256 is `20f30f716cd8808befb98c9a433888408eef740f76c336c4164e28d6cc6f6eb5d`. The app uses the loopback Home snapshot fixture and labels the Level 1 chart data as simulated.

On the Galaxy, expanded Office and verified humidity, temperature, heating demand, and opening appeared in order. Opened the summary and verified the one-minute 07:42–07:43 contact report and the right-window unknown period. The captures are in the ignored project cache. The [incremental fixture patch](android-history-fixture.patch) applies to the current Home Console checkout with its local changes. The [shared deployment record](../../../../projects/home-automation/phone-test-deployment.md) has the package, signer and USB fixture details. The existing app packages were left in place.

The live InfluxDB bucket returned 172 contact observations and 1,165 legacy `pi_heating_demand` observations over a rolling day. The latter count does not establish spontaneous report provenance. The live history endpoint and production rollout are pending.

The revised preview adds min/max for humidity, temperature, and requested valve opening beside the chart labels. Heating demand and Opening omit legends. The emulator verified identical horizontal plot bounds for the two climate charts, demand, and both Office contact lanes. The [updated Android history patch](android-aligned-history.patch) enables fixtures only in a debug build with the `homeConsoleHistoryFixture` build property. The combined LAN test APK also contains the selected Services table.

Installed and verified the combined preview on the Galaxy S24+. All five Office chart lanes had identical plot edges on the actual device. Live Home history remains pending.
