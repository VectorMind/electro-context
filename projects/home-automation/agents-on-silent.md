# Agents on silent

Codex and Claude Code run on [silent](silent.md) with full autonomy. Their helper, standing guidance and entry points are in [agent-runner](https://github.com/VectorMind/agent-runner), private for now. The checkout on silent is `~/apps/agent-runner`, and an edit there is live at once. [How the agents and the services work together](agents-architecture.md) has the diagrams.

- `agent-runner.service` is a user service and the single place that starts agent jobs. It listens on silent itself only, port 8095.
- `agent-watch.timer` reads the [open warnings of the home](https://github.com/HomeSmartMesh/home-automation/blob/main/alerts/README.md) every 5 minutes and starts an agent for urgent problems, 10 minutes after a restart and once a day. `use-cases.yaml` in that checkout switches these runs and holds the times.
- `routine.md` in that checkout holds the instructions for the runs without the owner. They act on urgent problems and only log the rest.
- `~/.local/state/agents/status.md` on silent lists what is known and what waits for a session with the owner. `notes/` beside it has one note per run by date, with its usage. Neither is in git.
- `home-automation/agents` in `drive_projects` on Google Drive has a digest of both for agents without access to silent, and a README that links the places. `agent-watch.timer` updates it after each change. Nothing is read back from there, so changes go into `status.md` on silent.
- `~/raspi/home-api/devices.py` approves the phones for the Home App, and [notifications](https://github.com/HomeSmartMesh/home-automation/blob/main/home-api/README.md#devices-and-notifications) go out from there too.
- `agent limits` shows what is left of both subscriptions. It also works as `ssh silent agent limits`.
- `~/.config/agents/AGENTS.md` links to `guidance.md` in that checkout. Both CLIs read it at every start.
- `/etc/sudoers.d/silent-agents` lets them reboot and restart the system services without a password.
