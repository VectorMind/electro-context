# Electro agent entry point

For a device chat open `projects/<device>/`. Read this file, [WORKFLOW.md](WORKFLOW.md), the device's AGENTS.md, project.yaml and spec.md. Find current work in [plans/open.md](plans/open.md).

This repo owns shared electronics tooling, device specifications, editable PCB sources, and decisions that cross firmware, electrical and mechanical boundaries. Firmware, CAD and website repositories own their implementations. Read sibling sources for context and give the owning agent a scoped handoff when changes are needed.

Resolve machine paths using [config/README.md](config/README.md). Vendor SDKs are shared by all projects and are in Linux or WSL, Windows only flashes: check [config/sdks.md](config/sdks.md) before installing one. Keep original evidence and fabrication assets in the device's Drive home. Put downloads, extracted text and exploratory scripts in the device's ignored `.cache/`. A script has two possible places. One that runs once stays in `.cache/`. One that is useful again, that a document cites, or that a print or deployment depends on goes into the package of its owning repository, here `src/electro_context/` with a test in `tests/`. Write it as functions that other code can import, and add a command line only when someone needs it. Plans hold no scripts. A fresh checkout plus the referenced durable assets must be sufficient to repeat a recorded build.

When a plan driven from this repository ends, commit and push every repository it changed, after running that repository's checks. Then run `uv run python -m electro_context.host_inventory --fetch`, so that other computers see the new state. The owner has authorized this for plan-driven work. Before committing code that runs on a host, compare it with the running copy. Leave other Git history changes, flashing and publication to tasks that explicitly call for them.

## Independent of machine and agent

Rule of the owner, 2026-12-26. Any computer and any AI agent must be able to continue the work from a fresh clone.

- Knowledge, decisions and the way of working are Markdown files on GitHub. Large originals, such as photos and measurements, are in Google Drive. A chat, an agent's own memory or a single computer is never the only place.
- Merge what an agent learns into this repository's own documentation and knowledge, in the same change. Do not keep it in separate memory files of an agent. They are hard to maintain, and other computers and agents do not see them.
- Rules go into `AGENTS.md` or a file it links to. A file for one tool, such as `CLAUDE.md`, only points there.
- Use paths relative to the repository or the development folder, not the path of one computer.
- Only disposable, generated test files stay uncommitted, in `.cache/`.
- Keys, sign-ins and other secrets are the exception. They stay out of git, and the documentation names where they are kept.

## Diagrams

Draw diagrams as hand-written SVG files stored next to the document, and reference them as images with descriptive alt text. Do not use Mermaid. Lay out components deliberately: group them into bands or columns that follow the flow, keep connections from crossing, and leave room for labels. Use flat fills with no gradients, a light background of its own so the diagram stays readable on dark pages, and system fonts at 12 px or larger. Render the SVG to PNG and check it before committing. [The home-automation system overview](projects/home-automation/system-overview.svg) shows the house style.

## Privileged host operations

Before any sudo action on a shared host, tell the user which host and command need elevation, what will change, the expected service impact, and how to roll it back. Wait for explicit consent for that action. A request to investigate or prepare a change authorizes read-only checks and preparation. Use `sudo -n` with an administrator-managed command allowlist when available. Keep passwords and private keys out of this repo, tool inputs, and chat.
