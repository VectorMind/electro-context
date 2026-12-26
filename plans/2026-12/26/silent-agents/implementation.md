Status: Open

2026-12-26 — Plan and [first-session handoff](handoff.md) prepared. No host changes made.

2026-12-26 — Both clients installed for the normal user with their official installers, without `sudo`. `~/.bashrc` now adds `~/.local/bin` to the PATH before its interactive check, so `ssh silent claude` and `ssh silent codex` work. A user service needs that folder in its own PATH. The earlier Codex sign-in is rejected and Claude Code reports no sign-in. The old Codex model setting `gpt-5.2` was removed because the new client no longer knows it. `~/raspi` and the running services are unchanged. The earlier settings are in `~/.config/agent-install-backup-20261226` on silent.

2026-12-26 — The owner signed in to both. The short headless checks pass over plain SSH and from a transient user service. Both then answered one read-only question about the home services in `~/raspi`, Codex in 86 seconds and Claude Code in 110 seconds. The checkout stayed clean. A headless run cannot ask for approval, so commands that were not allowed in advance were refused. In `claude -p`, put the question before `--allowedTools`, which otherwise takes it as a tool name.

| Check | Codex CLI | Claude Code |
| --- | --- | --- |
| Installed version and executable | 0.180.0, `~/.local/bin/codex` | 2.1.358, `~/.local/bin/claude` |
| Subscription sign-in | ChatGPT sign-in works, 2026-12-26 | Pro sign-in works, 2026-12-26. It reports an expiry on 2027-01-23 |
| Headless user-service test after reconnect | `OK`, exit 0 | `OK`, exit 0 |
| Billing route verified | ChatGPT sign-in, no API key variable set. Account usage page not checked | Pro sign-in, no API key variable set. Account usage page not checked |

Record the test date, outcome and any blockers here. Keep raw output and credentials off GitHub.
