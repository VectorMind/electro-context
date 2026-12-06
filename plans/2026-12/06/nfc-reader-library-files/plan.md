# Manta Media Library file layout and phone sync

Replace the ZIP-based playback transport with file-by-file sync. Keep media and metadata exports in Drive, keep the editable catalog in SQLite on `silent`, and give each phone its own persistent local copy of the files it syncs.

## Shared Drive library

```text
audio-sounds-app/
  catalog.json                  Clip catalog exported from SQLite
  tag-metadata.json             Tag labels and clip assignments exported from SQLite
  seen-a13.json                  Export of observations accepted from the phone named A13
  audio/
    effects/
    words/
    phrases/
    songs/
      tunisian songs/
        diki-diki.mp3
        diki-diki.png
```

- Publish library metadata as JSON at the root. The server regenerates these documents from committed SQLite state. They provide transport, inspection, and recovery data. Keep existing clip IDs and metadata values when importing from CSV. Root metadata documents reference paths relative to the library.
- Keep each cover beside its audio file with the same basename. Apply this convention across all audio categories and migrate the old cover directory. Flag ambiguous sidecars before choosing one.
- Move the entire current `tunisian songs` folder into `audio/songs/`, preserving all three MP3 and PNG pairs. Other media uses the same category-first layout.
- Use a short name chosen for each phone. The server publishes the observations for A13 as `seen-a13.json`. Use a filesystem-safe form of the name in the path and keep the display name in the document. Two phones with the same name must choose distinct names. The phone submits its snapshot to its registered server endpoint. The server updates a single export for that phone. Identify managed Drive documents by file identity when publishing. Keep manual exports outside the live snapshot set.
- The Media Library displays assignments from its catalog database. Observations supply scan history and introduce newly seen tags. A missing observation leaves an existing assignment visible.

## SQLite ownership and offline sync

- On `silent`, store `catalog.db` on local disk at `~/.local/share/media-library/catalog.db`. The app on `silent` owns its writes. The initial tables are `clips` keyed by clip ID, `tag_metadata` keyed by UID, `phones` keyed by short phone name, and `tag_observations` keyed by phone name and UID. Observations in this database represent scans received by the server.
- Keep each phone's existing private `databases/tag-register.db`. It owns local observations and persists them during loss of connectivity. Keep the last acknowledged snapshot hash and the current snapshot state on the phone. On reconnect, send the changed snapshot to `silent` over its API. The server upserts the earliest and latest times for each phone and UID in one transaction. Repeating an upload yields the same observations. Acknowledge only after commit. If scans arrive during the upload, the next sync sends the new snapshot.
- The phone uses API operations and individual file downloads. Each database is opened only by processes on its own device. Keep both database files outside the Drive mount and the mirrored media tree.
- On `silent`, mount Drive at `~/mnt/media-library-drive`. Serve the published JSON revision and individual media files with their library-relative paths and content hashes. Use `silent` as the sync endpoint for the initial LAN deployment. Export JSON from the committed database and retry failed exports independently of phone acknowledgements. Verify that a database can be restored from its exports.

## Phone storage

```text
App-private storage/
  databases/tag-register.db
  files/
    media-library/
      catalog.json
      tag-metadata.json
      audio/
        songs/
          tunisian songs/
            diki-diki.mp3
            diki-diki.png
    playback-state/
      active.json
```

- `filesDir/media-library/` mirrors Drive paths and bytes for the metadata and media the phone syncs. Playback uses the clips and covers referenced by the active assignments.
- Keep the selected URL, phone name, sync progress, and active revision in app-private state outside the mirrored tree. Put incomplete transfers in staging and recover the last complete local revision after interruption.
- Download files individually. Skip files whose hashes are already present, and activate changed assignments after all referenced files have been verified. Retain the last working playback revision during an interrupted update. The required offline set is the assignment metadata and the clips and covers it references.
- The final transport publishes individual files. It generates no playback archive on Drive, on `silent`, or on the phone.

## Migration and exit checks

1. Inventory the catalog, discovered songs, existing assignments, cover files, and same-named scan snapshots by Drive ID. Capture the old clip IDs before moving files. Discovered song IDs currently depend on the source path.
2. Verify SQLite catalog reads and writes, JSON exports and restore, media lookups, and sidecar resolution in an isolated copy. Map the existing catalog paths and song IDs to their new paths before applying the Drive moves.
3. Verify that every pre-migration assignment resolves to the same audio bytes after migration. Check that the three Tunisian songs and their covers appear in the Music view.
4. Verify that a named phone records scans offline, resends them safely after reconnect, and causes one root snapshot export. Verify that an assignment remains visible without observations. Identify the current writable phone document before retiring duplicate exports.
5. Verify file-by-file sync on Android, including an assignment-only edit, a changed audio file, an interrupted transfer, and an airplane-mode tap. Retire the existing playback ZIP after the phone has successfully switched.
