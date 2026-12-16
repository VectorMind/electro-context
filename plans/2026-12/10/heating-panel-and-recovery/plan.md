# Heating panel and Eurotronic recovery

Opened 2026-12-10. [System overview](../../../../projects/home-automation/README.md)

The collapsed Android heating cards need ambient relative humidity and the room pictograms used by Lights. Keep the current wide layout and collapsed height. Show Room, Target, and Humidity above the read-only temperature comparison. Keep room edits in expanded details. Use stable freshness labels under one minute and whole-minute ages thereafter. Add a target reference to the comparison bar if it fits within its current footprint.

The Eurotronic investigation covers how to tell loss of reporting from loss of radio reachability, and when Zigbee2MQTT can recover a device remotely. [Recovery analysis](recovery.md) · [Guided recovery design](guided-recovery.md)

[Unwanted heating failure cases](unwanted-heating.md) record community and vendor evidence, detection signals, and the proposed supervised recovery checks. The [December 15 Living incident](living-heat-2026-12-15.md) includes the observed warming, rejoin and live valve checks.

The [December 16 radiator valve trials](radiator-valve-trials-2026-12-16.md) record Bedroom warming after a direct open command, the Office closed-valve comparison and both recoveries to automatic regulation.

The [heating Health handoff](heating-health-handoff.md) specifies the unexpected-heat warning, emergency close in Health and Heat Info, and offline and supervised acceptance cases.

| Owner | Exit check |
| --- | --- |
| Home Automation API | Ambient relative humidity reaches each room record with independent observation metadata. Other sensor topics, retained state, and invalid or missing values behave as specified in the handoff. |
| Home Console | Phone and tablet show the same three readings and stable freshness. Room icons match Lights. Collapsed cards stay read-only and preserve their dimensions. Expanded controls continue to work. |
| Home Automation Zigbee tooling | Capture one affected valve before and after a correlated configure attempt, then classify whether it recovered remotely or needed physical intervention. Evaluate a report-only recovery policy before enabling it. |

[Owner handoff and acceptance cases](handoff.md) · [Implementation and verification](implementation.md) · [Office setpoint diagnostic](office-setpoint.md) · [Compact card layout](compact-cards.md) · [Bedroom reporting pilot](bedroom-reporting.md)
