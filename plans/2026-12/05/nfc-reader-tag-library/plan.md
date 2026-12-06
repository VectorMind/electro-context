# NFC reader tag library

Record scanned Jewel and Type A UIDs on the phone and bring those observations into the Audio Context workbench so tags can be configured alongside the sound library.

## Shared decisions

- The Android app records one row per valid arrival UID in private SQLite storage. UIDs retain all uppercase hex digits, including leading zeros. The active reader uses eight digits for Jewel and eight, fourteen, or twenty for Type A.
- The phone exports a full versioned observation snapshot for its installation. Audio Context merges snapshots by UID and keeps the earliest and most recent observations. The workbench alone edits labels and playback assignments in the authoritative Drive mapping.
- The manual exchange uses `sync/manta/seen-<installation_id>.json` within the configured Audio Context Drive library. Audio Context also accepts Manta observation exports placed directly in the library root. For automatic tag uploads, Android retains write access to one user-selected `seen-<installation_id>-auto.json` in the same library.

## Ownership

| Workspace | Work |
| --- | --- |
| `C:/dev/ESP32Home/nfc-reader-android` | `.plans/2026/12/05/tag-register/plan.md` covers scan storage and export. `.plans/2026/12/05/tag-drive-sync/plan.md` covers automatic document sync. The Android app will also own playback package import. |
| `C:/dev/VectorMind/audio-context` | `plans/2026-12/05/tag-observations/plan.md` covers snapshot reading and the Tags view. The workbench will own tag labels, sound selection, and package export. |

## Exit checks

1. Scan two physical Jewel tags, including a re-tap, and reopen the Android app. Both UIDs are listed once.
2. Save the phone's JSON snapshot into the Drive sync folder and verify that the two UIDs appear in the workbench.
3. Connect the phone to a writable Drive document once. Scan a tag and verify that the open workbench picks up the new observation.
4. Assign one of the exported UIDs a sound and complete the [Drive playback sync checks](../../../../plans/2026-12/06/nfc-reader-playback-sync/plan.md).
