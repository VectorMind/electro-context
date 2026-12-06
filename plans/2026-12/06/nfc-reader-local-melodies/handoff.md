# Audio Context handoff

Audio Context owns production changes in `C:/dev/VectorMind/audio-context`. The local experiment runs from `projects/nfc-reader/.cache/local-media-library/app` in Electro Context. It uses a separate database and library snapshot. The sibling source checkout and the `silent` installation were outside this trial's change scope.

If the audition is accepted for the shared app, use the [local patch](melody-kind.patch) as a reference. It adds `melody` to the catalog and import type list, stores clips in `audio/melodies/`, and exposes the type in the library and tag picker alongside Songs. Keep the existing clip IDs, storage paths and assignments. The [renderer](render_melodies.py) creates the three 30-second audition WAVs, and the [implementation record](implementation.md) lists the tune references.

Before a later shared rollout, check the normal media import path, selection and playback, catalog restore, pack export, and a melody assigned to a physical tag. Coordinate the playback check with Android. The trial does not select clips or timing for a shared release.

The updated patch also groups tracks in the Media Library using `tune:<slug>` and `default version` catalog tags. It reuses clip rows for waveform, export, and assignment. The new [arrangement renderer](render_final_arrangements.py) and the [implementation record](implementation.md#curated-local-versions) identify the local candidates and their lengths. Preserve every assigned clip ID if any prior audition is retired during a later shared release.
