# Home Automation and Home Console handoff

Home Automation owns the optional `roomApertures` snapshot data. Register the seven named Zigbee contact topics from the heat-cut configuration and reuse the state observation and freshness contract. Keep the existing heat-cut and history collection behavior. Deploy the Home API before the Android build when rollout is requested.

Home Console owns the room summary and visible alignment. Use a single icon per mapped room and keep its position independent of the room name and measurement widths. Preserve the Home layout when the API omits `roomApertures`.
