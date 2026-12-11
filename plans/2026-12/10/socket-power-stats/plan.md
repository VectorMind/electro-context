# Socket power statistics

Opened 2026-12-10. Silent's InfluxDB `mqtt` bucket is the source for socket power and accumulated energy. The dedicated reader is live. Extend the existing Home API and Android socket history flow. Keep missing and stale readings distinguishable from measured zero.

| Owner | Exit check |
| --- | --- |
| Home Automation Influx | An authorized administrator provisions a token with read permission limited to the `mqtt` bucket. The Home API loads it from its protected runtime file. |
| Home Automation API | Report average watts, peak recorded watts and counter-derived kWh for 24 hours and 30 days with metric-specific coverage. Normalize Shelly watt-minutes and Zigbee kWh, check counter resets and quantization, and preserve missing data. Compare a known variable load and a steady load with canonical raw queries. |
| Home Console | Show watts, peaks and kWh for representative complete, partial and missing histories. Retain the existing read-only controls and avoid implying a full-period average with inadequate coverage. |

Reuse bounded Influx queries with the existing API cache. Consider an hourly Influx rollup only after measuring higher query cost, and use Parquet and Polars if an offline archive or analysis later needs them.

[Initial Influx audit](audit.md) · [Socket inventory and history access](../../../../projects/home-automation/socket-inventory.md)
