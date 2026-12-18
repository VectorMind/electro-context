Status: Closed on 2026-12-18

Reopened 2026-12-17 and narrowed to the user service cutover. The CPU weight trial is dropped. The earlier closing note said the heap failures predate the 2.14.4 migration, and none have recurred.

## Baseline on 2026-12-13

Silent had four logical CPUs, 4.2 GiB available memory, and 132 GiB free on the root filesystem. InfluxDB reported 7.28 GB of shard data and 36 MB of WAL data. A 30-second systemd cgroup sample measured 15.49% of one logical CPU for Zigbee2MQTT, 11.71% for InfluxDB, 0.10% for Hue automation, and 0.78% for Mosquitto. The 60-second CPU pressure reading was 1.88%, and memory and I/O pressure were zero in the baseline snapshot.

Five transaction-matched Zigbee2MQTT coordinator health requests succeeded over MQTT with a median of 13.9 ms and a maximum of 14.9 ms. Five direct Hue bridge reads had a median of 14.2 ms and a maximum of 35.7 ms. Seven Home API loopback state reads had a median of 7.55 ms and a maximum of 7.91 ms. Seven InfluxDB loopback health reads had a median of 2.03 ms and a maximum of 11.57 ms. These measurements cover service reads and coordinator checks. Physical control latency is pending.

The existing socket history returned all 13 meters in 10.8 ms. Three consecutive requests for the same meter's 30-day history took 66.5, 7.2, and 3.8 ms. The endpoint caches history, so consecutive request times include possible cache hits.

The Zigbee2MQTT journal shows Node.js heap exhaustion followed by restarts on December 11 at 16:13 CET and December 12 at 17:42 CET. The systemd restart counter reached 164. At baseline the Node child used about 1.48 GiB RSS, with no configured cgroup memory limit and zero cgroup OOM events for the running service. The last failures are a memory investigation independent of CPU prioritization.

The temporary priority trial is pending administrator access. Silent rejected the noninteractive sudo check because it required a password.

## Cutover on 2026-12-18

The owner ran the move for Heat Cut, Astro, Bathroom and PC Power. Each runs as `wass` under the user manager, is enabled there, and has its system instance disabled. All four connected without a restart, and Astro answered over HTTP. An open-and-close cycle of the office right window closed and restored the valve through the moved Heat Cut.

Watchbots was stopped and disabled, then archived. The unit files in Home Automation match the new placement. The Services page lists the moved services.

The move took the four services out of Promtail's system-unit filter, so their logs stopped reaching Loki. The corrected filter is in Home Automation commit `905061d` and takes effect when Promtail restarts. The [Living Room valve packet](../../18/living-shelly-valve/plan.md) tracks that restart.
