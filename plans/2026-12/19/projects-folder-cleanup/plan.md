# Old Projects folder cleanup

Separate what you made from what was downloaded in `C:\Projects`, give your own work a versioned or synced home, and keep the rest as a frozen archive. Broken paths in old projects are acceptable.

**State:** approved on 2026-12-19. Steps 1 to 3 are done, see [implementation.md](implementation.md). The figures come from the [workspace assessment](../workspace-architecture/assessment.md#cprojects).

## Starting point

The folder holds 82 GB in 514,000 files. Most of it is vendor SDKs, firmware images and clones of public repositories. About 120 MB looks like your own work, and almost none of the loose files has a copy in Drive or OneDrive.

## Where things go

| Kind | Destination |
| --- | --- |
| Own code, board designs, small text files | A Git repository: the existing one for that topic, or a new one per project |
| Own recordings, captures, photos, orders | The project's Google Drive folder |
| Changes to someone else's code | A patch file plus the upstream address and commit, in the project's repository |
| Public clones without changes | Address and commit recorded, then deletable |
| Vendor downloads that are still available | Name, version and link recorded, then deletable |
| Vendor downloads that are hard to find again | OneDrive archive |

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
4. **Build the new structure** for projects worth continuing: a manifest in electro-context, a repository and a Drive folder. Link them to each other. Projects that are finished get a short README in the archive.
5. **Delete or archive** only what you approved in the list, after checking that the copies match.

## Decisions for the start

- Which old projects are worth a manifest. Candidates are the Thread sensor tag, Decawave ranging, BME688 and Rovi.
- Whether the 37.7 GB of Yahboom robot material goes to OneDrive or is deleted.
- Whether Eagle boards should be converted to KiCad. They can be stored as they are.

## Exit checks

- Every file marked as your own has a second copy with a matching checksum.
- Every removed download has a recorded source.
- Nothing is deleted without your approval of the list.
