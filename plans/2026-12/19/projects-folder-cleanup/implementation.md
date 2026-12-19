Status: Closed

# Implementation

Carried out on 2026-12-19.

## Result

| What | Amount | Now in |
| --- | --- | --- |
| Standalone Git repositories | 41, 7.7 GB | `C:\dev\public\<owner>\<repository>`, two own ones in `C:\dev\<organization>` |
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
- A script, now `file_copies.py` in `src/electro_context`, compared every unpacked folder with the zip that stays, by size and checksum.
- Every own file of the safety copy was found in OneDrive by SHA-256, except those of `room_view_bot`, which did not move, and `tesseract-test`, which was dropped.
- The move, undo, clean and delete steps ran on a mock tree first, with folders held open the way VS Code does it.
- The Wi-Fi login was removed from `matter-esp32/app/sdkconfig` before the folder reached OneDrive. The Zigbee network key stays in `C:\dev\public\Koenkk\zigbee2mqtt\data` only.

`--undo` is no longer possible, because the old SDKs are deleted.

## Follow-up the same day

- The owner's organizations were hard to find between 25 others. `C:\dev` now holds only the owner's organizations, and `C:\dev\public` holds the rest.
- BME AI-Studio moved to `sdk/bosch` after the blocking window was closed. The leftover folders are gone.
- `tesseract-test` was also removed from the safety copy in Google Drive.
- The edits in `room_view_bot` were compared with Yahboom's originals. They hold nothing worth a second copy: the two ROS files are Yahboom's own and are also in `Roblibs/x3_ros2_src`, the notebooks only differ by a COM port and run output, and the changes to `torch2trt` and `lidar_muto_ros2_ws` are file modes, links and ignore rules.

The safety copy in `My Drive/Projects/old-projects` has no unique content of value left. The owner decides later when it goes.

The two Roblibs repositories, `ControlBoard_Rosmaster` and `ROS-Driver-Board_Rosmaster`, were then deleted from `room_view_bot`. GitHub holds the same commits, and all their files are also in the Yahboom folders beside them. One path in `rovi_ros_ws/docs/nodes.md` now names Yahboom's copy. Four repositories of others remain in `room_view_bot`.
