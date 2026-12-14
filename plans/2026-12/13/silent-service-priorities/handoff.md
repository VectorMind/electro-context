# Home Automation handoff

Use the Home Automation checkout and Silent's systemd units. The system service manager requires administrator access. The existing SSH account could read process and service state, and `sudo -n` reported that a password was required.

Record effective CPU weights, service PIDs and restart counts before applying the temporary trial. The baseline weights were unset and all three services inherited the cgroup default of 100.

```sh
sudo systemctl set-property --runtime zigbee2mqtt.service CPUWeight=300
sudo systemctl set-property --runtime hue.service CPUWeight=300
sudo systemctl set-property --runtime influxdb.service CPUWeight=50
```

Verify `cpu.weight` in the three cgroups and confirm the services are active with the same PIDs. Repeat the Zigbee coordinator health check, Hue bridge reads, Home API state and a bounded socket history request. Observe collector continuity and sample CPU pressure during typical use. Compare a physical control action separately to cover the radio and automation paths.

If response or ingest worsens, restore the effective baseline using `systemctl set-property --runtime` with `CPUWeight=100` on the three units. Runtime properties expire on reboot. Return the before and after measurements and the proposed permanent deployment change, if any.
