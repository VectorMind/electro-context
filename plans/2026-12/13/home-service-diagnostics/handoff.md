# Services diagnostics handoff

Home API returns `GET /api/home/v1/services` when `service_diagnostics` is enabled. Its background thread keeps 24 hours of 30-second samples in `service-health.sqlite3` next to the Home database. Current CPU comes from the cgroup counter delta for the same systemd invocation. Current memory comes from `memory.current`. Journal reasons are normalized and limited to the last three restart entries per unit. Probes use a fixed local endpoint list. Android never supplies a shell command, URL, or unit name.

The Android screen polls while Services is visible and connected. The isolated LAN APK is `.cache/services-diagnostics/HomeConsole-Services-HomePreview.apk`. It uses the existing LAN CA and package `io.github.homesmartmesh.homeconsole.servicescheck`. It also includes the revised Home history preview, which labels its chart data as simulated. The usual Home Console builds can adopt the patch after verifying local changes in the owning checkout.

The [backend patch](backend-services.patch) and [Android patch](android-services.patch) were checked against their owning checkouts. Roll back Silent by restoring `server.py` and the API configuration from the private rollout backup and restarting `home-automation-api.service` in the user service manager. Keep intervening configuration edits when restoring the diagnostics setting separately.
