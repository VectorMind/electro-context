# Codex and Claude Code on silent

Opened 2026-12-26. Start with [installation and sign-in](handoff.md). Track host checks in [implementation.md](implementation.md).

Run personal investigations on [silent](../../../../projects/home-automation/silent.md) from SSH, local events and eventually chat. A crashed service or a suspect window sensor should be enough input. The caller need not know which repository, tool or procedure will explain it.

## Scope set by the owner, 2026-12-26

This section wins where the text below differs.

- These are chat agents with the same abilities and access as the Claude and ChatGPT desktop apps, not restricted job agents. Isolation is out of scope.
- They run without approval questions. Protection is at their access surface, which is reachable over the VPN only. [Standing guidance](../../../../projects/home-automation/agents-on-silent.md) helps them judge how serious an action is.
- They discover other services and CLIs by themselves. MCP is optional.
- Subscription limits are acceptable. The harness is a light CLI helper with a few unified commands, such as checking the limits of both. It does not wrap everything. A chat surface for talking to either agent comes later.
- Repositories hold no agent CLI code. It is in [agent-runner](https://github.com/VectorMind/agent-runner), created on 2026-12-26.
- Entry points come before any queue. See `entry-points.md` there.
- Decided on 2026-12-27: terminal chats stay outside the manager. Telegram is parked. The chat becomes an Agents section in the Home App, built against `api.md` in agent-runner. How the server notifies the app is still open.
- A conversation stays with the agent it started with. Auto decides only at the start. Defaults are Opus 5.6 and Sol 6.2, both at medium effort.
- Conversations do not influence each other. The agents get no list or notes of earlier ones, and the CLIs' own memory is off.
- Keys wait. The owner is the only user, so the chat works without a key in the app and only over the VPN. Later there is one key per device for the whole Home App with a role, admin or user, and only admin may use the agents.
- Order: [the chat in the Home App](https://github.com/HomeSmartMesh/home-console/blob/main/plans/2026-12/27/agents-chat/plan.md), device keys that also remove the need for the VPN at home, notifications, app updates from inside the app, then a VPN inside the app.

## First milestone

- Install both official Linux CLIs. Use ChatGPT Plus and Claude Pro through their own sign-in flows. No paid API fallback or Copilot dependency.
- Pass a short headless job with each CLI from the intended service environment after reconnecting. Record versions, account type and results without credentials.
- Keep the live `~/raspi` checkout and running services unchanged.

## Shared implementation

- Proposed owner is a standalone `VectorMind/agent-runner` repository. Keep engine adapters, workspace discovery, event intake, permissions and audit in one place. Home Automation is one target. Adding another documented repository should require no runner change.
- Start with a thin Python subprocess wrapper over `codex exec` and `claude -p`. One process per job. Let each CLI own its reasoning loop, context and authentication. Capture structured results, timeouts, cancellation and quota failures.
- Follow [workspace conventions](../../../../WORKSPACE.md). Start from a small Markdown index and project manifests. Follow cross-repo links into specs, guides, source and tests on demand. Keep shared rules in `AGENTS.md` and point `CLAUDE.md` there. Record durable findings in the owning project after review.
- Prefer search, documented CLIs, HTTP APIs and Python imports in isolated scratch environments. Compose queries locally and return compact evidence. Add indexing only when search becomes a bottleneck.
- Skills can capture repeatable procedures. Keep discovery open. Use deferred MCP or an on-demand adapter where remote access, typing or credential isolation earns it. Avoid registering every Python function or loading all schemas at startup.
- Separate exploration from authority. Start with read-only project snapshots, scoped telemetry and writable scratch. Enforce access outside the prompt. Route restarts and device changes through separately authorized operations. Keep ordinary control and safety rules independent of model availability.

## Next increments

1. Expose one local job interface for manual requests, service failures, timers and filtered MQTT events. Carry request ID, origin, question, evidence references, engine and reply destination. Deduplicate bursts and bound concurrency. Keep a local run history.
2. Test a service failure and a stale contact report. Follow the [Zigbee data flow](https://github.com/HomeSmartMesh/home-automation/blob/main/zigbee-data-flow.md) to distinguish fresh observations from cached state. Return evidence, uncertainty and a proposed action. Repeat against an unrelated repository without adding glue.
3. Connect one owner-only chat adapter. Telegram or WhatsApp first, Home Console or another app later. Authenticate the sender, treat message content as data and return status and results by request ID. Never replay a device action automatically on retry or engine switch.

Open decisions after the CLI checks include repository name, isolation mechanism, first chat channel and which actions may run unattended. Verify subscription eligibility for the chosen automation mode before enabling recurring jobs. Keep provider credentials inside the official clients.
