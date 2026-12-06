"""Render the curated Manta melody versions from General MIDI instruments."""

import argparse
import json
import subprocess
from dataclasses import dataclass
from itertools import accumulate
from pathlib import Path

from jingle_bells_midi import add_note, write_midi
from render_melodies import CHORDS, PITCH, TUNES, TWINKLE_OUTER, TWINKLE_OUTER_HARMONY


@dataclass(frozen=True)
class Arrangement:
    id: str
    title: str
    tune: str
    version: str
    bpm: int
    program: int
    pitch_shift: int
    description: str
    default: bool = False


ARRANGEMENTS = (
    Arrangement('jingle-bells-piano-bells', 'Jingle Bells', 'jingle-bells', 'Piano & Bells', 130, 0, 0,
                'Piano leads the familiar chorus. Bells join on the closing reprise.'),
    Arrangement('twinkle-music-box', 'Twinkle, Twinkle, Little Star', 'twinkle-twinkle', 'Music Box', 91, 10, 0,
                'A music-box melody over a sparse, fingerpicked guitar part.', True),
    Arrangement('twinkle-piano-strings', 'Twinkle, Twinkle, Little Star', 'twinkle-twinkle', 'Piano & Strings',
                88, 0, -12, 'A low piano melody with soft strings and a varied closing phrase.'),
    Arrangement('frere-jacques-piano', 'Frère Jacques', 'frere-jacques', 'Gentle Piano', 122, 0, 0,
                'Gentle piano with a quiet left hand and a softer second pass.', True),
    Arrangement('frere-jacques-marimba-round', 'Frère Jacques', 'frere-jacques', 'Marimba Round', 122, 12, 0,
                'A marimba leads. A quieter second voice enters two bars later.'),
)


def notes(sequence):
    for token in sequence.split():
        pitch, _, length = token.partition(':')
        yield PITCH[pitch], float(length or 1)


def arrange(item, destination):
    repeats, _, melody, harmony = TUNES[item.tune]
    phrase = list(notes(melody))
    lead = phrase * repeats
    chords = harmony.split() * repeats
    if item.id == 'jingle-bells-piano-bells':
        split = list(accumulate(length for _, length in phrase)).index(32) + 1
        lead += phrase[split:]
        chords += chords[len(chords) // 2:]
    if item.id == 'twinkle-piano-strings':
        lead += list(notes(TWINKLE_OUTER))
        chords += TWINKLE_OUTER_HARMONY.split()
    beats = sum(length for _, length in lead)
    if beats != 2 * len(chords):
        raise ValueError(f'Melody and accompaniment differ in length for {item.id}')

    tempo = round(60_000_000 / item.bpm)
    events = [(0, b'\xff\x51\x03' + tempo.to_bytes(3, 'big'))]
    part = {
        'jingle-bells-piano-bells': (0, 9),
        'twinkle-music-box': (24, 24),
        'twinkle-piano-strings': (0, 48),
        'frere-jacques-piano': (0, 0),
        'frere-jacques-marimba-round': (12, 11),
    }
    backing, accent = part[item.id]
    for channel, program, volume, pan in ((0, item.program, 106, 64), (1, backing, 80, 52), (2, accent, 68, 77)):
        events.extend(((0, bytes((0xC0 | channel, program))), (0, bytes((0xB0 | channel, 7, volume))),
                       (0, bytes((0xB0 | channel, 10, pan)))))

    start = 0.24
    beat = start
    round_version = item.id == 'frere-jacques-marimba-round'
    for index, (pitch, length) in enumerate(lead):
        velocity = (84, 76, 80, 73)[index % 4]
        if item.id == 'frere-jacques-piano' and beat >= start + beats / 2:
            velocity -= 6
        add_note(events, 0, pitch + item.pitch_shift, beat, length * 0.89, velocity)
        if round_version:
            add_note(events, 2, pitch - 12, beat + 8, length * 0.80, 63)
        if item.id == 'jingle-bells-piano-bells' and beat >= start + 64 and length >= 2:
            add_note(events, 2, pitch, beat, min(length * 0.7, 1.4), 71)
        beat += length

    if not round_version:
        for index, chord in enumerate(chords):
            beat = start + 2 * index
            bass, *upper = CHORDS[chord]
            add_note(events, 1, bass, beat, 1.48, 62 if index % 2 == 0 else 55)
            if item.id == 'twinkle-piano-strings':
                for pitch in upper[1:]:
                    add_note(events, 2, pitch, beat, 1.8, 56)
            else:
                for offset, pitch in zip((0.55, 1.0, 1.44), upper):
                    add_note(events, 1, pitch, beat + offset, 0.45, 54)
    write_midi(destination, events)
    return round((start + beats + 8 * round_version) * tempo / 1_000_000 + 0.95, 2)


def render_wave(fluidsynth, soundfont, ffmpeg, midi, wav, duration):
    raw = wav.with_name(f'{wav.stem}-raw.wav')
    subprocess.run([fluidsynth, '-ni', '-T', 'wav', '-O', 's16', '-g', '0.65', '-r', '44100',
                    '-F', raw, soundfont, midi], check=True, stdout=subprocess.DEVNULL)
    frames = round(duration * 44100)
    filters = (f'loudnorm=I=-19:TP=-2:LRA=8,aresample=44100,apad=whole_len={frames},'
               f'atrim=end_sample={frames},afade=t=out:st={duration - 0.35:.2f}:d=0.35')
    subprocess.run([ffmpeg, '-nostdin', '-hide_banner', '-loglevel', 'error', '-y', '-i', raw,
                    '-af', filters, '-c:a', 'pcm_s16le', wav], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('output', 'fluidsynth', 'soundfont', 'ffmpeg'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = []
    for item in ARRANGEMENTS:
        midi = args.output / f'{item.id}.mid'
        wav = args.output / f'{item.id}.wav'
        duration = arrange(item, midi)
        render_wave(args.fluidsynth, args.soundfont, args.ffmpeg, midi, wav, duration)
        tags = [f'tune:{item.tune}', 'instrumental', 'sampled instruments']
        if item.default:
            tags.append('default version')
        manifest.append(dict(id=item.id, label=f'{item.title} - {item.version}', kind='melody', locale='',
                             tags=', '.join(tags), description=item.description, seconds=duration))
        print(f'{item.id}: {duration:.2f} s', flush=True)
    (args.output / 'arrangements.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
