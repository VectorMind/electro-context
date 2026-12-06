"""Render the local audition clips from public-domain note sequences."""

import argparse
import math
import sys
import wave
from array import array
from pathlib import Path


RATE = 24_000
DURATION = 30
PITCH = {"c": 72, "d": 74, "e": 76, "f": 77, "g": 79, "a": 81, "lowg": 67}
JINGLE_OPENING = "e e e:2 e e e:2 e g c d e:4"
JINGLE_BRIDGE = "f f f f f e e e:.5 e:.5"
TWINKLE_OUTER = "c c g g a a g:2 f f e e d d c:2"
TWINKLE_MIDDLE = "g g f f e e d:2"
FRERE_FIRST = "c d e c"
FRERE_SECOND = "e f g:2"
FRERE_THIRD = "g:.5 a:.5 g:.5 f:.5 e c"
FRERE_FOURTH = "c lowg c:2"

# Chord names mark half-bars. The first note carries the bass; upper notes voice the harmony.
CHORDS = {"C": (48, 55, 60, 64), "F": (41, 57, 60, 65), "G": (43, 55, 59, 62)}
JINGLE_HARMONY = "C C C C C C C C F F F C C G G G"
TWINKLE_OUTER_HARMONY = "C C F C F C G C"
TWINKLE_MIDDLE_HARMONY = "C F C G"
FRERE_HARMONY = "C C C C C C C C F C F C C C C C"

TUNES = {
    "jingle-bells": (
        1, "bells",
        " ".join((JINGLE_OPENING, JINGLE_BRIDGE, "e d d e d:2 g:2",
                  JINGLE_OPENING, JINGLE_BRIDGE, "g g f d c:4")),
        JINGLE_HARMONY + " C C C C C C C C F F F C C G C C",
    ),
    "twinkle-twinkle": (
        1, "music box",
        " ".join((TWINKLE_OUTER, TWINKLE_MIDDLE, TWINKLE_MIDDLE, TWINKLE_OUTER)),
        " ".join((TWINKLE_OUTER_HARMONY, TWINKLE_MIDDLE_HARMONY,
                  TWINKLE_MIDDLE_HARMONY, TWINKLE_OUTER_HARMONY)),
    ),
    "frere-jacques": (
        2, "soft mallet",
        " ".join(phrase for phrase in (FRERE_FIRST, FRERE_SECOND, FRERE_THIRD, FRERE_FOURTH) for _ in range(2)),
        FRERE_HARMONY,
    ),
}

# Each partial has a frequency ratio, relative level and decay time in seconds.
PARTIALS = {
    "bells": ((1, 0.8, 0.40), (2, 0.19, 0.16), (3.02, 0.08, 0.10), (4.11, 0.03, 0.06)),
    "music box": ((1, 0.83, 0.44), (2, 0.15, 0.22), (3, 0.05, 0.12)),
    "soft mallet": ((1, 0.89, 0.37), (2, 0.10, 0.12), (3.98, 0.05, 0.07)),
    "plucked keys": ((1, 0.76, 0.35), (2, 0.23, 0.17), (3, 0.08, 0.08)),
    "soft bass": ((1, 0.50, 0.43), (2, 0.37, 0.29), (3, 0.14, 0.11)),
}


def add_note(signal, start, seconds, pitch, timbre, gain):
    frequency = 440 * 2 ** ((pitch - 69) / 12)
    start_frame = round(start * RATE)
    note_length = seconds + 0.22
    partials = PARTIALS[timbre]
    for offset in range(min(round(note_length * RATE), len(signal) - start_frame)):
        t = offset / RATE
        edge = min(1.0, t / 0.012, (note_length - t) / 0.06)
        release = math.exp(-max(0.0, t - seconds * 0.88) / 0.11)
        tone = sum(level * math.exp(-t / decay) * math.sin(math.tau * frequency * ratio * t)
                   for ratio, level, decay in partials)
        signal[start_frame + offset] += gain * edge * release * tone


def render(destination, notes, repeats, timbre, harmony):
    tokens = [token.partition(":") for token in notes.split()]
    sequence = [(PITCH[pitch], float(length or 1)) for pitch, _, length in tokens]
    half_bars = harmony.split()
    phrase_beats = sum(beats for _, beats in sequence)
    if len(half_bars) * 2 != phrase_beats:
        raise ValueError(f"Harmony and melody lengths differ for {destination.name}")
    lead, tail = 0.06, 0.40
    beat_seconds = (DURATION - lead - tail) / (phrase_beats * repeats)
    signal = array("f", [0.0]) * (DURATION * RATE)
    beats_elapsed = 0.0
    for pitch, beats in sequence * repeats:
        start = lead + beats_elapsed * beat_seconds
        accent = 1.0 if beats_elapsed % 4 == 0 else 0.89
        add_note(signal, start, beats * beat_seconds, pitch, timbre, accent)
        beats_elapsed += beats

    previous = None
    for index, chord in enumerate(half_bars * repeats):
        start = lead + index * 2 * beat_seconds
        bass, *upper = CHORDS[chord]
        if index % 2 == 0 or chord != previous:
            add_note(signal, start, 1.55 * beat_seconds, bass, "soft bass", 0.24)
        else:
            add_note(signal, start, 1.2 * beat_seconds, upper[0] - 12, "soft bass", 0.17)
        # A light offbeat chord for the bells, a broken chord for the gentler tunes.
        offsets = (0.95, 1.0, 1.05) if timbre == "bells" else (0.50, 1.0, 1.5)
        for offset, pitch in zip(offsets, upper):
            add_note(signal, start + offset * beat_seconds, 0.45 * beat_seconds,
                     pitch, "plucked keys", 0.12)
        previous = chord

    dry = signal[:]
    for delay, gain in ((0.031, 0.09), (0.067, 0.05), (0.119, 0.025)):
        frames = round(delay * RATE)
        for index in range(frames, len(signal)):
            signal[index] += gain * dry[index - frames]

    peak = max(map(abs, signal))
    pcm = array("h", (round(sample * 15_000 / peak) for sample in signal))
    if sys.byteorder != "little":
        pcm.byteswap()
    with wave.open(str(destination), "wb") as clip:
        clip.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        clip.writeframes(pcm.tobytes())
    print(f"{destination.name}: {DURATION:.2f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    for slug, (repeats, timbre, notes, harmony) in TUNES.items():
        render(output / f"{slug}-30s.wav", notes, repeats, timbre, harmony)


if __name__ == "__main__":
    main()
