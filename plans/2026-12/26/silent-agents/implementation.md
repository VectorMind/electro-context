Status: Open

2026-12-26 — Plan and [first-session handoff](handoff.md) prepared. No host changes made.

2026-12-26 — Both clients installed for the normal user with their official installers, without `sudo`. `~/.bashrc` now adds `~/.local/bin` to the PATH before its interactive check, so `ssh silent claude` and `ssh silent codex` work. A user service needs that folder in its own PATH. The earlier Codex sign-in is rejected and Claude Code reports no sign-in. The old Codex model setting `gpt-5.2` was removed because the new client no longer knows it. `~/raspi` and the running services are unchanged. The earlier settings are in `~/.config/agent-install-backup-20261226` on silent.

| Check | Codex CLI | Claude Code |
| --- | --- | --- |
| Installed version and executable | 0.180.0, `~/.local/bin/codex` | 2.1.358, `~/.local/bin/claude` |
| Subscription sign-in | Plus, waiting for the owner | Pro, waiting for the owner |
| Headless user-service test after reconnect | Pending | Pending |
| Billing route verified | Pending | Pending |

Record the test date, outcome and any blockers here. Keep raw output and credentials off GitHub.
