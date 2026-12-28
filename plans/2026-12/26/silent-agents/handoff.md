# First session on silent

Done on 2026-12-26. Kept as a record.

Read the [host notes](../../../../projects/home-automation/silent.md) and [privileged operation rules](../../../../AGENTS.md#privileged-host-operations). Use `ssh silent`. Work outside `~/raspi`.

1. Check the intended Unix user, architecture, shell and user-service PATH. Inventory existing `codex` and `claude` binaries and versions. Check for API billing overrides by variable name only.
2. Install missing clients for that user using the official [Codex CLI](https://developers.openai.com/codex/cli/) and [Claude Code](https://code.claude.com/docs/en/setup) instructions. Avoid changing shared runtimes.
3. Run [`codex login --device-auth`](https://developers.openai.com/codex/auth/) for ChatGPT Plus and [`claude auth login`](https://code.claude.com/docs/en/cli-reference) for Claude Pro. The owner completes each browser flow. Avoid Claude `--console` and [`--bare`](https://code.claude.com/docs/en/headless). Verify with `codex login status` and `claude auth status`. Keep tokens and login links out of logs.
4. Reconnect. In an empty temporary Git repository, run each check without a TTY through a transient user service with the intended HOME and PATH. Use absolute binary paths if needed. Exclude API keys, paid overage and inherited integrations. Ask for no tool use.

   - `codex exec --ephemeral --sandbox read-only --json "Reply only OK without using tools"`
   - `claude -p --tools "" --no-session-persistence --output-format json "Reply only OK without using tools"`

5. Verify exit code zero, parseable output and final text `OK` for each. Confirm the subscription route in account usage. Record sanitized results and any renewal or quota limits in [implementation.md](implementation.md). If one login needs owner interaction, continue independent checks for the other.

Stop this milestone after both checks. No permanent listener, bot, service restart or device command is needed.
