# Workspace follow-ups

Follows [workspace-architecture](../workspace-architecture/plan.md). The owner approved this work on 2026-12-19.

## Scope

| # | Work | Where | Done when |
| --- | --- | --- | --- |
| 1 | One Git checkout of the Media Library on Silent | audio-context, Silent | The service runs from `~/apps/audio-context` at `origin/main`; no other folder is needed |
| 2 | Home Webapp on Silent at `origin/main` | astro-home-control, Silent | Clean checkout, same commit as Windows, pages and live events work |
| 3 | Current names and one tested folder in private-documents | its own plan packet | `even` commands in its docs work on a small folder |
| 4 | Retire `C:\Users\wassi\.agents` | flat-cost-manager, private-documents, private-media, Drive notes | No active instruction depends on it; each repository has its own environment |
| 5 | Commit rule at plan closing in cad-context | cad-context | Rule text in its AGENTS.md, WORKFLOW.md and publication spec agrees |
| 6 | Grid-based models in cad-context | cad-context plan packet | Benefit assessed, scope and proof written for review |

## Shared rules

Every repository stays self-contained: a clone is enough to work in it. There is no central template. Repositories may link to each other, and a periodic assessment compares them. A repository that departs from a common rule on purpose says so in its own AGENTS.md or WORKFLOW.md, with the reason, so that the next assessment can separate a choice from drift.

## Deployment steps and rollback (1 and 2)

Both are user services on Silent, so no sudo is needed. Each has a few seconds of downtime.

1. Build next to the running version and test it on a spare port. The Media Library test uses a copy of the database.
2. Keep the previous version in a dated folder, switch the service, restart it and check the pages over the LAN.
3. To roll back, restore the saved unit files or folder and restart the service.

The shared light and heating mode in the Home Webapp stays off. Turning it on is a separate change.
