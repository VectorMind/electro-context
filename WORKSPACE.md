# The development folder and a new computer

All repositories sit in one development folder, sorted by GitHub organisation, such as `<dev>/VectorMind/electro-context`. The folder can have any name and place. The rules and notes use paths relative to it.

## Where each topic starts

Each repository has its own `AGENTS.md`. Read it before changing anything there. Most of these repositories are public.

| Topic | Repository, also the path in the development folder | Start here |
| --- | --- | --- |
| Map of all electronics and home projects | `VectorMind/electro-context` | [README.md](README.md), current work in [plans/open.md](plans/open.md) |
| Website with projects and photos | `HomeSmartMesh/homesmartmesh.github.io` | `AGENTS.md`, open questions in `OPEN-POINTS.md` |
| Home App for Android | `HomeSmartMesh/home-console` | `AGENTS.md`, builds in `android/README.md` |
| Home services | `HomeSmartMesh/home-automation` | `AGENTS.md` |
| Agents on silent: state, open points, decisions | `VectorMind/electro-context` | [Agents plan](plans/2026-12/26/silent-agents/plan.md), then [how it fits together](projects/home-automation/agents-architecture.md) |
| Agent service on silent, private repository | `VectorMind/agent-runner` | `README.md`, interface in `api.md` |
| Home server silent | none | [silent.md](projects/home-automation/silent.md) |
| Which agent keeps a memory of its own, on which computer | none, changes too often | `hosts/AGENT-MEMORY.md` in the Google Drive projects folder. Update it after every check or change |
| Thread SensorTag | `HomeSmartMesh/nrf52_thread_sensortag` | [Revival plan](plans/2026-12/26/thread-sensortag-revival/plan.md) |
| Voronoi editor | `WebSVG/voronoi-context`, with the code in `WebSVG/voronoi` | `README.md` and `AGENTS.md` in `voronoi-context`, current work in its `plans/open.md` |

## Set up a new computer

1. Install Git, Node.js 24 and Python. Add the computer's SSH key to GitHub, and check with `ssh -T git@github.com`.
2. For silent, install WireGuard with its own VPN profile, which the owner makes in the home router's pages, and add `silent` to `~/.ssh/config`. Add the computer's public SSH key to `~/.ssh/authorized_keys` on silent, from a computer that already has access, so do this before giving up the old one. Check with `ssh silent`.
3. Create the development folder and clone the repositories from the table into it, each inside its organisation's folder. Clone others when a task needs them.
4. Copy `AGENTS.md` and `CLAUDE.md` from `hosts/dev-folder` in the Google Drive projects folder into the development folder. The first has the rules for repositories without their own `AGENTS.md`. The second makes Claude read it and this page. In `~/.codex/AGENTS.md`, point Codex to the first one.

   Switch off each agent's own memory as `hosts/AGENT-MEMORY.md` there describes, and add the computer to its table.

5. If the folder isn't `C:/dev`, or Drive is somewhere else, write the real paths to `~/.config/electro-context/host.toml`, as [config/README.md](config/README.md) describes.
6. In the Claude app on that computer, sign in, turn on Remote Control and add the development folder to the app's folders. Then ask the Claude project to work there. The project, its instructions and its threads belong to the account, not to a computer.

Nothing else has to be copied. Android builds and photo approvals happen on silent, with their keys.

## Rules

- Several threads can work in the folder at once. Use a git worktree when another one is working in the same repository. Commit only your own files by name, never with `git add -A`.
- Leave nothing on one computer only. Commit and push finished work, and keep originals in Drive.
- Services that must keep running belong on silent.
- Assess every security advisory against how the software is really used before updating. Attacks and overload from the home network are out of scope for services that are only reachable there. The focus is on code the owner publishes on GitHub. Rule of the owner, 2027-01-01. Results for silent are in [accepted-risks.md](https://github.com/HomeSmartMesh/home-automation/blob/main/doc/accepted-risks.md).
- A handoff or an instruction for an agent says what is where and where to continue. The owner wants no common sense, good practices or lists of steps in it. A useful hint belongs in the Markdown files of the repository.
- Keep email content, names from emails, home network addresses, keys and visitor numbers out of public repositories.
