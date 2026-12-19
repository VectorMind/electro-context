# Old Projects folder cleanup

Separate what you made from what was downloaded in `C:\Projects`, and give every folder one clear place. The files stay in `C:\Projects`. Broken paths in old projects are acceptable.

**State:** carried out on 2026-12-19, see [implementation.md](implementation.md). The owner changed the destinations twice that day. The version below is the final one.

## Starting point

The folder holds 82 GB in 514,000 files. Most of it is vendor SDKs, firmware images and clones of public repositories. About 120 MB looks like your own work, and almost none of the loose files has a copy in Drive or OneDrive.

## Where things go

| Kind | Place |
| --- | --- |
| Own Git repository | `C:\dev\<organization>\<repository>` |
| Standalone repository of someone else | `C:\dev\public\<owner>\<repository>`, without generated folders |
| Own files without version control | `OneDrive/Projects/<project>`, with its own agent workflow for refurbishing |
| Vendor kits and SDKs | `C:\Projects\sdk\<company>` |
| Old SDK versions and workspaces of many repositories | Checked for own changes, then deleted. The source is recorded |
| Yahboom robot material | Stays in `C:\Projects\room_view_bot` |

Protocols and chips get an entry in `OneDrive/Projects/topics.md`, never a folder.

## Steps

1. **Copy your own work first.** No sorting yet, only a second copy with checksums.

   | Source | Content |
   | --- | --- |
   | `thread-tag` | Power recordings and a packet capture, 93 MB |
   | `eagle`, without the vendor libraries | Board designs, Gerbers, orders, parts library |
   | `Thingy53/current-scope`, `BME688/samples_projects` | Power recordings, gas sensor projects |
   | `zigbee`, `NordicRF/design`, `net_capture.log` | Captures, logs, diagrams |
   | `ESP32/chip`, without `build` | Matter project |
   | `micropython/ports/nrf/boards/thread_sensor_tag` | Board definition |

2. **Extract local changes** as patches from the 12 public clones that have them, starting with `dwm1001` and `dwm1001-examples`. Compare the two nRF5 SDK copies, `_current` and `_org`, for five changed files.
3. **List the rest.** A script writes one row per folder: origin, version, size, last change and proposed destination. You review the list.
4. **Describe the folder** in `C:\Projects\README.md` and `_guide`: what each folder is, a topic index, sizes, the proposed layout, and what to watch when folders move.
5. **Move** with a script that can undo every move, now `folder_moves.py` in `src/electro_context`: repositories to `C:\dev`, own work to OneDrive, vendor kits to one folder.
6. **Assess the SDK workspaces**: which are modified, which are duplicates, which can be downloaded again. Delete the ones that hold nothing of value.

## Decisions

| Question | Decision, 2026-12-19 |
| --- | --- |
| Yahboom robot material | Stays in `room_view_bot` |
| Manifests | Rovi only, kept light. Others when they are worked on again |
| Eagle boards | Converted to KiCad only when a board needs a change |
| OneDrive | Own work goes to `OneDrive/Projects`, as a workspace and not as an archive named old-projects |
| Old Nordic, Zephyr and Matter SDKs | May be deleted. A current version is downloaded when needed |
| `tesseract-test` | Has no value. The owner deleted it |

## Exit checks

- Every file marked as your own has a second copy with a matching checksum.
- Every moved folder has the same file count and size as before. Every moved repository has the same commit and the same local changes.
- Every deleted folder is unmodified public content, a copy of a kept zip, or build output. `moves.jsonl` lists all of them with their source.
- The links in the new guides open.
