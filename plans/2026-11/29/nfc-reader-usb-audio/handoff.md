# Firmware and Android handoff

**Firmware owner.** Follow the [handoff in the firmware checkout](../../../../../../ESP32Home/nfc-reader/.plans/2026/11/29/usb-tag-events/handoff.md) for the C3 phone profile, exact frame bytes and proposed idle screen. Return the build command, revision, serial capture and on-panel observation.

**Android owner.** Resolve the Android workspace through the device manifest and follow its initial USB audio plan. Begin with a parser fixture containing the example frame and boot text from the current console. Implement the [phone flow](plan.md#app-behavior), first proving one bundled sound, then a persisted file assignment. Confirm the dependency minimums against the measured phone API before pinning versions. Return the app workspace, build settings, APK build command and physical USB/playback results.
