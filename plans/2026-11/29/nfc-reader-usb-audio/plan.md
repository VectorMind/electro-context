# Direct USB tag-to-sound prototype

Use the phone as USB host and audio player. The Android app built and launched on the Samsung SM-A137F (Android 14, API 34), which advertises USB host support. The phone firmware and app implement both events below. Bus power, actual reader enumeration, tag transitions and audio playback on this handset await a direct cable test.

## First check with the current reader

Open a CDC-ACM serial terminal on the target phone, connect the reader and grant USB access. Use 115200 8N1. Check that the OLED starts, the reader stays powered during scans, and the terminal receives a line such as `@MANTA/1 TAG 0012ABCD` on the phone profile (the diagnostic profile prints `Jewel tag UID: 00 12 AB CD`) matching the OLED. Remove and present the tag again. Record phone model, Android API, cable, USB vendor/product IDs, interface descriptors and the observed lines. If the OLED lights but the device is absent, check the data cable and host/OTG setting before investigating the parser. Close the terminal before opening the prototype app. [Android USB host](https://developer.android.com/develop/connectivity/usb/host) · [C3 USB Serial/JTAG](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-guides/usb-serial-jtag-console.html)

## Proposed serial contract

One-way ASCII at the current port settings. Emit a complete line per Jewel arrival or confirmed removal, with a reserved prefix, protocol version, event name and eight uppercase hex digits in OLED byte order. End with LF. Example including the leading zero byte, shown without its terminator:

~~~text
@MANTA/1 TAG 0012ABCD
@MANTA/1 REMOVED 0012ABCD
~~~

Emit on first detection and on a different UID. Holding the same tag produces one event. A confirmed removal rearms it using the existing 250 ms debounce. Confirmed removal emits REMOVED once with the last UID. A direct swap emits only TAG for the new UID. A transport failure never rearms playback. Keep normal application diagnostics quiet in the phone build and reserve the prefix exclusively for protocol frames. Route frames through one writer so application logs cannot split them.

The phone buffers across USB reads, splits on LF, strips one optional trailing CR and accepts only a full match for `@MANTA/1 (TAG|REMOVED) [0-9A-F]{8}`. Ignore all other lines, including startup messages and future versions. Cap each pending line at 64 bytes and discard an oversized line through the next LF. Clear partial input on disconnect. The reader reports live arrivals without replay. Show “Ready to scan” after the port opens and prompt for a fresh tap if a tag was already present.

## Android development setup

Follow the [Android repository setup guide](https://github.com/ESP32Home/nfc-reader-android#start-on-windows) for Studio, SDK selection, phone inventory and debugging.

## App behavior

Use Android USB Host and the CDC-ACM driver in usb-serial-for-android. Enumerate on launch and handle attach, permission denial, detach and reattach. Identify the reader using the observed device and serial interface. Open one port, read off the UI thread, close it on detach and show permission or connection state. [USB host lifecycle](https://developer.android.com/develop/connectivity/usb/host) · [Serial driver](https://github.com/mik3y/usb-serial-for-android)

First map a known UID to a bundled sound. Then let the user scan a tag and assign an audio file through the system picker using `ACTION_OPEN_DOCUMENT` with `audio/*`. Persist the read grant and UID-to-URI mapping. Use one player for bundled and selected audio. A mapped tap starts its clip from the beginning, replacing current playback. REMOVED shows the removed UID and clears a matching active tag. A stale removal preserves a newer active UID. Playback continues. An unknown tag displays its UID for assignment and leaves current playback alone. If a file becomes unavailable, offer to select it again. [Android document picker and persistent grants](https://developer.android.com/training/data-storage/shared/documents-files)

## Exit checks

- Capture a C3 startup, held tag, direct A-to-B swap and removal/re-tap. Confirm UID byte order and leading zeros. Test the parser with split frames, two lines in one read, CRLF, boot text, a malformed UID, an oversized line and a disconnect mid-frame. Only complete valid arrivals trigger action.
- On the target phone, verify permission denial and retry, unplug/replug, one sound per held tag, the second sound on a tag swap, replay after removal, unknown UID handling and a picked file that still plays after restarting the app.
- Record the phone/API, firmware and app revisions, cable and results. Keep raw captures in the device Drive home. Track implementation via the [owner handoff](handoff.md).
