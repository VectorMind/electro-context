Status: Open

# Implementation

Carried out on 2026-12-19. **Two steps are left:** one kit that an open VS Code window blocks, and the safety copy in Google Drive.

## Result

| What | Amount | Now in |
| --- | --- | --- |
| Standalone Git repositories | 41, 7.7 GB | `C:\dev\<owner>\<repository>` |
| Own work | 120 MB | `OneDrive/Projects`, nine folders |
| Vendor kits | 6.5 GB | `C:\Projects\sdk` |
| Old SDKs and unpacked copies of kept zips | 24.6 GB | Deleted |
| Generated folders such as `node_modules` | 1.5 GB | Deleted |

[moves.jsonl](moves.jsonl) lists every move, copy and deletion with file count and size. `C:\Projects\README.md` names the source of every deleted folder.

`OneDrive/Projects` has a README, an AGENTS.md, a WORKFLOW.md for assessing and reviving a project, and a topic index. Each project has a README and a `project.yaml` that uses the roots of this repository.

## What the SDK check found

- **Zephyr, Matter and nRF Connect:** 144 repositories in five folders held one changed file, the programmer settings of the STM32 minimal board. The patch is in `OneDrive/Projects/unsorted/edits`. The rest was unmodified or build output.
- **`zp`** was a second Zephyr workspace, five months older than `zephyrproject`. The short name suggests path length problems, but nothing in it confirms that.
- **Nordic SDK 2.0.0 for Thread and Zigbee** holds five changed files and one new file. It is kept, because no download link was found.
- **Nordic SDK 4.1.0** held three changed files and five firmware builds. They were saved to the sensor tag project. Its zip is kept, because no download link was found.
- **Decawave:** the unpacked kits matched their zips byte for byte. `sources` holds files that are in no zip, so it stays unpacked.

## Checks

- File count and size of every moved folder matched before and after. All 41 repositories kept their commit and their local changes.
- `compare_zips.py` compared every unpacked folder with the zip that stays, by size and checksum.
- Every own file of the safety copy was found in OneDrive by SHA-256, except those of `room_view_bot`, which did not move, and `tesseract-test`, which was dropped.
- The move, undo, clean and delete steps ran on a mock tree first, with folders held open the way VS Code does it.
- The Wi-Fi login was removed from `matter-esp32/app/sdkconfig` before the folder reached OneDrive. The Zigbee network key stays in `C:\dev\Koenkk\zigbee2mqtt\data` only.

`--undo` is no longer possible, because the old SDKs are deleted.

## Left to do

1. Close the VS Code window on `C:\Projects`, then run `python relocate.py --tidy` in `scripts`. It moves BME AI-Studio to `sdk/bosch` and removes four leftover folders.
2. Decide on `My Drive/Projects/old-projects`. Before it is removed, the seven edited files and two patches of `room_view_bot` need a place, because they have no other second copy.

`room_view_bot` still holds six repositories, two of them from Roblibs. They were left there because the owner asked to leave the Yahboom material alone.
