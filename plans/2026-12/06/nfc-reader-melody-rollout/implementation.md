# Melody release on the private Media Library

> Since 2026-12-19 the service runs from `~/apps/audio-context`. The folders below were deleted, so the rollback steps no longer work. See [workspace follow-ups](../../19/workspace-follow-ups/implementation.md#media-library-on-silent).

## Release inputs

- [Melody context](../../../../projects/nfc-reader/melodies/README.md) records the current versions and how to revise their MIDI. [Score provenance](../../../../projects/nfc-reader/melodies/sources.md) identifies every reference edition.
- The private Drive archive is `Flatshare/audio-sounds-app/sources/melodies/`. Its `scores/` has nine original score snapshots and the private La-Le-Lu note reduction. `midi/` has all sixteen release sequences. `tools/` has the Python renderers, the GeneralUser GS bank and FluidSynth Windows release. `auditions/` retains the earlier local performances and their catalog records. The library stores live WAVs in `audio/melodies/`. `release.json` and `SHA256SUMS` record exact assets.
- The grouped workbench source is in the [Audio Context patch](../nfc-reader-local-melodies/melody-kind.patch). The standalone build permits the configured LAN host `10.0.0.91` while retaining the existing same-origin enforcement for browser form submissions. The production library and files remain private.

## Integration and recovery

- Candidate release `~/apps/audio-context-melodies-v3.mmZBrdvu` was built with the existing Node.js 22 runtime. It uses the original version’s Python environment and installed Node dependencies. Its source, standalone build, and library configuration are in the candidate directory.
- An isolated restore of the preceding catalog on `silent` verified all eight groups, sixteen previews and WAV hashes, range playback, pack export and the phone manifest before the live update. The private source archive passed `sha256sum -c SHA256SUMS` on the Drive mount.
- The live SQLite database was backed up to `~/.local/share/media-library/melodies-before-20261206-200802.db`. The catalog import preserved assignments and phone bindings. It reused the approved Grand Piano WAV by hash and kept its clip ID. The two superseded shared trial clips were archived in the workbench while their original files and IDs remain available to any existing assignment. Playback revision `efb6750550f1e5025c0cecafcd2eaae9e6d2c40eb139180af9d7b1e422bbfa40` contains the updated catalog.
- The `melodies-v3.conf` systemd drop-in points `media-library.service` at the candidate. To roll back the app, remove that specific drop-in, reload the user systemd configuration and restart `media-library.service`. This restores the prior app without rolling back tags or observations. Use the SQLite backup as recovery evidence and reconcile later records if a data repair is ever required.
- The live LAN address passed the same checks as the fixture, including a same-origin two-clip pack download and the phone manifest. The service reported active. The independent physical A13 tag check remains pending in the existing library sync packet.
- The Windows Drive mirror matched the approved catalog entries and the SHA-256 hashes of all sixteen WAVs and all forty-three archived source files.
