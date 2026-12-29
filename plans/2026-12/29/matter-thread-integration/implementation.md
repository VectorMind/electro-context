Status: Open

# Matter over Thread evidence

No installation or bench work yet. On 2026-12-29 the plan was written from the two repositories, the npm packages `matter-server`, `@matter-server/ws-client` and `@matter-server/ws-controller` 1.6.2, and the public sources in [research.md](research.md).

## Bridge, 2026-12-29

Written in [home-automation/matter/bridge](https://github.com/HomeSmartMesh/home-automation/tree/main/matter/bridge), on the branch of its pull request until that is merged. 30 tests pass. The last one runs the real Matter Server 1.6.2, the bridge, a broker and a device simulated with matter.js 0.18.2:

- pairing by code, name, removal
- temperature, humidity, battery, contact, plug switched from MQTT, double and long press
- a window opened and closed again within one report. The attribute showed no change, but the device's events did
- a contact that changed while the bridge was stopped, reported at its next start

Limits of this evidence:

- The simulated device joined over the local network. Bluetooth, Thread, sleep and radio loss were not involved.
- The machine used for the test has no IPv6. Matter ran over IPv4 there, with a temporary shim outside the repository. Without the shim the end-to-end test is skipped. **Run it once on Silent**, where IPv6 exists.
- The service files were not started.
