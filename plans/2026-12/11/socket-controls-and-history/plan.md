# Compact socket rows, relay controls, and power history

Opened 2026-12-11. The deployed Sockets screen places a full chart in each variable-power row. Its power age can also add a separate line on a live-state refresh. Keep the compact layout stable, expand history on demand, and enable individually allowed relay commands.

| Owner | Exit check |
| --- | --- |
| Home Console | Keep socket summaries steady as readings and energy totals change. Put a small 24-hour sparkline to the left of the watts. Expand it into the same hourly peak line and show all three kWh totals in the chart footer. |
| Home Automation API | Publish relay capability and current write readiness. Confirm individually allowed relay commands from reported state after MQTT publication. Reject commands to TV, Routers and servers, PC, Dishwasher, Microwave, Washing machine, and Dryer. |
| Home Automation API | Supply peak watts per completed hour for 24 h, energy per completed UTC day for 30 d, and energy per UTC calendar month within 365 d. Keep missing buckets distinct from measured zero. The first and last monthly buckets can be partial. |
| Home Console and Home Automation | Verify compact row position over live refresh, consistent hourly lines, on-demand daily and monthly bars, and reconciled energy totals. Confirm an allowed relay with the fixture and verify the protected switches stay disabled. |

[Implementation and verification](implementation.md)
