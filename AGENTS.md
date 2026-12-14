# Electro agent entry point

For a device chat open `projects/<device>/`. Read this file, [WORKFLOW.md](WORKFLOW.md), the device's AGENTS.md, project.yaml and spec.md. Find current work in [plans/open.md](plans/open.md).

This repo owns shared electronics tooling, device specifications, editable PCB sources, and decisions that cross firmware, electrical and mechanical boundaries. Firmware, CAD and website repositories own their implementations. Read sibling sources for context and give the owning agent a scoped handoff when changes are needed.

Resolve machine paths using [config/README.md](config/README.md). Keep original evidence and fabrication assets in the device's Drive home. Put downloads, extracted text and exploratory scripts in the device's ignored `.cache/`. A fresh checkout plus the referenced durable assets must be sufficient to repeat a recorded build.

Leave Git history changes, flashing and publication to tasks that explicitly call for them.

## Privileged host operations

Before any sudo action on a shared host, tell the user which host and command need elevation, what will change, the expected service impact, and how to roll it back. Wait for explicit consent for that action. A request to investigate or prepare a change authorizes read-only checks and preparation. Use `sudo -n` with an administrator-managed command allowlist when available. Keep passwords and private keys out of this repo, tool inputs, and chat.
