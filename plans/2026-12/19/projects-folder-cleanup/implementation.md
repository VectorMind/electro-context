Status: Open

# Implementation

**Waiting for your review of [the list](review-list.md).** Steps 1 to 3 were done on 2026-12-19. Nothing in `C:\Projects` was changed, moved or deleted.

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

## Next

Steps 4 and 5 start when the list is approved: move the archive to OneDrive, check it, delete what was approved, and write the manifests.
