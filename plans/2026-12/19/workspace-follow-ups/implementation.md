Status: Closed

# Implementation

All work was done on 2026-12-19.

## Media Library on Silent

- `~/apps/audio-context` is now a clean Git checkout with its own environment and build. Before the switch, the running code matched `origin/main` except for line endings.
- The service files are in Git under `deploy/silent/` in audio-context, with the update steps. One unit replaces the base file and its three overrides.
- `/`, `/tags` and the phone manifest returned the same content before and after the switch. One clip and one preview image also loaded.
- The three old folders and unit files (609 MB) were deleted later the same day with the owner's approval. `~/.local/share/media-library/before-single-checkout-20261219.db` is a database copy from before the switch.
- To roll back, check out an earlier commit in `~/apps/audio-context`, rebuild as described in `deploy/silent/` and restart `media-library`.

No phone sync was run. The phone reads the manifest, which did not change.

## Home Webapp on Silent

- `~/websites/astro-home-control` moved from `145e17e` to `aa21c6d` and is clean. Its hand edits were already in Git.
- Seven pages answer, and power and heating events arrive. No switch or valve was operated.
- The shared light and heating mode stays off.
- To roll back, check out an earlier commit, rebuild and restart `home-web`. The saved copy from before the switch was deleted later the same day.
- 51 old log files were deleted, which took the `log` folder from 1.6 GB to 4 MB. The app still never removes old logs, so it will grow again.

## private-documents

The names, commands and environment are corrected, and 13 PDFs ran through `even`. Search covers only the first 500 characters of each document: 10 of 10 words from the first part were found and 1 of 10 from the last part. The change belongs to evidence-engine, which already has an open plan for it. Details are in the private-documents packet `plans/2026-12/19-evidence-engine-alignment/`.

## `.agents`

- flat-cost-manager reads the bills and builds its reports in its own environment.
- private-media and the Drive notes no longer mention `.agents`. The Drive notes also pointed to `G:\My Drive`, which no longer exists on `ryzen`. They now use `C:\Users\wassi\My Drive`.
- The repository is marked as retired and moved to `C:\dev\parked\.agents`. Dated plans keep their old references.

## cad-context

- Agents now commit when asked or when a plan closes with its checks passing. audio-context, flat-cost-manager and private-documents have the same rule in their own words.
- evidence-engine, 3d-character-context and personal-finance have a looser version of it since the same day. Home Console allows commits for verified implementation work.
- The plan for grid-based models is in `plans/2026-12/19-mesh-grid-models/`. It was approved and implemented the same day.

## evidence-engine is experimental

The owner decided on 2026-12-19 that its search is not used for anything that matters until it is validated. The repository says so in its README and rules, and every search result carries the notice. private-documents, flat-cost-manager, personal-finance and the Drive notes say the same. The status ends when the evaluation gates of its plan `2026-07/10-engine-improvements` pass.

## Commits

| Repository | Commit |
| --- | --- |
| audio-context | `fe81ea7`, `67ade57` |
| private-documents | `ffbe52c` |
| private-media | `7a5dda7` |
| flat-cost-manager | `ce8bb1c` |
| evidence-engine | `49b354d` |
| 3d-character-context | `0c42ff1` |
| personal-finance | `77e4cda` |
| .agents | `eb2d6cb` |
| cad-context | `75d7479`, `7c81476` |
