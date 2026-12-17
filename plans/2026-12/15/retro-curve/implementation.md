Status: Closed

Closed 2026-12-17: working on the Galaxy with 0.8.5. Reopen on demand.

# Retro light curve phone trial

Deployed the Home API adapter on Silent and installed Home Console 0.8.4 (17) on the Galaxy S24+ with the current adaptive launcher icon. The Office room contains one Retro fixture and has no channel rows or software power switch. The curve uses the authenticated lighting endpoint and sends a single non-retained eight-value batch on gesture release. The other room fixtures and Health IDs were unchanged. Silent rollback is `~/.cache/home-retro-curve-20261215/deploy-cm35lap5/rollback/`.

The backend replay passed for the two- and three-point curves, retained and offline feedback rejection, and confirmation from a fresh matching status. The Android build passed all 11 unit tests. Offline release assembly skipped the unavailable vital lint task. APK and signing identity are in the [phone deployment record](../../../../projects/home-automation/phone-test-deployment.md).

On the Galaxy, the master slider and midpoint drag produced a confirmed curve with master 29%, both edges at 100% of that master and the midpoint at 40% of the master. The STM32 reported sync and raw levels `[1566,1465,1365,1264,1264,1365,1465,1566]`. The midpoint reset returned the UI to two-point mode. The light was restored to the minimum trial setting, which was the starting level. The [screen capture](../../../../projects/home-automation/.cache/retro-curve/Retro-light-Galaxy.png) shows the expanded curve during the trial.

The trial assumes channel 1 is the left edge and uses raw levels 1000–3000. Visible lamp orientation and brightness still need confirmation in the room. The old server startup boost stays in `pc_power`; app writes cannot use the 800 value that triggers it.

## Handle drag repair

The owner reported that dragging a point could scroll Lights or leave the handle apparently blocked. Changed the Android graph to capture gestures that begin near a handle before the page processes scroll. The graph edits the full shape at any master setting. The simulated strip shows output after the master scales that shape. A touch away from a handle continues to scroll the page.

Installed signed 0.8.5 (18) with the current launcher icon. On the Galaxy, the left and right handles moved to 55 and 25 at master 30% without scrolling the chart. At master 1%, the midpoint reached 80 while the endpoints stayed fixed. Silent confirmed the resulting curves. A swipe away from the handles scrolled normally. Restored the owner's original curve at master 30%, with both ends at 100 and no active midpoint. All 13 Android unit tests passed. Offline release assembly skipped the unavailable vital lint task.
