# Agents on silent

Codex and Claude Code run on [silent](silent.md) with full autonomy. Their helper, standing guidance and entry points are in [agent-runner](https://github.com/VectorMind/agent-runner), private for now. The checkout on silent is `~/apps/agent-runner`, and an edit there is live at once.

- `agent-runner.service` is a user service and the single place that starts agent jobs. It listens on silent itself only, port 8095.
- `agent-watch.timer` runs the [checks of the home](https://github.com/HomeSmartMesh/home-automation/blob/main/monitor/README.md) every 5 minutes and starts an agent for urgent problems and once a day. `~/.config/agent-runner/config.json` holds the time.
- `agent limits` shows what is left of both subscriptions. It also works as `ssh silent agent limits`.
- `~/.config/agents/AGENTS.md` links to `guidance.md` in that checkout. Both CLIs read it at every start.
- `/etc/sudoers.d/silent-agents` lets them reboot and restart the system services without a password.
