# What agent-runner borrowed from similar projects

Research of 2026-12-26, before agent-runner was written. The owner wants no framework and no lock-in, so none of these was adopted whole. Facts about other projects and vendors are from that day.

| Project | What it is | Taken from it |
| --- | --- | --- |
| [ai-limits](https://github.com/npgrosser/ai-limits) | One Python file that asks both CLIs for their limits | Reused, in `vendor/ai_limits` of agent-runner |
| [NanoClaw](https://github.com/nanocoai/nanoclaw/blob/HEAD/docs/scheduled-tasks.md) | Small OpenClaw alternative, agents in containers | A plain script looks first, and wakes the agent only when something is wrong |
| [agent-homelab](https://github.com/OliverKrr/agent-homelab/blob/HEAD/docs/lessons/claude-code-hosting.md) | Ansible setup for Claude Code on a home server | One job per CLI at a time, because it lost a sign-in to two parallel runs |
| [takopi](https://github.com/banteg/takopi/blob/HEAD/docs/reference/specification.md) | Telegram bridge for both CLIs | Ideas only: progress in one message, cancel, one job per conversation |
| [cc-connect](https://github.com/chenhg5/cc-connect) | Bridge from many agents to many chat platforms | Nothing. It shows how large the general version gets |
| [OpenClaw](https://github.com/openclaw/openclaw) | Full assistant platform | The regular look around without a question |

## Lessons that may still matter

- When many services fail together, the host is probably short of memory. Restarting them all makes it worse.
- Routine jobs could stop below, say, 20% of the limits, so that an emergency still finds quota. Not built.
- Pause a job that keeps failing. NanoClaw does after eight failures in a row.
- Keep simple restarts in systemd. An agent needs internet and quota, which may be missing when things go really bad.
- Start `claude -p` with `</dev/null`, or it reads piped input as part of its prompt.
- The `get_usage` request that ai-limits sends to Claude Code was not found in the public documentation, so an update can break `agent limits`.
- `claude -p` draws from the plan's limits. A separate billing for it was announced and paused in June 2026, so it could return.
- Call the official CLIs and never extract their tokens.

## Ideas for messaging, parked

From the plan for the chat on the phone, whose other parts are built in the [Home App](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/agents-chat/plan.md):

- Telegram would accept fixed commands only, such as status, limits and cancel, so that somebody who takes over the account can't start an agent.
- A critical request could wait as a card in the Home App until the owner approves it with a fingerprint, and expire without an answer. Questions about hostnames or projects would not protect, because the answers are public.
