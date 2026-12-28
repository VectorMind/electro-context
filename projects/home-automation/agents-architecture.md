# How the agents and the home services work together

Claude Code and Codex run on the home server as trusted agents. This page shows what starts them, what they do, and which repository owns which part. Paths and daily use are in [Agents on silent](agents-on-silent.md). State of 2026-12-28.

![The owner reaches the agents through the Home App, scripts and a terminal. A timer runs the checks of the home and starts agents. The agents look at the home services, repair them and write notes. A second timer sends each warning once to the phone.](agents-overview.svg)

| Part | Repository | Does |
| --- | --- | --- |
| [monitor/check.py](https://github.com/HomeSmartMesh/home-automation/blob/main/monitor/README.md) | home-automation | Says what is wrong right now. Changes nothing |
| [home-alerts](https://github.com/HomeSmartMesh/home-automation/blob/main/alerts/README.md) | home-automation | Remembers the warnings, and notifies each one once |
| [agent-watch](https://github.com/VectorMind/agent-runner#runs-that-the-server-starts) | agent-runner | Decides whether an agent starts without the owner |
| [agent-runner.service](https://github.com/VectorMind/agent-runner#how-it-works) | agent-runner | Runs every job, one per CLI at a time, and keeps chats, notes and usage |
| `agent notify` | agent-runner | Sends notifications to the approved phones |

A warning reaches the phone without any agent. An agent starts from the same checks, on its own path.

## What the agents do

![An urgent problem, a restart and the time of day start an agent without the owner. It repairs what does not work now and only logs the rest, in a note, the status file and a digest. Questions of the owner go through the same service.](agents-runs.svg)

- [use-cases.yaml](https://github.com/VectorMind/agent-runner/blob/main/use-cases.yaml) lists every way a run can start, and switches the three on the left.
- [routine.md](https://github.com/VectorMind/agent-runner/blob/main/routine.md) tells the runs without the owner what to repair and what to only log. [guidance.md](https://github.com/VectorMind/agent-runner/blob/main/guidance.md) applies to every run and helps to judge how serious an action is.

## The border between the two repositories

A proposal, not decided by the owner. No code has moved.

Both sides are scripts and timers, so the kind of code does not tell them apart. Two questions do:

- Would the home still need it without any agent? Then it belongs to **home-automation**.
- Would it be the same for another server with other services? Then it belongs to **agent-runner**.

The code crosses this border in two places today.

![Now, both timers run the same checks, and home-alerts needs agent-runner to reach a phone. Proposed, home-alerts alone runs the checks and agent-watch reads its warnings, and phones and notifications belong to home-automation.](agents-border.svg)

1. **One memory of problems.** Both timers run the same checks every 5 minutes, and each remembers for itself what is new. `agent-watch` would read the warnings of `home-alerts` instead. It keeps only which of them already started an agent, and reports a problem itself when the warnings are older than 15 minutes. The checks then run half as often, and the app, the phone and the agents see the same list.
2. **Phones and notifications move to home-automation.** A warning needs them also without agents, and the [plan for keys in the whole Home App](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/app-next/plan.md#device-keys-and-roles-for-the-whole-app) needs one list of devices anyway. agent-runner would call a command named in its `config.json` to announce an answer, so it stays usable without this home.

`agent problems` stays in agent-runner, because only it knows its sign-ins. home-alerts already reads it like any other check.

The first step is small and can be done alone. The second changes how phones sign in, so it fits best together with the keys for the whole app.

Other ways, not recommended:

- **Everything in home-automation.** One repository less, but agent code would be mixed into the home, against the decision that the repositories stay free of it.
- **All checks and warnings in agent-runner.** Then the warnings of the home would depend on the agents.
