# Media Library migration handoff

The [integration plan](plan.md) defines the shared root layout, phone names, and file-for-file sync. The current Drive library is mounted on `silent` at `~/mnt/media-library-drive`. Its working deployment includes local Media Library changes beyond the cloned commit.

## Audio Context owner

Workspace `C:/dev/VectorMind/audio-context`. Start in `src/audio_context/library.py`, `src/audio_context/tags.py`, the catalog CLI, and the Astro media and assignment routes.

First, prove the path and artwork migration against an isolated copy. The current catalog is CSV, extra song folders must be top-level, discovered song IDs are path-derived, and catalog artwork can come from the separate `covers/` directory. Preserve IDs and original media bytes. Import into the local SQLite catalog before switching live writes, and export JSON to the Drive root. Prepare the idempotent phone observation endpoint and the per-file download endpoint. Display saved assignments independently of observations. Coordinate the production data move and retirement of the playback ZIP with Android.

Return the before-and-after clip ID and path mapping, hashes for moved media, observed cover collisions, and verification of the deployed app against the Drive mount.

## Android owner

Workspace `C:/dev/ESP32Home/nfc-reader-android`. Start in the existing tag register, `TagSync.kt`, and `PlaybackSync.kt`. Keep the local SQLite scan register and use a user-chosen short phone name to submit observations to the server. Persist acknowledgement state so a failed upload retries after reconnect. Replace ZIP import with file-by-file download into the persistent `filesDir/media-library/` mirror while preserving the previous complete offline revision through failed or partial updates.

Return evidence that a phone named A13 updates `seen-a13.json`, that synced files match their source bytes and paths, that unchanged media is reused, and that an airplane-mode tap plays the expected clip after restarting the app.
