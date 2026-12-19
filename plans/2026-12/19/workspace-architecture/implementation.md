Status: Closed

# Implementation

Closed on 2026-12-19. Open topics are in the [follow-ups](plan.md#follow-ups).

## Survey

Wrote the [assessment](assessment.md) and its figures from a read-only survey.

## Whale source

- Moved the scripts and settings from `.cache/whale-shape` to `model-projects/nfc-reader/whale`, with v1 to v3 under `versions/` and rejected ideas under `studies/`. The V2 box scripts are in `nfc-reader/archive/v2-box-study`.
- Changed only paths: output goes to `build/`, and the fit check loads the printed v1 top from `versions/v1`.
- Rebuilt v1, v2, v3 and v4 at 0.25 mm. All six STL files have the same SHA-256 as the originals.
- The v4 fit report, the overhang report and the screw drawing also match. The v2 and v3 fit checks run. The studies and the V2 box were copied without a rebuild.
- Drive now has a `README.md` that maps each print folder to its source, the coloured preview and the V2 box files.
- The cache copy stays in place with a note that it has moved.

## Media library

Silent runs the library from `~/apps/audio-context-melodies-v3.mmZBrdvu`, which is not a Git checkout. It was newer than the Windows checkout: two files existed only there and six others differed. Those files are the December 6 melody release, which Git held only as a patch. They are now in the repository, and the specification lists the melody type.

## Commits

| Repository | Commit | Checked before the commit |
| --- | --- | --- |
| model-projects | `6d8c683` | Rebuild comparison above |
| audio-context | `00adde0` | Web build, Python compile, source compared with Silent |
| nfc-reader-android | `d9de39b` | Unit tests, app and test builds. No phone test today. |
| astro-home-control | `aa21c6d`, plus three earlier commits | Web build, config compared with Silent |

cad-context and the other linked repositories had nothing to commit. Nothing on Silent or the phones was changed.
