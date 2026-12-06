# Melody release handoff

Audio Context owns the deployed workbench and the SQLite catalog on `silent`. The [scoped source patch](../nfc-reader-local-melodies/melody-kind.patch) adds Melody imports, grouped browsing, archive visibility rules and the build-time `AUDIO_CONTEXT_LAN_HOST` setting for the existing private listener. The device [melody context](../../../../projects/nfc-reader/melodies/README.md) records the arrangement decisions and revision workflow.

Keep public-domain reference editions and third-party previews with their provenance. The source archive is private, including La-Le-Lu materials. `sources/melodies/release.json` identifies the approved batch, and `SHA256SUMS` verifies its source archive. The MIDI, note reductions and waveform previews have different roles. MIDI and note data are editable inputs, WAVs are the approved performances, and waveform images are derived from those bytes.

For a future change, use the local library to audition a new version while retaining the currently assigned clip. Preserve the existing `tune:<slug>` tag when adding a version to a group. Keep exactly one `default version` where a group has a chosen browse default. The Android agent can use the existing playback contract and should verify a physical tag after assigning a melody.
