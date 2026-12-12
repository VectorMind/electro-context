# Home aperture indicators

Opened 2026-12-12. Add a dedicated Open, Closed or Unknown icon column on the Home lanes, aligned just before the thermometers. Give the icon room by recovering space between the climate values. Keep all seven lanes visible at the standard phone size.

Use the contact sets in Home Automation's `py/heating/config.json`. Living room owns the balcony door and both balcony windows and displays one window-shaped indicator. Office uses its two window contacts. Bedroom and Kitchen each use one. The Balcony climate lane, Hallway entrance door and rooms without a configured contact set have no indicator.

Expose observed Boolean contact states through the Home API. An aggregate is Open when any verified contact is open, Closed when all are verified closed, and Unknown otherwise. Retained packets and stale Zigbee snapshots cannot establish a current contact state. The live connection gates the display. Verify a door-only opening, a partially unknown group, a fully closed group, and an API without aperture data. Keep this slice read-only.

[Owner handoff](handoff.md) · [Implementation record](implementation.md)
