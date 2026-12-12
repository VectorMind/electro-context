# Battery change history and freshness

Opened 2026-12-12. This shared Home Automation and Home Console plan replaces the [battery inventory and views packet](../../11/battery-inventory-and-views/plan.md) and the [Home Console battery monitoring packet](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/09/batteries/plan.md).

## Current behavior and planned changes

| Area | Available today | Change in this plan |
| --- | --- | --- |
| Inventory and views | Live inventory by stable device identity, room and type. Attention first, By room and a sortable Table show cell count and format, reported percentage, voltage where available and Last seen. Expanded rows show the cell outline and reading ages. | Keep these views and carry forward compartment checks and live Hue rename verification. Add Changed since to each device and make it sortable in Table, with unknown dates last. |
| Status and freshness | Contact uses its own timestamp and is marked recent for up to seven days while the transport is connected. The low-charge color comes from device-reported percentage. Cached voltage and percentage retain their observation times. | Keep transport availability, device contact, battery observation age and replacement age independently identifiable. Label percentage as device-reported in details and make stale and missing readings clear. The seven-day window remains the baseline until device-specific evidence supports a change. |
| Replacement history | The live feed reads telemetry and static inventory. The earlier prototype showed sample history. | Show a durable history, the latest effective change and its source. Add a manual record form with a date defaulting to today, optional time and support for backdating. Allow correction or removal from history. |
| Installed cells | Inventory defines fixed format and quantity where verified. | Coin cells accept optional free-text brand. AA and AAA accept optional brand, chemistry, rechargeable status, nominal voltage and capacity, with reusable format-compatible presets users can add or edit. |
| Detection | InfluxDB has voltage and percentage for some devices. Sources can repeat stale battery values. | Use sustained voltage increases following a clear decline to record high-confidence changes automatically. Show weaker candidates in device details with optional confirm or dismiss actions. |

## What Home Console shows

Each device has a **Changed since** value, independent of **Last seen**. Use compact elapsed time such as `30 min ago`, `3.4 months ago` or `2.3 years ago`. Use day precision or coarser for date-only records, and show `Today` for a date-only record made for the current day. Show `Unknown` when no effective change is recorded. Details show the date, any supplied time, and whether the record was manual, user-confirmed or automatically detected. For a detected change, show that the date is estimated and keep the observation window available in details.

The manual form says to remove the old battery, record the change, then insert the new battery. Pre-fill the local date and time to the second when the form opens. The date and time are editable and the time can be omitted for historical entries.

The form uses the device's inventory format and quantity. For a coin cell, allow a brand such as Panasonic or Grundig. For AA and AAA, offer alkaline 1.5 V and NiMH 1.2 V as chemistry choices, and let the user enter other values or leave fields empty. The initial presets are user-supplied label values.

| Preset | Format | Chemistry | Nominal voltage | Capacity |
| --- | --- | --- | --- | --- |
| Dracutum rechargeable | AA | Unspecified | 1.5 V | 3600 mAh |
| Amazon Basics rechargeable | Pending format confirmation | NiMH | 1.2 V | 800 mAh |
| Dracutum rechargeable | AAA | Unspecified | 1.5 V | 1300 mAh |

Make the Amazon Basics preset selectable for a device after its format is confirmed. Snapshot the installed-cell details on each replacement so later preset edits preserve historical records. A user can record a change without selecting a preset.

## Storage and detection

Home Automation owns replacement events and presets on Silent. Store them in dedicated tables in the existing Home API SQLite database and include them in its backups. Use stable transport and hardware identity, a unique event ID, effective local date and optional time with timezone, recorded timestamp, source, and installed-cell metadata when available. Keep detection evidence, candidates and dismissals durable. Store one effective event when a user confirms or corrects a matching detection. Retrying a save or rerunning the detector must be idempotent.

InfluxDB remains the source of historical telemetry. Join it through verified device identity and alias history. Where genuine battery observations can be identified, estimate the usual variation and quantization from that device's history. Require a clear preceding decline, an upward step well above the device's normal variation and sensor resolution, and a higher level sustained across multiple independent observations. Use percentage as supporting evidence when meaningful. Calibrate thresholds and sample counts against labeled examples before enabling unattended writes. Cached or repeated payloads, unverified aliases, gaps that obscure the transition, isolated rebounds and percentage-only jumps do not qualify for automatic recording.

The Home API checks the previous 120 days every 84 hours. SQLite retains the last successful scan time across service restarts. The collector stores spontaneous voltage reports as they arrive. The detector requires samples on five distinct days before and three after a step. An operator can run a read-only preview on Silent using the Home API runtime Python and `battery_detection.py --config ~/.config/home-automation-api/config.json`. Both paths report scan coverage and match counts. Preview does not modify SQLite.

Manual records and user confirmations are authoritative within a matching replacement window. A high-confidence detection can record an estimated event without prompting and advance Changed since when it represents a newer change. Weaker candidates may be confirmed or dismissed from device details without blocking the app or repeating a dismissed prompt. An unresolved candidate leaves Changed since unchanged. Automatic detection leaves brand, chemistry and capacity unknown unless the user supplies them.

Record each manual change independently, even when two changes are close together. Changed since always uses the latest effective event. If the app later shows typical battery life, compute it per device from completed intervals between adjacent user-recorded or user-confirmed changes. Exclude intervals shorter than seven days from the typical-life estimate by default. Keep the two events in history, and start the next interval at the second event. Do not join intervals across an intervening replacement or count the current incomplete interval. Show a typical value only after at least three eligible intervals.

## Exit checks

- Home Automation adds the SQLite migration, replacement and preset API, and detector. Verify restart persistence, retry deduplication, historical names, date-only and timestamped changes, backdating, correction, and older clients reading the existing battery feed.
- Replay the PC button's flat 100% and 3.005–3.025 V history, the Office weather sensors' noisy increases, and known replacements or labeled fixtures. Confirm flat, sparse and cached data produce no automatic event. Confirm noisy cases stay optional and a sustained rise after steady decline records one event without user input. Verify matching manual records take precedence and dismissed candidates stay dismissed.
- Home Console verifies Changed since on phone and tablet, a manual record without extra fields, coin-cell brand, reusable and editable AA/AAA presets, and detected history with optional review. Check low percentage with recent contact, stale telemetry with good contact, and missing values.
- Carry forward battery compartment checks and verify that a Hue rename updates the displayed name while preserving device identity, telemetry history and recorded replacements.
