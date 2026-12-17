Status: Closed

Closed 2026-12-17: superseded by the deployed SQLite and file-by-file sync in nfc-reader-library-files.

# Integration observations

The first owner export on 2026-12-05 contained two eight-digit UIDs with repeated observations. The owner reported presenting five tags. Reading the phone's SQLite register over the debug connection confirmed the same two UIDs. Keep the original export in the Audio Context Drive library.

The unified reader firmware supports eight-, fourteen-, and twenty-digit UIDs in its USB frames. The original Android parser and Audio Context snapshot reader only accepted eight digits. The Android update preserves the full UID, keeps the last arrival visible after removal, and shows saved UIDs, arrivals in the session, and distinct UIDs in the session. Audio Context accepts all three lengths and reads the owner's original observation file from the Drive library root.

The Android unit suite and Astro build passed. The Windows workbench displayed both UIDs from the real export and accepted longer UIDs in fixtures. The remaining bench step is to compare live reader and phone UIDs for a Jewel tag and a Type A sticker after USB has connected.

The owner reported all tags working after the update. A follow-up manual export contained five unique UIDs, including three fourteen-digit sticker UIDs. The workbench displayed all five. The next verification is a new arrival through the automatic Drive document connection.
