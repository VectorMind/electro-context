# Manta melody library

Each tune has one row in the workbench, a default version for browsing, and separate playable versions. NFC assignments bind to a clip ID, so changing a tune’s browsing default does not change a tag. Use `tune:<slug>` to group clips and `default version` for the preferred member. Use a display label in the form `Tune - Version` and keep duration in the waveform metadata.

[Private shared Melodies view](http://10.0.0.91:4322/?kind=melody) for the approved release.

## Current arrangements

| Tune | Default | Alternate | Arrangement intent |
| --- | --- | --- | --- |
| Jingle Bells | Grand Piano · 30.00 s | Piano & Bells · 45.37 s | The approved piano is the baseline. Bells appear on the closing reprise. |
| Twinkle, Twinkle, Little Star | Music Box · 32.76 s | Piano & Strings · 44.75 s | A sparse music-box rendition and a warmer version with an extra closing phrase. |
| Frère Jacques | Gentle Piano · 32.54 s | Marimba Round · 36.48 s | The second marimba voice enters two bars later and finishes its phrase. Also known as Bruder Jakob. |
| Laterne, Laterne | Quiet Piano · 32.47 s | Lantern Walk · 31.57 s | The traditional lantern-song melody in a slow version and in walking time. |
| Der Mond ist aufgegangen | Soft Piano · 38.28 s | Harp & Strings · 40.85 s | Schulz’s setting, with the two endings retained. |
| Weißt du, wie viel Sternlein stehen? | Music Box · 33.68 s | Piano & Harp · 38.38 s | The recognizable repeated phrases with gentle accompaniment. |
| La-Le-Lu | Soft Piano · 43.15 s | Vibraphone & Guitar · 40.12 s | Heino Gaze’s familiar refrain with a gently resolved instrumental ending. Private family library. |
| Schlafe, mein Prinzchen, schlaf ein | Piano & Strings · 35.25 s | Harp & Celesta · 38.38 s | A rocking 6/8 setting after Böhme. The score credits the historical Flies attribution. |

## Editing and auditioning

- Start from the exact MIDI in the private Drive library under `sources/melodies/midi/`, or edit the score data and regenerate MIDI with the scripts below. Save the user’s specific musical corrections alongside the changed clip ID, score reference, measure or phrase, and the original and revised audio hashes.
- Keep the lead easy to follow through the phone speaker. Use a separate accompaniment part for bass, chords, or a counterline. Add an alternate when it has a distinct texture or mood. End on a complete musical phrase. Around 30–60 seconds is a useful range for these clips.
- Use the Windows [local workbench](http://127.0.0.1:4323/?kind=melody) for comparisons. Import new auditions with their own clip IDs. Preserve the prior WAV when a revision might affect an assigned tag. Record which take the listener chose before treating it as the default.
- The approved Jingle Bells Grand Piano is the reference for sound and pacing. The earlier Nylon Guitar was described as offset. Its audio starts at roughly the same time as the piano, and its staggered accompaniment was a possible contributor. A dedicated Yamaha Disklavier sample bank was auditioned with identical MIDI. Keep those comparisons as background when evaluating new instrument banks.

## Reproducible inputs

- [Score references and provenance](sources.md) lists the editions, rights notes and the private Drive file names.
- [Arrangement scripts](../../../plans/2026-12/06/nfc-reader-local-melodies/) contain the procedural trial, MIDI writer, curated renderers and German note reductions. Reuse the saved MIDI when only changing instruments or mix. For La-Le-Lu, use the local private `scores/la-le-lu.json` from Drive as the German renderer’s final argument.
- The released audio uses Level 2 sampled instruments with GeneralUser GS and FluidSynth 2.6.3. FFmpeg renders the final 44.1 kHz stereo PCM with a −19 LUFS target and a short fade. The exact sample bank and archived release checksums are with the private Drive sources. The approved Piano WAV preserves its original bytes.
- [Trial, render commands and listening history](../../../plans/2026-12/06/nfc-reader-local-melodies/implementation.md). [Rollout and verification](../../../plans/2026-12/06/nfc-reader-melody-rollout/plan.md).
