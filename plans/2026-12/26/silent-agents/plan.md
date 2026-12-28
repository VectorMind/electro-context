# Codex and Claude Code on silent

Opened 2026-12-26. **To continue the work on the agents, start with the state below.** The installation is done, see its [handoff](handoff.md) and [record](implementation.md). What was looked at before building is in [research.md](research.md).

Run personal investigations on [silent](../../../../projects/home-automation/silent.md) from SSH, local events and eventually chat. A crashed service or a suspect window sensor should be enough input. The caller need not know which repository, tool or procedure will explain it.

## State on 2026-12-28

Compared with what runs on silent. The agents work from the terminal, `agent ask`, the Home App, the checks every 5 minutes, a restart and the daily run at 17:00. How that works is in [Agents on silent](../../../../projects/home-automation/agents-on-silent.md).

Open:

- [ ] **Before 2027-01-23:** renew the sign-in of Claude on silent. It ends on that day, and then Claude stops there while Codex goes on. The checks warn a week before. The plan is a token for one year from `claude setup-token`, which needs the owner in a browser. The service gets it as `CLAUDE_CODE_OAUTH_TOKEN` from a private file, never from git. [Documentation](https://code.claude.com/docs/en/authentication). It doesn't say whether `agent limits` works with such a token, and the check for an ending sign-in may not see its end, so test both. Otherwise `claude auth login` again gives about a month.
- [ ] **First real notification through `notify.py`:** the daily check of 2026-12-28 ran at 17:01, and agent-runner logged no refusal, so Firebase took its notification. The owner confirms that it arrived on the phone.
- [ ] **About 2027-01-04:** read the notes and the usage of the first week with the owner, and adjust `routine.md` and `use-cases.yaml`.
- What needs a new version of the app is in [its plan](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/app-next/plan.md).
- The restart of silent, the first real test of the run after a restart, and an alert for when silent itself is down are in [Upkeep of silent](https://github.com/HomeSmartMesh/home-automation/blob/main/plans/2026-12/28/silent-upkeep/plan.md).

Planned and never built:

- Zigbee or MQTT events that start an agent directly. The checks see silent devices instead, after hours.
- The trial with a stale contact report, and one with a repository other than Home Automation.

Decided and done on 2026-12-28: checks, warnings, notifications, devices and roles belong to home-automation, and agent-runner only runs the agents. [The border](../../../../projects/home-automation/agents-architecture.md#the-border-between-the-two-repositories). Agents are used from the app and the command line only, no longer from the Claude app.

Done on 2026-12-28: each warning is notified once, by [home-alerts](https://github.com/HomeSmartMesh/home-automation/blob/main/alerts/README.md). An agent looks at silent 10 minutes after a restart. [use-cases.yaml](https://github.com/VectorMind/agent-runner/blob/main/use-cases.yaml) lists and switches what starts an agent.

No test with a real service failure, decided by the owner on 2026-12-28. An agent might notice that it is a test, so the first real failure will show how well this works.

Parked by the owner: Telegram, the [backup](https://github.com/HomeSmartMesh/home-automation/blob/main/plans/2026-12/27/silent-backup/plan.md#open-points) and the restart for updates.

## Scope set by the owner, 2026-12-26

With the decisions of 2026-12-27. This section wins where the text below differs.

- These are chat agents with the same abilities and access as the Claude and ChatGPT desktop apps, not restricted job agents. Isolation is out of scope.
- They run without approval questions. Protection is in the app, by approved devices with a role. SSH allows everything and is out of scope, decided on 2026-12-28. [Standing guidance](../../../../projects/home-automation/agents-on-silent.md) helps them judge how serious an action is.
- They discover other services and CLIs by themselves. MCP is optional.
- Subscription limits are acceptable. The harness is a light CLI helper with a few unified commands, such as checking the limits of both. It does not wrap everything. The chat is in the Home App.
- Repositories hold no agent CLI code. It is in [agent-runner](https://github.com/VectorMind/agent-runner), created on 2026-12-26.
- Entry points come before any queue. See `entry-points.md` there.
- Decided on 2026-12-27: terminal chats stay outside the manager. Telegram is parked. The chat becomes an Agents section in the Home App, built against `api.md` in agent-runner. The server notifies the app through Firebase.
- A conversation stays with the agent it started with. Auto decides only at the start. Defaults are Opus 5.6 and Sol 6.2, both at medium effort.
- Conversations do not influence each other. The agents get no list or notes of earlier ones, and the CLIs' own memory is off. Only the runs without the owner share a status file and dated notes.
- Each phone has its own key with a role, and only admin may use the agents. This covers the Agents tab. Keys for the whole Home App are in [its plan](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/app-next/plan.md).
- [The chat in the Home App](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/agents-chat/plan.md), device keys and notifications work. App updates and a VPN inside the app belong to the app's own plans.

## First milestone, done on 2026-12-26

- Install both official Linux CLIs. Use ChatGPT Plus and Claude Pro through their own sign-in flows. No paid API fallback or Copilot dependency.
- Pass a short headless job with each CLI from the intended service environment after reconnecting. Record versions, account type and results without credentials.
- Keep the live `~/raspi` checkout and running services unchanged.

## Shared implementation, the first proposal

Built as agent-runner in a simpler form. Its README describes what exists.

- Proposed owner is a standalone `VectorMind/agent-runner` repository. Keep engine adapters, workspace discovery, event intake, permissions and audit in one place. Home Automation is one target. Adding another documented repository should require no runner change.
- Start with a thin Python subprocess wrapper over `codex exec` and `claude -p`. One process per job. Let each CLI own its reasoning loop, context and authentication. Capture structured results, timeouts, cancellation and quota failures.
- Follow [workspace conventions](../../../../WORKSPACE.md). Start from a small Markdown index and project manifests. Follow cross-repo links into specs, guides, source and tests on demand. Keep shared rules in `AGENTS.md` and point `CLAUDE.md` there. Record durable findings in the owning project after review.
- Prefer search, documented CLIs, HTTP APIs and Python imports in isolated scratch environments. Compose queries locally and return compact evidence. Add indexing only when search becomes a bottleneck.
- Skills can capture repeatable procedures. Keep discovery open. Use deferred MCP or an on-demand adapter where remote access, typing or credential isolation earns it. Avoid registering every Python function or loading all schemas at startup.
- Separate exploration from authority. Start with read-only project snapshots, scoped telemetry and writable scratch. Enforce access outside the prompt. Route restarts and device changes through separately authorized operations. Keep ordinary control and safety rules independent of model availability.

## Next increments, the first proposal

The first and third are built, except for MQTT events. What is left of the second is listed under the state above.

1. Expose one local job interface for manual requests, service failures, timers and filtered MQTT events. Carry request ID, origin, question, evidence references, engine and reply destination. Deduplicate bursts and bound concurrency. Keep a local run history.
2. Test a service failure and a stale contact report. Follow the [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee-data-flow.md) to distinguish fresh observations from cached state. Return evidence, uncertainty and a proposed action. Repeat against an unrelated repository without adding glue.
3. Connect one owner-only chat adapter. Telegram or WhatsApp first, Home Console or another app later. Authenticate the sender, treat message content as data and return status and results by request ID. Never replay a device action automatically on retry or engine switch.

The decisions that were open here are made, see the scope above. Verify subscription eligibility for the chosen automation mode before enabling recurring jobs. Keep provider credentials inside the official clients.
