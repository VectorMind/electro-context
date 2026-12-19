Status: Closed

Closed 2026-12-17: SQLite and file-by-file sync deployed and verified on the A13. The offline tap check is verification only.

# SQLite and file-by-file playback deployment

> Since 2026-12-19 the service runs from `~/apps/audio-context`. The folders below were deleted, so the rollback steps no longer work. See [workspace follow-ups](../../19/workspace-follow-ups/implementation.md#media-library-on-silent).

Deployed to `silent` and the connected Samsung A13 on 2026-12-06. The Media Library remains available at `http://10.0.0.91:4322/`. The user systemd app service is enabled at boot and uses the existing rclone Drive mount.

- `silent` runs the release from `~/apps/audio-context-v2` and owns `~/.local/share/media-library/catalog.db`. The app exports `catalog.json`, `tag-metadata.json`, and `seen-a13.json` to the Drive root.
- Moved the media into the category folders and placed covers beside the matching audio files. Drive confirmed 16 byte-identical moves with their original file IDs. Preserved all 10 catalog clip IDs, including the three Tunisian songs, and all five tag metadata records. Merged the two legacy observation snapshots and verified the A13's subsequent upload.
- The final active Drive tree contains one named observation snapshot and no CSV or playback ZIP. The prior metadata and bundle were backed up outside the Drive mount before the old Drive objects were retired using recoverable Trash.
- Installed the Android update in place with a matching signing certificate. A backup of the existing scan database passed SQLite integrity checks. Configured the A13 to sync from `silent` as `a13`.

## Verification

- The Windows LAN request returned HTTP 200. The workbench displays sticker One beside Pond frog.
- The A13 applied revision `9fc91b5ff516a80fcb8b5ada1414590e8448291231dcce14038ac763e0a2fd62`. Verified exact bytes and SHA-256 for all eight files in its private mirror. The A13 recorded acknowledgement of its scan upload.
- Nine Android JVM tests passed. Two instrumentation tests passed on the A13, covering reuse, interrupted downloads, and invalid paths. The actual device displayed revision `9FC91B5F` after a cold start in airplane mode with Wi-Fi off. Restored its radio settings and retired the legacy extracted cache.
- Restored an isolated SQLite database from root JSON and media. It contained 10 clips, five tag metadata records, and six A13 observations.
- Regenerated waveform, spectrogram, and timeline images for all 10 clips on `silent` with `audiocon previews`. These previews are stored in the checkout's local `.cache/track-previews` directory. Run this command after deploying a fresh checkout or moving library audio paths.
- Pending physical check. Tap an assigned sticker with the A13 offline, then reconnect and verify a newly scanned tag arrives through the named observation endpoint.
