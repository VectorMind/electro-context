# Balcony window contact recovery

Restore reliable open and closed reports from the two balcony windows, or document which test stage fails and what supports repair or replacement. The contacts feed the Living room aperture indicator. Use the [Zigbee investigation workflow](../../../../projects/home-automation/zigbee-investigations.md) for capture and evidence handling.

## Starting evidence

| Sensor | IEEE address | Evidence to verify on Silent |
| --- | --- | --- |
| Balcony window left | `0x00158d000272623b` | Listed in the Home Automation checkout's `devices.yaml` and the aperture configuration. Absent from the December 13 Zigbee endpoint inventory. Confirm the live registration, aliases and last fresh report. |
| Balcony window right | `0x00158d0002760208` | Listed in the December 13 Zigbee endpoint inventory. Zero inbound frames in the 3 h 50 min sample. The database last contact recorded in that assessment was 2025-11-30 14:37:25 CET. Confirm the current state and physical sensor identity. |
| Balcony door, candidate control | `0x00158d0002518c83` | Nearby MCCGQ11LM. Confirm fresh traffic before using it as a control. An office window contact is a fallback. |

Both window sensors are recorded as Aqara MCCGQ11LM with one CR1632 each. Existing peers report contact events and device-managed check-ins. The converter models roughly hourly check-ins, so a quiet five-minute window only bounds what the sniffer saw in that window. [Reporting inventory](../../../../projects/home-automation/zigbee-reporting-inventory.md) · [Battery inventory](../../../../projects/home-automation/battery-inventory.md)

## Test sequence

1. **Preflight and passive baseline.** Verify SSH to `silent` and `sniffer`, the live coordinator channel and runtime, receiver traffic and timestamps on both hosts. Check the registry and last genuinely inbound traffic for both IEEE addresses. Note short addresses and parent or router evidence when available. Put the sniffer near the windows and capture about five minutes with the sensors undisturbed and joining closed. Correlate candidate traffic with the Silent journal and MQTT. Mark an empty or undecodable capture separately from a valid capture with no attributed frames.
2. **Coordinate short presses.** Start a fresh capture and tell the operator when it is live. Cue one short press on left and one on right with distinct timestamps. Record LED response or lack of it. Then cue separate open and close transitions on each window and on a working control if available. Compare transmitted frames, ACKs or retries, coordinator receipt, and fresh `contact` values. Record whether the reports reach the Living room aperture indicator.
3. **Coordinate a short permit-join trial with left.** Start the capture and log watch before opening a bounded join window. Confirm the chosen permit scope and its active state. At the operator cue, hold the left sensor's reset button for about five seconds until the blue LED blinks. Close joining when the trial ends and verify closure. Follow any association or rejoin request, responder and status, address change by IEEE, device announce, interview where applicable, and first real contact reports. Preserve the existing device records and names when starting the trial. If the evidence points to the join path, consider a separate attempt near the coordinator with coordinator-only permit join. Test right separately if its evidence warrants a join attempt. [MCCGQ11LM pairing instructions](https://www.zigbee2mqtt.io/devices/MCCGQ11LM.html#pairing) · [Zigbee2MQTT permit join](https://www.zigbee2mqtt.io/guide/usage/pairing_devices.html)
4. **Review the first three captures and test power if needed.** Identify the last confirmed step for each sensor. For a sensor showing no LED or credible RF response, or evidence consistent with weak power, fit a known-fresh CR1632 and record the time. Repeat the same short-press and magnet tests at the same position. If necessary, repeat the bounded join and then compare near the coordinator, changing one condition at a time. Compare against a working same-model sensor using a short press and magnet transitions without resetting that control.
5. **Test the unopened spare.** Record the model and any visible hardware revision, and capture firmware/build identifiers if the interview exposes them. Pair it under a distinct test name. Compare join, contact reports and sustained check-ins under matching conditions, including at the balcony. Record whether the original sensors or the spare can serve each position. Keep the final window name mapped to the intended IEEE identity and verify the aperture consumer after any replacement.

## Interpreting the results

| Observation | Follow-up |
| --- | --- |
| Control frames are visible, but a target shows no LED or RF response even with a known-fresh cell nearby | Check battery seating and contacts. Repeat with matching test conditions before calling the unit likely defective. |
| Target frames show retries or a router MAC ACK | Identify which hop responded and check Silent for receipt. A MAC ACK confirms the immediate hop only. |
| A join request appears | Identify which device answered and record its status. An explicit rejection supports a rejection finding for that responder. A missing response leaves the reason open. |
| Join or announce succeeds, but interview or contact reporting stalls | Check the last completed stage, retry under controlled conditions if justified, and compare the same stage on the spare. |
| Silent receives updates, but the window state is wrong | Check the magnet gap and alignment, then trace fresh MQTT state through the aperture consumer. |
| Sensors work near the coordinator or after rejoin, then drop again at the balcony | Compare observed parent or router, placement and behavior over time. Compare revisions if available. Attribute a firmware issue only if the evidence supports it. |

## Exit checks

- [ ] Record the passive, short-press and left permit-join results with UTC action times, capture references and matched Silent evidence.
- [ ] Record per-sensor power and control results if needed, plus the spare's join, contact and sustained check-in results.
- [ ] For each restored or replaced window contact, verify fresh MQTT `contact=false` on opening and `contact=true` on closing at the installed position, along with the expected aperture indication.
- [ ] Observe installed contacts through the next day for spontaneous check-ins and repeat a physical transition. If recovery fails, record the strongest supported diagnosis, what remains unproven, and the repair or replacement decision.
- [ ] Record lessons for future MCCGQ11LM incidents and link original captures in private project Drive with SHA-256, or record their protected Pi paths while archiving is pending.
