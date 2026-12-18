# Home Console device health and recovery

Add a dedicated **Health** entry alongside **Batteries** and **Services**. Show what each device has actually done, where recovery stopped, and the next action the user can take. Batteries retains its cell details, replacement history and editing flow. Start with Zigbee contact sensors on Silent, then extend the evidence model as other features and transports supply data.

The [current Zigbee baseline](baseline.md) and [protocol version inventory](zigbee-versions.md) cover every registered node. The [balcony investigation](../balcony-window-contacts/implementation.md#2026-12-15--remote-balcony-left-reinterview) supplies the initial recovery cases. The [battery plan](../../12/battery-change-history/plan.md) owns existing replacement data and provenance.

The [room inventory](rooms.md) shows the assignments available to Health. **All devices** groups them by room and has an explicit unassigned section. **Refresh parents** runs a single user-initiated network map with route collection disabled. The API correlates the result to the scan, saves the observed parent snapshot, and returns timed-out or failed status without discarding earlier evidence. Maps run directly in Zigbee2MQTT can also update the snapshot. There is no scheduled scan.

## Scope decision, 2026-12-18

The owner dropped the guided contact test and the **Contact test needed** status: an untested contact is not a failure. The rows, steps and acceptance points below that mention a contact test no longer apply. The bounded join is deployed. Remaining work is to use it once on a real device.

## What Home Console shows

Use phone rows, tablet table and device details. Default to **Needs attention**, with **All devices** also available in Health. Each row gives the location, an actionable summary and the age of the last device event. Details show the IEEE or transport identifier, current friendly name, model, observed parent where known, registration, interview and feature evidence, and the current recovery step. Include source and time and pair status colors with text.

| Summary | Evidence | What the app offers |
| --- | --- | --- |
| Bridge unavailable / status unknown | Bridge or ingestion is unavailable, or the inventory snapshot is stale | Show the last known state with its timestamp. Check the bridge before diagnosing devices. |
| Join needed | Expected device absent from a current registry, or explicit leave followed by confirmed absence | Start a bounded join session with target router, countdown and model-specific reset instructions. |
| Joining / interviewing | An active request or a fresh matching bridge event | Show the phase and timeout. Give model-specific wake instructions where relevant. Match a discovered device by IEEE. |
| Interview incomplete | Explicit timeout, failed interview or missing descriptors expected for this model | Offer one targeted reinterview with joining closed. Show whether expected descriptors were obtained. |
| Contact test needed | Registered device in an active commissioning or recovery session with no verified contact transition | Offer a guided open and close check. Match both fresh reported states to this device. Outside a session, a quiet contact remains registered and the details show any available feature evidence. |
| Contact change not seen | Guided check ended with only part of the sequence or no fresh contact event | Show the observed events, what is missing and which retry fits the evidence. |
| Last seen overdue | Registered device with a known cadence and overdue evidence while the bridge is healthy | Show the last real device message and expected cadence. Guide a power or reachability check before pairing again. |
| Working | Verified feature evidence with no current recovery issue | Show the feature and most recent evidence time. |

Keep the facts independent. A sensor can be registered, have an incomplete interview and still report contact changes. A previously verified door can go days without opening while check-ins continue. A Basic check-in or a republished cached contact value cannot establish a transition. Show parent evidence with a timestamp and distinguish the requested join target. Treat an empty descriptor as incomplete only for models where that structure is expected. The Sonos button offers a counterexample. Use model-specific check-in cadence and a grace period for overdue status. Event-only models with no known cadence show age and a guided feature test.

## Recovery in the app after the read-only release

The [heating Health handoff](../../10/heating-panel-and-recovery/heating-health-handoff.md) defines the heater warning and confirmed manual close action, which also appears in Heat Info.

1. **Check the service and test the feature.** For a registered sensor, start with a short guided check and show fresh evidence as it arrives. Preserve useful feature evidence through incomplete discovery.
2. **Retry discovery while the device is registered.** Use one targeted interview with joining closed. Time it to a natural wake event where possible, or show the model-specific short-press instruction and run one coordinated attempt. Track descriptor completeness separately from the bridge acknowledgement. A LUMI fallback or missing expected metadata leaves discovery incomplete even when the bridge returns `ok`. For MCCGQ11LM, skip manual contact reporting configuration because working peers send unsolicited contact events.
3. **Guide a join when needed.** Offer a user-initiated, time-limited permit window for the coordinator or a selected router. For a known device, show the location and expected IEEE before the long press. Match acknowledgement, expected device join or announce, interview, and feature check in that order. Show a different IEEE as unexpected. If no join event arrives, say which bridge events were missing and use RF evidence only where collected. Show the permit expiry and close the window when the session no longer needs it.
4. **Report the last confirmed step and the next action.** The app can reconnect without extending the join window. Use server-side expiry and action correlation. Another parent or direct coordinator can be tested after repeated failure on one path. Scope the first release to guided checks, reinterview and bounded permit join. Force removal stays outside the app workflow.

## Data and ownership

- **Home Automation** supplies a device health snapshot keyed by transport and stable hardware identity. For Zigbee, merge expected inventory with the latest retained bridge registry, bridge state and lifecycle events. Store last actual inbound and last feature observation separately. Reuse the current battery and coordinator health paths. Validate a normalized on-device message observer following the existing voltage extension, so MQTT cache cannot advance feature ages. Persist recent evidence and active recovery state with existing Home API storage.
- The bridge publishes raw interview status and endpoint data. Verify a supported way to surface explicit fallback or descriptor timeout. Where the source only shows success and missing expected descriptors, label it **Incomplete metadata** and leave the reason unknown. Use model expectations and working peers for the comparison.
- **Home Console** renders the shared snapshot and follows backend recovery sessions. Reuse the existing write authorization and idempotent request handling. Preserve the Batteries API for older clients. Add Health read access first, then guided feature checks and a targeted reinterview, then bounded permit join. Defer Zigbee-specific controls for other transports and show the evidence they can provide.

## Reporting expectations and alerts

The [Zigbee reporting assessment](../../13/zigbee-reporting/plan.md) is the configuration and verification workstream. Its [inventory](../../../../projects/home-automation/zigbee-reporting-inventory.md) records the current working hypotheses. Convert those findings into expectations per IEEE, endpoint, cluster and attribute. Keep provenance and validation state with each expectation, including installed model fingerprint, firmware, observation window and the point when it was verified.

| Stream | Expectation and evidence | Alert |
| --- | --- | --- |
| Configurable unsolicited reporting | Validate bind and attribute-level Configure Reporting status, read back where the device supports it, then measure fresh unsolicited reports across several expected intervals. Record chosen interval, reportable change and grace period. | Verified stream overdue or validated configuration drift. |
| Device-managed reporting and check-ins | Start from documented or converter defaults where available, then measure the actual cadence for that device. Keep provisional estimates visible while coverage is insufficient. | Overdue only against an expectation supported by evidence. |
| Poll-driven measurements | Track actual requests and responses with the expected polling interval. Keep the last response time and response delay independently. | Poll responses overdue or repeated failures. |
| Event-driven features | Verify controlled contact transitions, button actions or equivalent. Track a separate check-in if the model has one. | Guided test did not observe the event, or the independent check-in is overdue. Idle contact transitions have no periodic deadline. |
| Unknown or unsupported | Record the missing evidence, unsupported status or lack of a usable timing expectation. | Show the evidence gap for investigation. |

Qualify alerts with bridge and ingestion health, observation coverage and the model's cadence. A bridge outage should generate one service issue and pause device-level overdue alerts until evidence resumes. Show last genuine observation, expected interval, grace and source with the reason. Start with in-app attention and evaluate alert noise over a multi-day observation window before adding push delivery.

Configure every in-scope supported stream to its recorded policy where settings are missing or drifted. Verify already-correct settings before scheduling a write. Start with one device per fingerprint and firmware and change one stream at a time. Preserve its previous settings for rollback and record any measured cadence or battery trade-off before applying the same policy to peers. Use policy and observation scope for each attribute. A vendor version claim, saved configuration row or another device's acknowledgement alone cannot establish support. Track device-managed, event-only, polled and explicitly unsupported exceptions in the same inventory.

## Sequencing and effort

| Stage | Deliverable | Rough engineering effort |
| --- | --- | --- |
| Read-only Health | Backend state projection and replay cases, then phone and tablet views using the existing Batteries surface | 1–2 backend days, 0.5–1 Android day |
| Reporting expectations and attention | Inbound evidence collector, expected-state rules, retention, alert evaluation and display | 2–4 backend days, 0.5–1 Android day, plus several days of observation |
| Configuration verification | Validate current settings, repair missing or drifted supported streams, and verify unsolicited reports across intervals | Per fingerprint and firmware. Expect several coordinated sessions and longer wall-clock waits for sleepy or infrequent reporters. |
| Guided writes | Targeted interview and bounded permit join | Estimate after the read-only contract and state replay are verified. |

The backend is the larger part of the work. Start there with the registry, observer health, existing battery evidence and four balcony/office replay cases. A read-only release can ship before collection and reporting policies are complete by showing unknown evidence explicitly.

## Acceptance

- [ ] Render the same **Successful** bridge label differently for Balcony left, Balcony right, and working Office right. Left shows incomplete metadata and no verified contact transition. Right shows overdue contact with a saved descriptor. Office right and Balcony door show verified contact changes.
- [ ] Replay bridge outage, known device absence, join timeout, a different IEEE joining, descriptor fallback after a successful API acknowledgement, and a fresh open and close during commissioning. Confirm cached contact, rename republish and old session events cannot complete a current test.
- [ ] Verify a targeted reinterview with joining closed, a Sonos Front permit window, closure on finish and expiry, duplicate request handling, and safe behavior across app reconnect or service restart. Confirm actual endpoint and feature evidence after a recovery.
- [ ] On phone and tablet, preserve battery history, edits and age labels, including Hue and older backend payloads. Validate names and layout with live data. Verify every recovery result includes an actionable message, including timeout.
- [ ] Give every in-scope device a documented expectation or a documented exception. Verify observed cadence, poll coverage and no false overdue alerts from idle contact sensors, bridge downtime, cached payloads or unknown intervals. Keep configuration write, read-back and runtime verification independently auditable.
