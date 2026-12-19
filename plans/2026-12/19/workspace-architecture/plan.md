# Workspace architecture

Decide how the workspaces connect, and save current work that had no backup. The evidence is in the [assessment](assessment.md), and the work done is in [implementation.md](implementation.md).

## Agreed structure

![electro-context is the root for building and exchanges links with the tools, the source repositories and the website. Private records are a separate root. There is no central list.](target-map.svg)

| ID | Decision, 2026-12-19 |
| --- | --- |
| D1 | electro-context is the root for building, tinkering and projects. Private records and documents have their own root. |
| D2 | Projects link to each other where they need to. There is no list of everything, because it would be hard to keep current. |
| D3 | CAD source goes to `model-projects` in Git. Generated files go to the project's Drive folder. |
| D4 | `~/.agents` is legacy. It stays untouched until nothing depends on it. |
| D5 | A plan driven from electro-context ends with a commit and push of every repository it changed. |
| D6 | The website improves continuously and needs no plan. |
| D7 | `C:\Projects` is cleaned up under its [own plan](../projects-folder-cleanup/plan.md), later. |

## Why the whale was outside the CAD split

The split between cad-context, `model-projects` and Drive was right. cad-context can build only build123d, Shapely and OpenSCAD models. The whale is a smooth shape computed on a 3D grid, which none of those fit, so its scripts stayed where they were first tried. `model-projects` now also accepts standalone models. Teaching cad-context to run them is a possible follow-up.

## Scope

1. Move the whale source to `model-projects` and prove that it rebuilds the same print files.
2. Commit and push the repositories with unsaved project work.
3. Record the agreed rules and repair the links in electro-context.

## Follow-ups

The [follow-up packet](../workspace-follow-ups/implementation.md) completed the Media Library, Home Webapp, private-documents, `.agents` and cad-context rows on the same day.

| Topic | Next step | Where |
| --- | --- | --- |
| `C:\Projects` | Start the [parked cleanup plan](../projects-folder-cleanup/plan.md) | electro-context |
| Media library on Silent | Run it from the Git checkout and retire the three copied folders | electro-context and audio-context |
| Home Webapp on Silent | Its checkout is four commits behind and carries the same edits by hand. Review the December 9 shared API change, then update. | electro-context and astro-home-control |
| private-documents | Replace the old names, then run one small folder through evidence-engine | private-documents |
| `.agents` | Move `flat-cost-manager` off its environment, then archive it | flat-cost-manager |
| Grid-based models in cad-context | Decide after the next model of this kind | cad-context |
| cad-context Git rule | It forbids agents to commit, which conflicts with D5. Add an exception for plan-driven work. | cad-context |
| Rovi | Write a manifest when work resumes | electro-context |
