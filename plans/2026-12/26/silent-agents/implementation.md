Status: Open

2026-12-26 — Plan and [first-session handoff](handoff.md) prepared. No host changes made.

2026-12-26 — Both clients installed for the normal user with their official installers, without `sudo`. `~/.bashrc` now adds `~/.local/bin` to the PATH before its interactive check, so `ssh silent claude` and `ssh silent codex` work. A user service needs that folder in its own PATH. The earlier Codex sign-in is rejected and Claude Code reports no sign-in. The old Codex model setting `gpt-5.2` was removed because the new client no longer knows it. `~/raspi` and the running services are unchanged. The earlier settings are in `~/.config/agent-install-backup-20261226` on silent.

2026-12-26 — The owner signed in to both. The short headless checks pass over plain SSH and from a transient user service. Both then answered one read-only question about the home services in `~/raspi`, Codex in 86 seconds and Claude Code in 110 seconds. The checkout stayed clean. A headless run cannot ask for approval, so commands that were not allowed in advance were refused. In `claude -p`, put the question before `--allowedTools`, which otherwise takes it as a tool name.

2026-12-26 — The owner asked for full approval, so that the agents can act while nobody is there. Codex has `approval_policy = "never"` and `sandbox_mode = "danger-full-access"` in `~/.codex/config.toml`, tested with commands that need the network and folders outside the checkout. Claude Code still asks for approval, until the owner sets `permissions.defaultMode` to `bypassPermissions` in `~/.claude/settings.json`. Both read the [standing guidance](../../../../projects/home-automation/agents-on-silent.md) from `~/.config/agents/AGENTS.md`. A `sudo` rule for restarting the system services and rebooting is prepared in `~/.config/agents/silent-agents.sudoers`, not installed.

2026-12-26 — The owner switched on full approval for Claude Code and installed the `sudo` rule. Both are tested, without a reboot. [agent-runner](https://github.com/VectorMind/agent-runner) holds the first command, `agent limits`, the entry point map and the guidance. It is tested over SSH and from a user service.

2026-12-27 — The agent service runs on silent as the user service `agent-runner.service`, on silent itself only, port 8095. It is the single place that starts jobs, one per CLI at a time, with auto mode, conversations that can change agent, `agent ask` and a test page. Tested offline with stand-ins and with real questions to both.

2026-12-27 — The test page and its key are removed, since the Home App replaces them. The service sends notifications about finished answers through Firebase, from Home App 0.17.0 on. The sending key is only in `~/apps/agent-runner/private` on silent.

2026-12-27 — The owner approved the triggers and asked for a daily look around on top. The timer `agent-watch` runs the [checks of the home](https://github.com/HomeSmartMesh/home-automation/blob/main/monitor/README.md) every 5 minutes. New urgent problems start an agent, others send a notification, and an agent looks around once a day. The rules are in the README of agent-runner.

2026-12-27 — At the owner's request the daily look is at 17:00, and the unattended runs share one status file, a controlled memory only for them. Issues that are not urgent are logged there for a session with the owner. agent-runner saves a dated note with the usage after each run.

2026-12-27 — At the owner's request a digest of the status file and the notes is on Google Drive, in `home-automation/agents` of `drive_projects`. It uses the rclone connection that silent already had. Tested with real uploads from the timer service.

2026-12-28 — Plans compared with what runs on silent. The open points are in the [plan](plan.md#state-on-2026-12-28).

2026-12-28 — `use-cases.yaml` in agent-runner lists what starts an agent and controls the runs without the owner. New is a run 10 minutes after silent restarted. Unit tests pass, and one pass with a pretended restart sent the right job to a stand-in for the service. A real restart has not happened since. [Agents and services with diagrams](../../../../projects/home-automation/agents-architecture.md) also holds the proposal for the border to home-automation. agent-runner commit `8b6036a`.

2026-12-28 — Checks, warnings, notifications, devices and roles moved from agent-runner to home-automation, after the owner agreed to the border and widened it. The gateway sends the chat to the Home API, which checks the device and passes it on. Both test suites pass. On silent, a temporary device went through the real gateway: refused without approval and as `user`, let in as `admin`, out after its removal. Firebase accepted a notification for the phone in a check that sends nothing. The approved phone kept its key and its Firebase token. Commits: home-automation `d9514f1`, agent-runner `3deb90a`. The state before is in `~/.local/share/agent-runner-before-2026-12-28` on silent.

2026-12-28 — The daily check at 17:01 brought the first real notification through `notify.py` of home-automation. The owner saw it on the phone.

| Check | Codex CLI | Claude Code |
| --- | --- | --- |
| Installed version and executable | 0.180.0, `~/.local/bin/codex` | 2.1.358, `~/.local/bin/claude` |
| Subscription sign-in | ChatGPT sign-in works, 2026-12-26 | Pro sign-in works, 2026-12-26. It reports an expiry on 2027-01-23 |
| Headless user-service test after reconnect | `OK`, exit 0 | `OK`, exit 0 |
| Billing route verified | ChatGPT sign-in, no API key variable set. Account usage page not checked | Pro sign-in, no API key variable set. Account usage page not checked |

Record the test date, outcome and any blockers here. Keep raw output and credentials off GitHub.
