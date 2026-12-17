Status: Closed

Closed 2026-12-17: deployed in 0.8.0. Later builds show live open and closed contact states.

The design and heat-cut contact mapping were selected on 2026-12-12.

Implemented the optional seven-contact snapshot in Home Automation and the 21 dp fixed icon column in Home Console. The backend suite passed 49 tests and the Android build and 11 unit tests passed. At the Galaxy viewport in the emulator, all seven Home lanes remained visible. A door-only opening set the Living room indicator to Open. Closing all three contacts showed Closed, and an unverified door with both windows closed showed Unknown. Neither Hallway nor Balcony had an indicator, and an older snapshot without `roomApertures` kept the previous layout.

Deployed to Silent and installed Home Console 0.8.0, version code 13, in place on the Galaxy S24+ on 2026-12-12. The live API exposed four groups with all seven configured contacts. The Galaxy matched the API's four Unknown states and showed the indicators in one fixed column. No contact had reported a fresh state since this restart during verification, so physical open and closed transitions remain pending. The rollback files are in `~/.local/share/home-automation-api/apertures-rollout.sIREkS6V/before/`, and the previous signed APK is retained in the ignored project cache.

The deployed APK matches SHA-256 `02f884b58878754ac22b4b961a010cfbb056da99938cc51e77b80c600d65cc65`. Uploaded it to Flatshare and verified the Drive folder lists the [same named APK](https://drive.google.com/file/d/15yjg-nXmXZmogWCi4n08WqwoImGnvFtR/view?usp=drivesdk) at 29,491,324 bytes.
