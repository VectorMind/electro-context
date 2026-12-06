# NFC reader playback sync

The workbench can assign clips to scanned tags. The current Android app writes scan observations to Drive and still uses locally chosen sounds. Deliver workbench assignments to Android for offline playback.

## Decisions

- **Authoritative store.** Keep `sync/manta/tag-metadata.json` in the shared Audio Context Drive library as the sole place to edit tag metadata and clip assignments. Continue phone-owned scan observations in `seen-*.json`.
- **Editor.** Edit and clear assignments in the workbench. Android displays and plays only from the last fully validated Drive playback revision. With no applied revision, scans still record and assigned playback is silent. The app preserves earlier private data during upgrade without using it for playback.
- **Sync timing.** Check on startup and foreground return, poll every 15 seconds while the app is open and connected, and provide **Sync now**.
- **Offline behavior.** Download the clips referenced by a published playback revision. Validate that the revision and its media are complete before activation. A failed transfer leaves the prior revision available. A cleared assignment from a valid revision removes its playback mapping.
- **Version shown on both apps.** Identify a published playback revision by SHA-256 over the canonical tag metadata, clip references and audio file hashes. Record the UTC publication time. Display the same eight-character prefix and UTC publication time on the workbench and phone, with the full revision, assignment and per-file hashes available in details. Android shows the active revision, last successful check, and whether a newer revision is pending or failed.
- **Transport.** Publish `sync/manta/playback.zip` beside `tag-metadata.json`. Keep it as one Drive document so Android can select it with the document picker and keep read access. Verify that the Drive provider serves later desktop updates through the persisted URI on the A13.
- **Scan and playback display.** Lead with the synced tag label and show the UID below it. Show the actual playing or last played clip separately with its catalog artwork when available. Bundle the artwork with its own hash so it can be verified and used offline. Keep the revision and manual sync controls stable while automatic checks run. Show transient progress for a manual check and keep the last-check timestamp in details.

## Work and ownership

1. Audio Context owns derivation of the playback artifact from the existing Drive mapping and catalog. Include a version and content identity, the full effective assignment list, and the playable bytes or media identities it references. Reuse existing clip IDs across edits. Make assignment edits publish the new revision through the chosen Drive transport.
2. Android owns the read grant, polling, import, cache, displayed sync status, and playback. Stage and validate a revision before changing the active pointer. Skip unchanged media where the verified transport permits it.
3. Use a single paired Drive playback document. The A13 applied two desktop publications across the same stored read grant. [Implementation and verification](implementation.md)

## Exit checks

- Assign Wasser in the workbench. Check startup sync, manual sync, and foreground polling on the A13 without re-pairing per update.
- Disconnect the network and tap the assigned tag. Verify the cached clip plays and an unassigned tag stays silent.
- Change and then clear the assignment. Verify each complete revision takes effect and an interrupted or invalid transfer leaves the previous complete revision active.
- Confirm scanning and observation uploads continue after Android switches to workbench-controlled assignments.
- Compare the displayed hash and publication time in both apps after activation. Replace audio bytes under an unchanged clip ID and confirm the hash changes. Verify a failed or incomplete import keeps the prior active hash visible and reports why the new revision did not apply.
