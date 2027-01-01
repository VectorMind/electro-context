# Home Automation and Home Console handoff

Resolve the owning workspaces via the [project manifest](../../../../projects/home-automation/project.yaml). Start the backend work in `HomeSmartMesh/home-automation/home-api` and the Android work in `HomeSmartMesh/home-console/android`. Link the existing [heating controls packet](https://github.com/HomeSmartMesh/home-console/tree/main/plans/2026-12/09/heating-controls) and give the Android owner the agreed JSON field and a fixture. The Astro source is evidence for this Android change.

## Legacy behavior and source

The archived Next.js heating page dispatches `temperature` and `humidity` from its ambient topic into the room's ambient state. Its card prints relative humidity to one decimal place. The Astro successor also reads ambient `humidity`, formats it as a whole percent and places a drop beside it. Both keep thermostat and metal temperature on separate data paths. [Next.js subscription](https://github.com/HomeSmartMesh/home-automation/blob/e276979/archive/home-next/pages/heat.js) · [Next.js card](https://github.com/HomeSmartMesh/home-automation/blob/e276979/archive/home-next/components/RoomSimpleHeater.js) · [Astro state handling](https://github.com/MicroWebStacks/astro-home-control/blob/main/src/libs/heat_state.js) · [Astro card](https://github.com/MicroWebStacks/astro-home-control/blob/main/src/components/heat_slider.astro)

The API's configured `ambient_topic` already matches Astro for every room. Living room, Bedroom, Kitchen and Office use their `lzig/<room> weather` topics. Bathroom uses `thread_tags/thingy02/env`. Reuse those mappings. Window-weather sensors, heater/metal weather sensors and thermostat packets are outside the humidity data path. [API room config](https://github.com/HomeSmartMesh/home-automation/blob/main/home-api/config.silent.json) · [Astro room config](https://github.com/MicroWebStacks/astro-home-control/blob/main/src/config/heat_devices.json)

| Source | Destination |
| --- | --- |
| Room sensor | Room temperature and humidity in the shared API |
| Thermostat | Reported target, mode, and thermostat temperature in the shared API |
| Window contact | Existing heating interlock |
| Shared API | Android room snapshot |

## Home Automation API

In `state.py`, route `humidity` alongside `temperature` from the existing ambient mapping. Return it as an additive `humidityPct` reading in each `heatingRooms` record. Reuse the reading shape, persistence, revision notifications, and retained-message handling. Accept finite numbers in 0–100 inclusive and update humidity independently of temperature. Keep the previous humidity observation on missing, null, or invalid input. Check producer samples for units, timestamps and any merged cached fields before treating a republished value as a new verified measurement. Check the Bathroom producer separately.

Verify a humidity-only payload, 0% and 100%, a temperature-only payload, rejected invalid values, wrong sensor topics, retained and replayed samples, and a previous database that has no humidity row. Update the API contract and verify both snapshots and whichever state replacement feed the client uses.

## Home Console Android

```text
┌─────────────────────────────────────────────┐
│ [room icon] Living room                   + │
│ Room           Target          Humidity     │
│ 20.5 °C        21 °C           47%  ◒       │
│ ● Fresh        ● Fresh         ● Fresh      │
│ ━━━━━━━━━━━━━━━━╺━│──────────────────  ↓   │
└─────────────────────────────────────────────┘
```

In `HomeApi.kt`, decode `humidityPct` as an optional numeric reading so older servers still render. In `MainActivity.kt`, reuse the Lights `RoomPictogram` path and styling with a compact size parameter if the default 44 dp footprint would raise the card height. Put it beside the room name. Keep the existing wide-screen grid and single column on narrow screens. Fit the three readings inside the existing rows and padding, with controls in expanded details. Preserve the existing thermostat-temperature fallback label and the Away action.

Show a rounded whole percentage and a drop with three visibly distinct fill levels plus an accessible Low, Medium, or High label. Proposed display bands are below 30%, 30–60% inclusive, and above 60%. Classify the displayed rounded percentage so the label and number agree at the boundaries. A missing reading shows a dash and has no level. A last-known value keeps its age and status visible.

Keep the existing verified-green check and its 30-second cutoff. Use `Fresh` while green, `<1m` for a known timestamp younger than a minute outside the green window, then whole-minute ages with the existing hour and day rollovers. Clearly distinguish last-known and missing values. Scope the text change to heating so other screens can keep their display policies. The shared clock can still update freshness boundaries without a changing seconds label.

In `TemperatureScale`, draw a thin center tick for the target on the existing measured-minus-target scale. The center represents zero difference, so it remains at the midpoint whenever the comparison is visible. Keep the direction icon and suppress the comparison when the measurements are unusable. Expose the target reference in the comparison's accessibility description.

Check exact boundary behavior at 29, 30 and 60 seconds, missing and stale readings, humidity bands, collapsed card dimensions against the previous screen, and expansion on phone and tablet. Confirm that tapping any collapsed room area only expands the card. Confirm that expanded edits still flow through the existing command and confirmation paths.
