# Home Console handoff

Resolve the Android checkout through the [project manifest](../../../../projects/home-automation/project.yaml). Start with `SocketsScreen.kt`, `LightingScreen.kt`, `RoomPictogram.kt` and the Sockets call in `MainActivity.kt`. Use the Android repository's [room-by-room monitoring packet](https://github.com/HomeSmartMesh/home-console/tree/main/plans/2026-12/09/socket-monitoring) and update HC-11 and HC-13 for the accepted socket display behavior. Home Console owns the Compose layout and display rules. The existing snapshot, history response, and meter bindings supply the inputs.

## Room lanes and appliance icons

Reuse the expanded Lights room card hierarchy and the shared `RoomPictogram`. Each room is one visible lane with a fixed room header and compact, divided device rows. Match the Heating room order where the rooms overlap. Use one column on phones and the existing wide-screen layout convention where room lanes have enough width. Let device rows reflow before truncating watt or kWh values. Resolve labels such as `Living room` to the canonical pictogram ID `livingroom` and use the shared fallback for unknown rooms. Keep room order and grouping independent of individual readings.

Use the existing `ControlPictogram` stroke treatment for device icons. Map the stable meter IDs to washer, dryer, dishwasher, microwave, TV, speaker, network, computer and lamp symbols, with a plug fallback. The device name already provides its accessible label.

## Live reading and relay state

Reuse the Lights dot styling and the current five-minute verified-power window. Display the dot alone through 60 seconds and add a compact age above 60 seconds. Keep the dot neutral whenever the snapshot or reading is unverified, the timestamp is invalid, or the reading exceeds the freshness window. Preserve a clear distinction between last-known watts, no feed and a measured zero. Base this on power observation time so relay and history updates do not make a stale power reading look recent.

Use the Lights switch shape and thumb position in a compact, noninteractive relay indicator. Preserve the existing priority of fresh `relayStatus` over the boolean fallback and retain the overpower warning, including its last-reported state. Use a neutral indicator for a missing or unverified relay state. Expose Relay on, Relay off, or Relay state unknown to TalkBack without a toggle action.

## Power and energy layout

```text
[room icon] Kitchen
  [device icon] Dishwasher                     [relay indicator]
  812 W  [green dot]    [hourly peaks · live]   24 h  1.26 kWh
                                              30 d  8.42 kWh
```

Give instantaneous watts the same visual priority as the measured temperature in Heating. Treat watts, the report indicator, and the sparkline as one group. Pair each time period and kWh value within the energy group. Carry the estimate marker with its own value. Keep the existing unavailable and partial history behavior.

The API produces `trendW` from hourly maximum watts through the last full hour. The newest bucket can be missing and a peak can differ from the live observation. Keep the historic series, its gaps and its cutoff intact. To show live watts alongside it, render a distinct marker to the right of the history cutoff when the live observation is fresh and later than the cutoff. Scale the marker and historic trace together and give the marker a live label in the chart's accessibility description. Leave the marker out when history has no usable trace or the live value is stale. Use the same live value for the marker and the displayed watts.

## Evidence to return

Record a phone and tablet build check against the [plan exit criteria](plan.md). Include screenshots with a long device name, a historical peak that differs from live watts, a reading above one minute, and an unavailable or partial total. Check the age boundary at 60 and 61 seconds and verify that tapping the relay indicator generates no command. The inventory includes Entrance for hardware tracking. It will appear in the panel once the backend supplies its meter row.
