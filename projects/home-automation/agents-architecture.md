# How the agents and the home services work together

Claude Code and Codex run on the home server as trusted agents. This page shows what starts them, what they do, and which repository owns which part. Paths and daily use are in [Agents on silent](agents-on-silent.md). State of 2026-12-28.

![The Home App talks only to the Home API, which knows devices and roles and passes the chat of admins on to the agents. One timer runs the checks and keeps the warnings, another reads them and starts agents. The agents look at the home services and repair them. Warnings and answers reach the phone through one program.](agents-overview.svg)

| Part | Repository | Does |
| --- | --- | --- |
| [Home API](https://github.com/HomeSmartMesh/home-automation/blob/main/home-api/README.md#devices-and-notifications) | home-automation | Knows the devices with their keys and roles, and passes the chat of admins on |
| [notify.py](https://github.com/HomeSmartMesh/home-automation/blob/main/home-api/README.md#devices-and-notifications) | home-automation | The only way to the owner's phone, for warnings and for answers of agents |
| [monitor/check.py](https://github.com/HomeSmartMesh/home-automation/blob/main/monitor/README.md) | home-automation | Says what is wrong right now. Changes nothing |
| [home-alerts](https://github.com/HomeSmartMesh/home-automation/blob/main/alerts/README.md) | home-automation | Runs the checks, remembers the warnings, and notifies each one once |
| [agent-watch](https://github.com/VectorMind/agent-runner#runs-that-the-server-starts) | agent-runner | Reads the open warnings, and decides whether an agent starts without the owner |
| [agent-runner.service](https://github.com/VectorMind/agent-runner#how-it-works) | agent-runner | Runs every job, one per CLI at a time, and keeps chats, notes and usage |

Agents are used from the Home App or from the command line. A warning reaches the phone without any agent.

## What the agents do

![An urgent problem, a restart and the time of day start an agent without the owner. It repairs what does not work now and only logs the rest, in a note, the status file and a digest. Questions of the owner go through the same service.](agents-runs.svg)

- [use-cases.yaml](https://github.com/VectorMind/agent-runner/blob/main/use-cases.yaml) lists every way a run can start, and switches the three on the left.
- [routine.md](https://github.com/VectorMind/agent-runner/blob/main/routine.md) tells the runs without the owner what to repair and what to only log. [guidance.md](https://github.com/VectorMind/agent-runner/blob/main/guidance.md) applies to every run and helps to judge how serious an action is.

## The border between the two repositories

Decided by the owner on 2026-12-28, and live since then. Both sides are scripts and timers, so two questions tell them apart:

- Would the home still need it without any agent? Then it belongs to **home-automation**.
- Would it be the same for another server with other services? Then it belongs to **agent-runner**.

![home-automation owns devices, checks, warnings and notifications. agent-runner owns the jobs, the decision when an agent starts, and the answers. The chat of admins, the open warnings, the text of answers and the problems of agent-runner cross the border.](agents-border.svg)

- **Checks:** all scripted checks are in home-automation. agent-runner only reads what is open.
- **Feedback to the owner:** agents have no way of their own to the phone.
- **Security:** devices, keys and roles are only a matter of the app and the Home API. SSH on the server allows everything and is out of scope.
- **Chat:** it is split. The page is in the Home App, the Home API decides who may use it, and agent-runner keeps the chats, because an answer belongs to a running CLI and its session. The Home API stores nothing of it.

The Home API can be down while an agent has to repair it. So `agent-watch` and `notify.py` don't need it to run, only the app does.
