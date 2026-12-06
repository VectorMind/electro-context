"""Render two scored instrumental versions of each selected German melody."""

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

from german_tunes import TUNES, Tune
from jingle_bells_midi import add_note, write_midi
from render_final_arrangements import render_wave


@dataclass(frozen=True)
class Version:
    tune: str
    key: str
    name: str
    tempo: int
    lead: int
    backing: int
    texture: str
    description: str
    preferred: bool = False
    repeats: int = 1


VERSIONS = (
    Version('laterne-laterne', 'quiet-piano', 'Quiet Piano', 62, 0, 46, 'broken',
            'A slow piano version with a few soft harp notes.', True, 2),
    Version('laterne-laterne', 'lantern-walk', 'Lantern Walk', 96, 9, 24, 'pulse',
            'Bright glockenspiel and a gentle walking guitar pulse.', repeats=3),
    Version('der-mond-ist-aufgegangen', 'soft-piano', 'Soft Piano', 78, 0, 0, 'broken',
            'A flowing piano melody with a quiet left hand.', True),
    Version('der-mond-ist-aufgegangen', 'harp-strings', 'Harp & Strings', 73, 46, 48, 'sustain',
            'Plucked harp with low, sustained strings.'),
    Version('sternlein', 'music-box', 'Music Box', 88, 10, 24, 'broken',
            'Soft guitar comes in below the music-box melody.', True),
    Version('sternlein', 'piano-harp', 'Piano & Harp', 77, 0, 46, 'broken',
            'A gently paced piano rendition with answering harp notes.'),
    Version('la-le-lu', 'soft-piano', 'Soft Piano', 91, 0, 0, 'broken',
            'A soft piano arrangement of the refrain, with a quiet closing cadence.', True),
    Version('la-le-lu', 'vibraphone-guitar', 'Vibraphone & Guitar', 98, 11, 24, 'pulse',
            'Vibraphone plays the refrain over a light nylon guitar pulse.'),
    Version('schlafe-mein-prinzchen', 'piano-strings', 'Piano & Strings', 84, 0, 48, 'sustain',
            'Gentle piano with soft strings beneath the rocking melody.', True),
    Version('schlafe-mein-prinzchen', 'harp-celesta', 'Harp & Celesta', 77, 46, 8, 'broken',
            'A harp melody with quiet celesta accents in the gaps.'),
)

CHORDS = {
    'F': (41, 53, 57, 60), 'F7': (41, 53, 57, 63), 'Bb': (46, 53, 58, 62), 'Bbm': (46, 53, 58, 61),
    'C': (48, 55, 60, 64), 'C7': (48, 55, 58, 64), 'A7': (45, 55, 57, 61), 'Dm': (50, 57, 60, 65),
    'D7': (50, 57, 60, 66), 'Gm': (43, 55, 58, 62), 'G7': (43, 53, 59, 62),
    'F#dim': (42, 54, 57, 60), 'Abdim': (44, 53, 56, 59), 'C#dim': (49, 55, 58, 61),
}
PITCH_CLASS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def note_number(name):
    step = PITCH_CLASS[name[0]]
    accidental = {'': 0, 'b': -1, '#': 1}[name[1:-1]]
    return 12 * (int(name[-1]) + 1) + step + accidental


def beats(pattern):
    for token in pattern.split():
        value, _, length = token.partition(':')
        yield value, float(length or 1)


def accompany(events, version, chord, start, span):
    bass, *tones = CHORDS[chord]
    add_note(events, 1, bass, start, min(span * 0.78, 1.65), 59)
    if span < 1:
        return
    if version.texture == 'sustain':
        for pitch in tones[1:]:
            add_note(events, 1, pitch, start + 0.11, span - 0.15, 50)
    elif version.texture == 'pulse':
        for pitch in tones:
            add_note(events, 1, pitch, start + span * 0.5, min(span * 0.44, 0.68), 52)
    else:
        for fraction, pitch in zip((0.26, 0.50, 0.73), tones):
            add_note(events, 1, pitch, start + span * fraction, min(span * 0.23, 0.70), 52)


def arrange(version, tune, destination):
    melody = [list(beats(bar)) for bar in tune.melody.split('|')]
    harmony = [list(beats(bar)) for bar in tune.harmony.split('|')]
    if [sum(span for _, span in bar) for bar in melody] != [sum(span for _, span in bar) for bar in harmony]:
        raise ValueError(f'Melody and harmony measure lengths differ for {version.tune}')

    tempo = round(60_000_000 / version.tempo)
    events = [(0, b'\xff\x51\x03' + tempo.to_bytes(3, 'big'))]
    for channel, instrument, volume, pan in ((0, version.lead, 106, 64), (1, version.backing, 79, 58)):
        events.extend(((0, bytes((0xC0 | channel, instrument))), (0, bytes((0xB0 | channel, 7, volume))),
                       (0, bytes((0xB0 | channel, 10, pan)))))
    beat = 0.23
    for repeat in range(version.repeats):
        for phrase, chords in zip(melody, harmony):
            onset = beat
            for index, (note, span) in enumerate(phrase):
                if note != 'R':
                    velocity = (80, 74, 77, 73)[index % 4] - 3 * repeat
                    add_note(events, 0, note_number(note), beat, span * 0.94, velocity)
                beat += span
            for chord, span in chords:
                accompany(events, version, chord, onset, span)
                onset += span
        if repeat + 1 < version.repeats:
            beat += 0.5

    write_midi(destination, events)
    return round(beat * tempo / 1_000_000 + 0.8, 2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('output', 'fluidsynth', 'soundfont', 'ffmpeg', 'private_score'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    tunes = TUNES | {'la-le-lu': Tune(**json.loads(args.private_score.read_text(encoding='utf-8')))}
    manifest = []
    for version in VERSIONS:
        tune = tunes[version.tune]
        slug = f'{version.tune}-{version.key}'
        midi = args.output / f'{slug}.mid'
        wav = args.output / f'{slug}.wav'
        duration = arrange(version, tune, midi)
        render_wave(args.fluidsynth, args.soundfont, args.ffmpeg, midi, wav, duration)
        tags = [f'tune:{version.tune}', 'instrumental', 'sampled instruments',
                'lantern song' if version.tune == 'laterne-laterne' else 'lullaby']
        if version.preferred:
            tags.append('default version')
        manifest.append(dict(id=slug, label=f'{tune.title} - {version.name}', kind='melody', locale='de-DE',
                             tags=', '.join(tags), source=tune.source, license=tune.rights,
                             description=version.description, seconds=duration))
        print(f'{slug}: {duration:.2f} s', flush=True)
    (args.output / 'arrangements.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
