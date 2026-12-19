# Workspace assessment, 2026-12-19

Survey of the folders on `ryzen`: `C:\dev`, `C:\Projects`, Google Drive, OneDrive and `~/.agents`. It was read-only and based on file names, sizes and Git state, plus the instruction files. The decisions are in [plan.md](plan.md).

This page records the state on the morning of 2026-12-19. The work listed under [Work at risk](#work-at-risk) was saved later that day, except for the three repositories in its last row. See the [implementation record](implementation.md).

## Conclusions

1. **electro-context should be the centre for everything you build.** It already is in practice, and its manifest pattern works.
2. **It should not absorb private records.** They need different privacy rules and a different storage home. They should share tools and conventions with it, nothing more.
3. **`~/.agents` does not earn its place.** The survey first suggested turning it into a central list. The owner preferred projects that link to each other, so it becomes legacy.
4. **Some current work has no backup.** That comes before any restructuring.

## Today

![Agent sessions start in electro-context, which links to the shared tools, the website and Google Drive. The .agents folder and the private records are weakly connected.](current-map.svg)

| Area | Measured |
| --- | --- |
| Agent sessions kept on this PC, all from December | 80: 77 in electro-context, 2 in the NFC firmware, 1 in private-documents |
| Repositories in `C:\dev` | 32, all with a GitHub remote |
| Size of `C:\dev` | 20.4 GB, of which 17.9 GB is in cache, build and dependency folders |
| Size of electro-context | 9.3 GB, almost all in `.cache` and `.venv` |
| Size of `C:\Projects` | 82 GB in 514,000 files |
| Open plans | 24, spread over 7 separate `open.md` files |

## Work at risk

The NFC Whale shows both the strength and the weakness of the setup. One manifest ties nine places together, but four of those places hold work that is not in Git.

![The whale project spans nine places. The Android app, media library, whale CAD code and manta CAD code are not fully in Git.](whale-trace.svg)

| Where | What is not saved | Since |
| --- | --- | --- |
| `projects/nfc-reader/.cache/whale-shape/` | The whale's CAD code, 4,721 lines of Python. Git ignores the folder. Drive has the exported STL files only. | Dec 16 |
| `model-projects` | Manta and figurine generators, project manifest and plan files, all untracked | Nov 28 |
| `audio-context` | 23 entries, including the database, migration and sync modules | Dec 6 |
| `nfc-reader-android` | 16 entries, including `LibraryServer.kt` and `PlaybackManifest.kt` | Dec 6 |
| `astro-home-control` | 3 commits not pushed, 2 changed config files | Dec 18 |
| `tanstack-robot-space`, `private-documents`, `oled_042_hello` | 6, 2 and 2 uncommitted entries | Older |

The whale code ended up in a cache because [AGENTS.md](../../../../AGENTS.md) sends "exploratory scripts" there, and nothing says when a script stops being exploratory. The enclosure documents cite the cache path as the source, so a fresh checkout cannot rebuild the whale. The repository's own rule says it must.

## What works

- **Project manifests.** All 18 local paths in the two `project.yaml` files resolve.
- **Plans with an open and a closed index.** Nine repositories use this pattern.
- **Clear ownership.** Firmware, app, CAD and website keep their own code, and electro-context holds the decisions that cross them.
- **Folder contracts in both cloud drives.** Each root has a README that says what belongs there.

## What gets in the way

### Shared rules are copied and have drifted

Repositories in `C:\dev` hold 35 `AGENTS.md` and `WORKFLOW.md` files at their roots, 2,749 lines in total. They disagree on basics:

| Topic | Variants found |
| --- | --- |
| Plan folder | `plans/YYYY-MM/DD/<topic>`, `plans/YYYY-MM/DD-<topic>`, `plans/YYYY-MM-DD-<topic>`, `.plans/YYYY/MM/DD/<topic>` |
| `implementation.md` | electro-context creates it when a plan opens. evidence-engine and the website forbid that. |
| Diagrams | electro-context and home-automation require SVG. private-documents requires Mermaid. |

Neither `~/.claude/CLAUDE.md` nor `~/.codex/AGENTS.md` exists, so there is no common place for a rule that applies everywhere.

### `.agents` solves a problem that moved elsewhere

- One December session used it, apart from this survey.
- It holds two skills, for documents and for tables. Claude and Codex now ship their own document, PDF and spreadsheet skills.
- Claude Code did not list either skill in this session.
- evidence-engine covers the heavy document work with its own environment.
- The installed environment has drifted from its `pyproject.toml`: pandas, openpyxl, rapidfuzz and Docling are declared but not installed.
- `flat-cost-manager` still documents it as its Python environment, so it cannot simply be deleted.

### Renames and moves left stale links

| Old reference | Now | Still mentioned in |
| --- | --- | --- |
| `documents-manager` | `private-documents` | private-documents, private-media |
| `agents-cli`, `agents-docs` | `evidence-engine`, command `even` | private-documents, private-media |
| `G:\My Drive` | `C:\Users\wassi\My Drive` on this PC | `Personal Doc/WORKFLOW.md` in Drive |
| Draft NFC article | Published `content/projects/nfc-whale` | `projects/nfc-reader/project.yaml` |
| Heating panel plan as "current work" | Closed | `projects/home-automation/README.md` |

`private-documents` has the most complete structure, with separate memory, knowledge, specifications and plans. Its operating config depends on a repository name and a cache folder that no longer exist, so its documented pipeline cannot run as written.

### Project knowledge is split by history

The website describes far more hardware than electro-context does: 77 pages, including Rovi, the sensor tags and the ESP32 boards. Rovi alone is spread over four repositories in `Roblibs`, `tanstack-robot-space`, `C:\Projects\room_view_bot`, three OneDrive folders and the website, with no manifest joining them.

## `C:\Projects`

![room_view_bot holds 39.5 GB, Decawave 10 GB and NordicRF 6.5 GB. The other folders are each under 5 GB.](projects-size.svg)

Most of this is vendor material: SDKs, firmware images and clones of public repositories. `yahboom-study` alone is 37.7 GB, mainly ZIP files. Of the files outside any repository, only 61 out of 71,583 have a match by name and size in either cloud drive, so there is effectively no backup.

What looks like your own work is about 120 MB:

| Folder | Content | Size |
| --- | --- | --- |
| `thread-tag` | Power Profiler recordings and a packet capture | 93 MB |
| `eagle` | Board designs, Gerbers, orders and your parts library | 10 MB |
| `Thingy53/current-scope` | Power Profiler recordings | 8 MB |
| `BME688/samples_projects` | Gas sensor sample projects | 6 MB |
| `NordicRF/design`, `zigbee`, `net_capture.log` | Diagrams, logs and captures | 3 MB |

Also yours, but mixed into other trees:

- `ESP32/chip`, a Matter project of 310 MB including build output
- The `thread_sensor_tag` board definition inside `micropython`
- Local edits in `Decawave/sources/dwm1001` and `dwm1001-examples`
- Five changed files in the nRF5 SDK copy marked `_current`
- Uncommitted changes in `VectorMind/tesseract-test`

## Limits of this survey

- "Looks like your own work" is judged from names, dates and file types. You need to confirm it before anything is deleted.
- Cloud matching used name and size. A renamed or zipped backup would not show up. Build folders were skipped.
- Session counts cover only what Codex and Claude Code still keep on this PC.
- Silent, the laptop `omni` and GitHub were not inspected. Code running on Silent may differ from these checkouts.
