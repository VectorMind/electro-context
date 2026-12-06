"""Write expressive piano and nylon-guitar MIDI arrangements of Jingle Bells."""

import argparse
import struct
from pathlib import Path

from render_melodies import CHORDS, PITCH, TUNES


TICKS = 480
TEMPO_US = 455_000
GUITAR_CHORDS = {"C": (48, 55, 60, 64), "F": (41, 53, 57, 60), "G": (43, 55, 59, 62)}


def delta(value):
    groups = [value & 127]
    while value > 127:
        value >>= 7
        groups.append((value & 127) | 128)
    return bytes(reversed(groups))


def add_note(events, channel, pitch, beat, length, velocity):
    start = round(beat * TICKS)
    events.append((start, bytes((0x90 | channel, pitch, velocity))))
    events.append((start + round(length * TICKS), bytes((0x80 | channel, pitch, 0))))


def write_midi(destination, events):
    track = bytearray()
    previous = 0
    for tick, event in sorted(events, key=lambda event: event[0]):
        track.extend(delta(tick - previous) + event)
        previous = tick
    track.extend(b"\x00\xff\x2f\x00")
    destination.write_bytes(b"MThd" + struct.pack(">IHHH", 6, 0, 1, TICKS)
                            + b"MTrk" + struct.pack(">I", len(track)) + track)


def write_arrangement(destination, guitar):
    _, _, melody, harmony = TUNES["jingle-bells"]
    program = 24 if guitar else 0
    events = [(0, b"\xff\x51\x03" + TEMPO_US.to_bytes(3, "big"))]
    for channel, volume, pan in ((0, 104, 67), (1, 84, 55)):
        events.extend((
            (0, bytes((0xC0 | channel, program))),
            (0, bytes((0xB0 | channel, 7, volume))),
            (0, bytes((0xB0 | channel, 10, pan))),
        ))

    beat = 0.24
    touches = (0, -6, -2, -8, 2, -4, 1, -3)
    for index, token in enumerate(melody.split()):
        key, _, length = token.partition(":")
        beats = float(length or 1)
        onset = beat + (0.008 if index % 4 == 2 else 0)
        attack = 84 + touches[index % len(touches)] + (5 if beats >= 2 else 0)
        gate = 0.94 if beats >= 2 else 0.82
        add_note(events, 0, PITCH[key] - 12 * guitar, onset, beats * gate, attack)
        beat += beats

    chords = GUITAR_CHORDS if guitar else CHORDS
    names = harmony.split()
    for index, chord in enumerate(names):
        beat = 0.24 + index * 2
        bass, *upper = chords[chord]
        if index % 2 and chord == names[index - 1]:
            bass = upper[0] - 12
        if guitar:
            add_note(events, 1, bass, beat, 1.55, 70)
            for offset, pitch in zip((0.42, 0.86, 1.29), upper):
                add_note(events, 1, pitch, beat + offset, 0.64, 56)
        else:
            add_note(events, 1, bass, beat, 1.06, 68 if index % 2 == 0 else 61)
            for number, pitch in enumerate(upper):
                add_note(events, 1, pitch, beat + 1 + number * 0.022, 0.71, 58 - number * 3)

    write_midi(destination, events)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    write_arrangement(output / "jingle-bells-piano-30s.mid", guitar=False)
    write_arrangement(output / "jingle-bells-guitar-30s.mid", guitar=True)


if __name__ == "__main__":
    main()
