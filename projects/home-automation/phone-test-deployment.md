# Shared Home Console phone deployment

This is the single record for the builds currently installed on the user's test phone and paired Galaxy Watch4. Home history and Wear OS share one exclusive test lease for the handset and watch. Build and run host-side tests in parallel. Use the same Electro Context checkout for the lease even when building from different Home Console worktrees.

## Current deployment

| Target | Last verified installed build | Artifact and test configuration |
| --- | --- | --- |
| Galaxy S24+ | Main Home Console release 0.8.6 (19), verified on-phone on 2026-12-15 | `io.github.homesmartmesh.homeconsole`. [APK](.cache/home-history/HomeConsole-0.8.6.apk), SHA-256 `56e1bb495eaaf06c8d945129a1d220f59e9f7fb1de48f3a7a3ec1df5bb14d247`. Local signing certificate SHA-256 `2ffa6ad273520bacb3f614301072e4ffdb2b54e83eba5f7db27e8df5d0e836a3`. Silent LAN HTTPS with scoped CA, adaptive launcher icon, Retro handle repair and live Home history. Verified Office and Bedroom expansion and the Office contact report. Source is the Home Console working tree over `c44eeec`. [History record](../../plans/2026-12/13/home-history-phone/implementation.md). [Prior signed 0.8.5 APK](.cache/retro-curve/HomeConsole-0.8.5.apk). |
| Galaxy S24+ | Combined Services and Home Preview 0.8.0 (13), verified 2026-12-13 | `io.github.homesmartmesh.homeconsole.servicescheck`. [APK](.cache/services-diagnostics/HomeConsole-Services-HomePreview.apk). Installed SHA-256 `f9cf9fdfd895fd4308b29f5b7052171735a7a49f7eeb50aba880e8228f2dc15c`. Debug certificate SHA-256 `2ffa6ad273520bacb3f614301072e4ffdb2b54e83eba5f7db27e8df5d0e836a3`. Built from the [Services patch](../../plans/2026-12/13/home-service-diagnostics/android-services.patch) and [Home preview patch](../../plans/2026-12/13/home-history-phone/android-aligned-history.patch). Services reads Silent over LAN HTTPS. Expanded Home uses simulated history. |
| Galaxy S24+ companion test package | Home Console History Test 0.8.0 (13), installed previously on 2026-12-13 | `io.github.homesmartmesh.homeconsole.historypreview`. [APK](.cache/home-history/android/app/build/outputs/apk/debug/app-debug.apk), SHA-256 `20f30f716cd8808befb98c9a433888408eef740f76c336c4164e28d6cc6f6eb5d`. This package uses loopback `127.0.0.1:8077`. The Galaxy reported no active USB reverse mapping after the combined installation. |
| Paired Galaxy Watch4 44 mm | Watch proof-of-concept APK is pending | Record the same APK identity fields and the compatible phone build. |

The combined package was installed separately. ADB also listed `.historypreview`, `.debug` and `.roomscheck`. Acquire the shared lease before taking the next Wear OS test slot.

## Acquire a test slot

From the shared Electro Context checkout in PowerShell, check and acquire the same lease for either project. Acquire before using ADB on either device, changing a reverse tunnel or its fixture listener, installing or removing an APK, or running a physical handset or watch test. Keep the token with the owning session.

```powershell
$phoneLease = './projects/home-automation/tools/phone-test-lease.py'
python $phoneLease status
$leaseToken = python $phoneLease acquire 'Wear OS proof of concept'
if ($LASTEXITCODE -ne 0) { throw 'Phone test lease was not acquired.' }
```

If the lease is held, wait for the owner to finish. Use explicit `adb -s` device selection once you own the slot. Keep the prior signed APK available before replacing it and verify the replacement uses the intended package, signer and backend configuration. The Wear OS phone APK must include any Home history changes required for the handoff, or the two owners must agree on an explicit build swap and restoration plan. An APK installed last is not necessarily the shared baseline.

## Record and release

While holding the lease, verify the installed package and version on the target with `adb -s DEVICE_SERIAL shell dumpsys package PACKAGE_ID`. Hash the APK that was actually installed with `Get-FileHash -Algorithm SHA256`. Record the installed build in the table immediately after verifying it, including date, source revision or build identifier, and fixture or LAN configuration. Mark an unverifiable field as unknown. Keep test outcomes in the owning plan and link back here for the installed version. If you restore a prior build, verify it and update the same table again.

Finish device and fixture operations, record any reverse tunnel or fixture still needed by the next owner, then release the slot.

```powershell
python $phoneLease release $leaseToken
```

The lease persists if a shell exits. If a token is lost, confirm with the recorded owner that all device operations have stopped. Recover the token from the `lease` table in `projects/home-automation/.cache/phone-test/lease.sqlite3` and release it through the tool. A separate workstation or a manual install still requires the same handoff.
