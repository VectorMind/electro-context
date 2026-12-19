# Old Projects folder cleanup

Separate what you made from what was downloaded in `C:\Projects`, and give every folder one clear place. The files stay in `C:\Projects`. Broken paths in old projects are acceptable.

**State:** approved on 2026-12-19 and changed the same day: nothing moves to OneDrive and nothing is deleted. Steps 1 to 4 are done, step 5 waits for the owner's go, see [implementation.md](implementation.md). The figures come from the [workspace assessment](../workspace-architecture/assessment.md#cprojects).

## Starting point

The folder holds 82 GB in 514,000 files. Most of it is vendor SDKs, firmware images and clones of public repositories. About 120 MB looks like your own work, and almost none of the loose files has a copy in Drive or OneDrive.

## Where things go

| Who made it? | Folder in `C:\Projects` | Sorted by |
| --- | --- | --- |
| The owner | `work` | Project |
| A company, as a download | `vendor` | Company |
| Someone else, as a public Git repository | `clones` | Repository name |

Protocols and chips get an entry in a topic page, never a folder. `room_view_bot` stays where it is. The full reasoning is in `C:\Projects\_guide\layout.md`.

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
5. **Relocate in place** with `relocate.py`. It renames folders on the same disk, keeps a journal and can undo everything.
6. **Refer to the new folders** from device manifests when a project becomes active again. Links to OneDrive and Drive folders come after that.

## Decisions

| Question | Decision, 2026-12-19 |
| --- | --- |
| Yahboom robot material | Stays in `room_view_bot` |
| Manifests | Rovi only, kept light. Others when they are worked on again |
| Eagle boards | Converted to KiCad only when a board needs a change |
| OneDrive archive and deletion | Declined. Reorganize inside `C:\Projects` first |

## Exit checks

- Every file marked as your own has a second copy with a matching checksum.
- After the relocation, file count and total size match the count before it, plus the copied edits.
- The guide links open and show the new places.
- Nothing is deleted without your approval.
