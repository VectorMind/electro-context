# Zigbee2MQTT 2.14.4 migration on Silent

Opened 2026-12-13. Prioritize recurring Node heap failures documented in the [Silent baseline](../silent-service-priorities/implementation.md). Prepare a staged migration to stable 2.14.4 with Node 24 and the release-pinned pnpm 11.26.0. Track memory growth after cutover to determine whether the upgrade addressed the failures.

Use the existing x86-64 host, Z-Stack coordinator and serial connection, MQTT base topic, and paired network. Keep the 1.37.1 installation and runtime available for rollback. The running checkout has local configuration changes. Carry them through the supported configuration migration using a private copy of the complete data directory. Review the migration log and confirm that device names, network identity, topics, and the serial mapping survive. Keep the coordinator firmware upgrade outside this software change.

Adapt and test the three local extensions as separate migration inputs. The 2.14.4 loader uses `data/external_extensions/` and additional constructor arguments ahead of settings and logger. Publish options now carry the MQTT retain flag under `clientOptions`. Silent's shared MQTT broker allows anonymous clients, so the staged build uses [a small patch](local-extensions-only.patch) to load reviewed local files while disabling MQTT management of executable extension and converter files.

After staged installation and compatibility checks, obtain consent for the exact privileged switch, expected Zigbee downtime, and rollback. Never run two instances against the same physical coordinator or production topic. Return the pinned versions and verified checks before a cutover is scheduled.

[Owner handoff](handoff.md) · [One-time sudo setup](admin-setup.md) · [Preflight and rehearsal](implementation.md)
