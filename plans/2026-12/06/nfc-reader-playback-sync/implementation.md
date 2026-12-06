# Drive playback sync implementation

**Implementation** Complete. **Validation** Partial, both builds passed, an Android instrumentation test passed on the A13, and the phone read two revisions from the same Drive document through one grant. Physical audio playback and the offline tap remain bench checks.

- Audio Context publishes `sync/manta/playback.zip` on assignment edits and rechecks during Tags page refresh. The ZIP carries the full assignment snapshot and every referenced audio file with its SHA-256. The updated Tags page shows the current prefix, publication time and full digests. An isolated fixture verified that changing bytes under an unchanged clip ID changes the package and clip hashes, a missing clip preserves the previous package, and clearing removes an audio reference.
- Android checks the selected Drive document every 15 seconds while the app is open. It validates metadata and audio before applying, keeps the last checked complete revision for offline playback, and has no path to legacy local sound assignments. The on-device package test verified digest validation and preservation of valid cached media after corrupt bytes.
- The A13 first applied `8D7910CE`, published `2026-12-06T10:00:08Z`, then automatically applied `729A9C73`, published `2026-12-06T10:08:09Z`. Drive metadata confirmed that both publications used the same file ID. The second revision added profile identity and left the effective assignments unchanged. Its two cached clips are Night owl and Pond frog. Tag `0AED2A07` is unassigned.

## Scan and track presentation

The A13 was upgraded and applied `1C7A3CB4`. Both Night owl and Pond frog covers in the private phone cache matched their published hashes. Four device tests passed, including display of the synced tag label, separate track title and artwork, stable manual sync controls, and rejection of an invalid artwork hash. A physical NFC playback check remains open.
