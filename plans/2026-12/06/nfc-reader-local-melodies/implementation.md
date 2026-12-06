# Local Media Library melody trial

The app listens on `http://127.0.0.1:4323/?kind=melody`. Its app sources, media snapshot, logs and SQLite database live under `projects/nfc-reader/.cache/local-media-library/`. The snapshot restored 26 existing clips before importing six new WAVs. Local edits write to this snapshot and its SQLite database. The private Drive catalog and `silent` were used only as existing context, with the Drive library copied to the workstation for this trial.

After the local process exits, restart it from Electro Context with PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File plans/2026-12/06/nfc-reader-local-melodies/start-local.ps1
```

To rebuild the fixture after cache cleanup, copy `src`, `webapp/src`, `webapp/node_modules`, the three `webapp` configuration and package files, and `config/library.example.toml` from Audio Context into the local `app` directory. Apply `melody-kind.patch` from that copy. Bind `app/config/library.local.toml` to the local `library` directory, copy the Drive library's `audio`, `sources`, and three root JSON files there, and set `AUDIO_CONTEXT_HOME` to `app`, `AUDIO_CONTEXT_DB` to `local-catalog.db` and `PYTHONPATH` to `app/src`. Using Audio Context's `.venv` interpreter, run `python -m audio_context.cli migrate-library --apply`. Render the WAVs with `python render_melodies.py <output-directory>` and import them as `melody` using the catalog CLI.

| Tune | Timbre | Note reference |
| --- | --- | --- |
| Jingle Bells, familiar chorus | Bright bells | [Chapple songbook reference via dacapo](https://playdacapo.com/pieces/pierpont-jingle-bells) |
| Twinkle, Twinkle, Little Star | Music box | [Franklin Square Song Collection reference via dacapo](https://playdacapo.com/pieces/trad-twinkle-twinkle) |
| Frère Jacques | Soft mallet | [Wikimedia Commons score](https://commons.wikimedia.org/wiki/File:Fr%C3%A8re_Jacques.png) |

The first trial used solo lead instruments at 30.36 and 60.36 seconds. The follow-up replaced the three short trials with arrangements of exactly 30 seconds. They add a quiet bass part, plucked chord voicings and a short room sound. Jingle Bells uses offbeat chords. Twinkle and Frère Jacques use broken chords. The lead retains its original timbre and ends on a complete phrase. The local catalog keeps the three short clip IDs. The previous WAVs and catalog database were archived in the local cache.

Verified the initial six Melodies players, SHA-256 equality between generated files and streamed WAVs, and HTTP 206 responses for seeking. Also checked that the local Songs and Words views show existing clips. After replacing the short clips, the regenerated waveform previews each reported 30.0 seconds. Listening preference and phone playback are outside the completed local check.

## Sampled Jingle Bells audition

The local catalog keeps the bell rendition alongside grand piano and nylon guitar. Both sampled arrangements are 30.00 seconds, stereo PCM at 44.1 kHz. The [Python MIDI writer](jingle_bells_midi.py) reuses the chorus note data, varies note velocity and length, and gives piano and guitar different accompaniment patterns. The sampled takes were rendered using [FluidSynth 2.6.3](https://github.com/FluidSynth/fluidsynth/releases/tag/v2.6.3) and [GeneralUser GS](https://github.com/mrbumpy409/GeneralUser-GS), SoundFont SHA-256 `9575028c7a1f589f5770fccc8cff2734566af40cd26ed836944e9a5152688cfe`.

To reproduce, run `python -B jingle_bells_midi.py <output-directory>`, then render each MIDI with `fluidsynth -ni -T wav -O s16 -g 0.65 -r 44100 -F raw.wav <soundfont> <midi>`. The final WAVs used the FFmpeg filter `loudnorm=I=-19:TP=-2:LRA=8,aresample=44100,apad=whole_len=1323000,atrim=end_sample=1323000,afade=t=out:st=29.65:d=0.35` and `-c:a pcm_s16le`. The Media Library generated both 30-second previews on import. The pilot uses sample playback driven by MIDI.

## Selected clips and piano comparison

The user selected Grand piano. Its catalog entry has the `pinned` tag, and the local browse view sorts it first. Clip IDs and audio durations remain stable. The display titles omit duration, which the player reads from the audio preview. The shared Drive catalog holds the Grand piano, Twinkle and Frère Jacques WAVs, verified against the local hashes. The bell, guitar and new piano comparison stay in the local library. The catalog import was a data update on the owning server, with no server code deployment or restart. The currently deployed app can serve the clips and show them under All clips. A rebuild or restore that validates clip types should use the `melody` type patch.

The sampled piano and nylon guitar both cross −50 dBFS at about 110 ms in the initial audio. The guitar accompaniment deliberately starts upper notes between melody beats. The user's perceived offset was reported for that rendition and was not isolated to a more specific cause.

The latest local audition uses the pinned piano MIDI and the same render settings with the [FreePats Yamaha Disklavier Pro](https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html) bank instead of GeneralUser GS. The instrument has five velocity layers and is based on Zenph Studios recordings. The FreePats bank is CC BY 3.0 and had SHA-256 `8757076aecf80abdad1e8f8f6168370399b06f94481796986e6e75ceca09ad21`. Holding the performance fixed makes the two pianos directly comparable. Listen for attack, warmth, and how easily the melody comes through on the intended speaker.

Verified the local pinned ordering, duration-free titles, six waveform image responses, and the streamed Disklavier WAV hash. The shared import generated all three previews. The separate shared HTTP preview check was unavailable after the automatic approval service reached its usage limit.

## Curated local versions

The local Melodies view shows one expandable row per tune. The row plays the default directly. Inside it, every version has a separate clip ID, waveform, duration, tag assignment and pack selection. Catalog tags of the form `tune:<slug>` identify the group, and `default version` selects the preferred clip. The existing clip ID and bytes for Jingle Bells Grand Piano were preserved.

| Tune | Default | Alternate |
| --- | --- | --- |
| Jingle Bells | Grand Piano, 30.00 s | Piano & Bells, 45.37 s |
| Twinkle, Twinkle, Little Star | Music Box, 32.76 s | Piano & Strings, 44.75 s |
| Frère Jacques | Gentle Piano, 32.54 s | Marimba Round, 36.48 s |

The [arrangement renderer](render_final_arrangements.py) creates the five new tracks with the existing FluidSynth and GeneralUser GS tools. The source MIDI and per-track durations are emitted beside the audio. The alternate Jingle Bells brings in bells on its closing reprise. Twinkle adds a closing phrase to the strings version. The marimba round ends after the second voice completes its final phrase.

Five superseded local auditions were archived with their catalog records and WAVs. No tag assignments referenced the archived clips. Verified three expandable rows, the six assignment and seek controls, all six waveform image responses, and SHA-256 equality between the rendered audio and the files served by the workbench. The shared Drive library and server deployment were outside this local trial.

## German bedtime and lantern tunes

Rendered ten new instrumental WAVs using the same Level 2 FluidSynth and GeneralUser GS pipeline. Each title has two selectable tracks and a default in the local grouped view.

| Tune | Default | Alternate | Score reference |
| --- | --- | --- | --- |
| Laterne, Laterne | Quiet Piano, 32.47 s | Lantern Walk, 31.57 s | [Kinder wollen singen, traditional lantern song](https://www.kinder-wollen-singen.de/lieder/laterne-laterne/) |
| Der Mond ist aufgegangen | Soft Piano, 38.28 s | Harp & Strings, 40.85 s | [Schulz setting](https://en.wikipedia.org/wiki/Der_Mond_ist_aufgegangen#Melody_and_text) |
| Weißt du, wie viel Sternlein stehen? | Music Box, 33.68 s | Piano & Harp, 38.38 s | [Traditional melody](https://de.wikipedia.org/wiki/Wei%C3%9Ft_du,_wie_viel_Sternlein_stehen#Melodie_und_Text) |
| La-Le-Lu | Soft Piano, 43.15 s | Vibraphone & Guitar, 40.12 s | [Heino Gaze, publisher preview](https://www.oktav.com/de/d/a612dd39) |
| Schlafe, mein Prinzchen, schlaf ein | Piano & Strings, 35.25 s | Harp & Celesta, 38.38 s | [Kinder wollen singen, after Böhme](https://www.kinder-wollen-singen.de/lieder/schlafe-mein-prinzchen/) |

The [renderer](render_german_melodies.py) uses these score reductions and reuses the established MIDI writer and audio rendering step. Its argument order is `output`, `fluidsynth`, `soundfont`, `ffmpeg`, `private_score`. The La-Le-Lu input is the local `german-melodies/la-le-lu.json` under the workbench cache. It uses the refrain excerpt and adds a tonic ending. Its WAVs and score reference remain in the private local audition.

Verified eight groups with two versions each, all ten new durations, the five default buttons, the streamed WAV hashes, range playback and all ten waveform endpoints. The shared catalog was outside this local audition.
