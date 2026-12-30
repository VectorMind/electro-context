# Working on silent

Silent is the home server. It runs the home services, builds the Android app and holds the website's photo page. Recorded on 2026-12-26 from the running machine. Connect with `ssh silent`, from home or over the VPN. The alias is set up on the owner's computers.

| What | Place on silent | Owner of the details |
| --- | --- | --- |
| Home services | `~/raspi`, a checkout of `home-automation` | [Service names and roles](README.md#names) |
| Home App builds | `~/android` | [Build on silent](https://github.com/HomeSmartMesh/home-console/blob/main/android/README.md#build-on-silent) |
| Matter and Thread, since 2026-12-30 | Container `otbr`, user services `matter-server` and `matter-bridge`. The two services use the Node.js 22 in `~/.local/opt`. Pairing a device over Bluetooth still needs a USB adapter, and none is paired yet | [Matter to MQTT bridge](https://github.com/HomeSmartMesh/home-automation/blob/main/matter/bridge/README.md) |
| Website photo page | `~/dev/HomeSmartMesh/homesmartmesh.github.io` | [The page on silent](https://github.com/HomeSmartMesh/homesmartmesh.github.io/blob/main/tools/photos/README.md#the-page-on-silent) |
| Classic website | `~/dev/HomeSmartMesh/classic-website` | [classic-website](https://github.com/HomeSmartMesh/classic-website) |
| Blink cameras, read over the internet | `~/.config/blink`, one private folder per home | [Blink cameras](https://github.com/HomeSmartMesh/home-automation/blob/main/py/blink/README.md) |
| Codex and Claude Code | `~/.local/bin`, `~/apps/agent-runner` | [Agents on silent](agents-on-silent.md) |
| Media library | user services `media-library`, `media-library-drive` | [audio-context](https://github.com/VectorMind/audio-context) |

## Rules

- The services belong to one user. List them with `systemctl --user list-units --type=service`.
- Read [Privileged host operations](../../AGENTS.md#privileged-host-operations) before any `sudo`.
- Home services share the machine with builds. Run heavy work with low priority, as the build script does.
- Clone repositories to `~/dev/<GitHub organisation>/<repository>`. The older checkouts above stay where they are.
- Compare a running copy with its repository before changing it, because some checkouts are live.
- Keep `.env` files, sign-in files and the signing key on the machine. Never print or commit them.
