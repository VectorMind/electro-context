# Home Automation and Home Console handoff

Home Automation owns the read-only room history endpoint. Reuse the current Home room and aperture mappings and the scoped Influx read configuration. Agree the route and payload with the client owner before rollout. Return query bounds, timestamped climate series with gaps, verified demand points or intervals, each configured contact's intervals and coverage, and the room opening count and duration. Verify demand provenance against the independently timestamped spontaneous reports before using historical points. Confirm what is already stored and expose missing history when no verified source exists. Current-state API compatibility must be preserved.

Home Console owns the Home expansion UI in `RoomsScreen.kt`, using the existing panel expansion and network conventions. Add synthetic history to `android/tools/fixture.py` and exercise it using the isolated debug package and loopback route in the Android README. Office sample events are 07:42–07:43, 12:10–12:15, and 17:20–18:14, totaling 60 minutes. The right sensor has an unknown period from 03:00 to 04:30. Include one room where intervals overlap and one ongoing opening. The initial fixtures are synthetic and should be identifiable as such.

Before an in-place phone rollout, verify layout on the Galaxy and legacy behavior without history, retain the current signed APK for rollback, and verify an authorized live contact test on Silent. Return the app version, APK hash, API revision, and phone test observations. The owning Android checkout already has local changes, so preserve them when starting.

## Lane value gutter (selected December 16)

The owner chose variant D of the [lane label mockups](https://claude.ai/artifact/9Jg1iiSUa7xt6iht3N7aTD#artboard-D-narrow-gutter) for the expanded Room history in `RoomHistory.kt`. The goal is socket-chart-style values with less width lost. Only Home Console is affected and the history payload is unchanged.

- Reserve a right gutter of about 40 dp, scaled by font scale as in `SocketsScreen.kt`, on every lane, including the time axis, both climate charts, Heating demand and each Opening lane. Plot edges must stay identical across lanes, and the **Now** tick ends at the plot's right edge.
- Climate charts show bare numbers in the gutter, with one decimal in the device locale. The max sits at the max line's height, the min at the min line's height, and the latest value at the last point's height, in bold and the series colour. Nudge labels at least one label height apart, keeping them inside the plot height, as the socket chart does. Draw light dashed guide lines at the max and min heights. Move the unit to the right of the lane heading, in place of the current range text. Raise the plot height from 47 dp to about 58 dp. A lane without readings keeps its hatch and an empty gutter.
- Heating demand shows the latest percentage in the gutter, using the history red, only when the final span is known. Each Opening lane shows the latest known state, with **open** in the opening blue and **closed** in the label colour. Unknown spans show nothing.
- Keep TalkBack descriptions carrying min, max and latest values.

Verify at the largest supported font scale that the gutter labels do not clip, and that the five Office lanes still share plot edges on the Galaxy. Return the app version, APK hash and a phone screenshot.

The Wear OS proof of concept shares this handset. An existing phone test has priority until its owner finishes and records the installed build and fixture state. Use the same exclusive lease for ADB, physical tests and changes to the handset. Keep the current installed version in the shared record. [Phone test coordination](../../../../projects/home-automation/phone-test-deployment.md)
