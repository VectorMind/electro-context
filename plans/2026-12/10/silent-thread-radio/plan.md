# Silent USB radio names and Bathroom Thread

Opened 2026-12-10. Silent's Thread router was restarting against a missing USB tty, and the Bathroom app had no ambient readings. Use the Rovi convention of role-named udev links and match unique USB serials where available. The [Home Automation recovery runbook](https://github.com/HomeSmartMesh/home-automation/tree/main/matter/silent-otbr) records diagnostics. The Raspi checkout on Silent owns the privileged installer and exact rules under `~/raspi/matter/silent-otbr/`.

| Exit check | Status |
| --- | --- |
| Identify both radios by their USB descriptors | Verified after reconnecting the nRF52 |
| Verify stable link rules select the intended hardware | Installed rules matched the Raspi files, and both aliases resolved to the verified radios after activation. |
| Verify the Thread router remains healthy and the tag publishes | Router returned to leader. Bathroom reported after the sensor power cycle. |
| Move service references to the stable aliases | Both configs and the OTBR guard use the stable aliases. Pending confirmation that each daemon opens its alias after the next scheduled service start. |

[Implementation evidence](implementation.md)
