# Home history Level 1 phone test

Opened 2026-12-13. Implement the selected Shared Timeline design as the first Home expansion level. Preserve the normal Home layout and room actions when collapsed.

For the selected room use one rolling 24-hour time domain ending at the server's query time. Label the left edge **24h ago** and the right edge **Now**, with shared intermediate ticks across all lanes. Show humidity above the red temperature curve, followed by grey-to-red Heating demand and sky-blue Opening. Put the measured min and max on the humidity, temperature, and heating-demand label rows so the values do not change the plot widths. Demand represents requested valve opening. Hatch periods without a verified reading. Show one lane per configured contact. Draw durations at their real time positions with a 1 px visual minimum and expose timestamps through the summary. Heating demand and Opening omit legends.

Below the tracks, tapping the opening count and recorded open duration reveals sensor name, exact open and close times, duration, and unknown periods. Count observed opening transitions and use the union of open periods for room duration. Repeated state reports must not create extra openings. A boundary-spanning confirmed interval contributes time within the selected period. A missing initial state and collection gaps remain unknown. Rooms without an aperture have no Opening section.

The first install is an isolated debug build against the owning repo's loopback fixture. Cover one-minute and overlapping events, carried-in and unclosed intervals, stale demand, no configured contacts, and an API returning no history. After the fixture phone test, add the read-only history endpoint on Silent and verify a physical open and close against the deployed client. Level 2 and lighting history stay outside this release.

[Owner handoff](handoff.md) · [Status](implementation.md)
