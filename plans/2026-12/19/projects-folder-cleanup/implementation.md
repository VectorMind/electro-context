Status: Open

# Implementation

**Waiting for the owner's go to relocate.** Steps 1 to 4 were done on 2026-12-19. In `C:\Projects` only `README.md` and `_guide` were added. Nothing was moved or deleted.

## Step 1: your own work has a second copy

- 455 files and 121 MB are in `My Drive/Projects/old-projects`, with the same folder names as the source. Every file was compared by SHA-256. `SHA256SUMS.txt` there lists them.
- 19 of them are files in vendor folders that look edited by hand, mostly Decawave and Thread examples and Yahboom notebooks. They were not in the plan.
- The copy of `ESP32/chip/sdkconfig` has its Wi-Fi name and password removed.
- The second copy is on Google Drive and, through its sync, on this computer. Sync was not checked from another device.

## Step 2: changes to other people's code

- Nine patches are in the `patches` folder of that copy. Its `README.md` names the upstream address and commit for each one. Line-ending differences are left out.
- New files in those clones are in the copy itself.
- The change to `zigbee2mqtt/data/configuration.yaml` is left out, because it contains the network key and password.
- They are on Drive, not in Git, because none of these projects has a repository yet.

## Step 3: the list

[review-list.md](review-list.md) has one row per folder with a proposal. The scripts in [scripts/](scripts/) produced the figures. They only read `C:\Projects`. `scan_projects.py` writes `inventory.json` in the folder it runs in, and the others read it there.

## Step 4: the guide

`C:\Projects\README.md` is the entry page. `build_guide.py` writes it together with `folders.md`, `topics.md` and `sizes.svg` in `_guide`. `layout.md`, `layout.svg` and `moving.md` are written by hand.

No installed software points to `C:\Projects`. Environment variables, registry, services, scheduled tasks, shortcuts and tool settings were searched. `moving.md` has the details and the folders that must stay together.

Rovi has a [light manifest](../../../../projects/rovi/project.yaml).

## Step 5: relocation, prepared

- `layout.py` holds the 77 moves and the 43 edited files to copy into `work`.
- `relocate.py` without an option only checks. The check passes on the real folder.
- `--apply` and `--undo` were run on a mock tree. The undo restored it exactly.

## Next

1. The owner closes programs that have `C:\Projects` open and gives the go.
2. Run `relocate.py --apply`, compare file count and size, then run `build_guide.py` again.
3. Update the state in `layout.md` and the wording in `moving.md`.
4. The safety copy in `My Drive/Projects/old-projects` stays until the relocation is checked. Then the owner decides whether it goes.
