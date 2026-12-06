"""Score reductions of four traditional tunes, in quarter-note beats."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Tune:
    title: str
    melody: str
    harmony: str
    source: str
    rights: str = 'Public-domain tune; original instrumental arrangement.'


STERNLEIN_A = ('F4:.5 G4:.5 | A4 A4 Bb4:.5 G4:.5 | D5:.5 C5:.5 C5 A4:.5 C5:.5 | '
               'C5:.5 Bb4:.5 Bb4 C5:.5 Bb4:.5 | A4:2')
STERNLEIN_A_HARMONY = 'F | F:2 C7 | F:2 F#dim | Gm:2 C7 | F:2'
STERNLEIN_B = 'C5:.5 A4:.5 | A4:.5 G4:.5 G4 D5:.5 Bb4:.5 | Bb4:.5 A4:.5 A4'
STERNLEIN_B_HARMONY = 'F | G7 C C7 | F:2'
MOND = ('F4 | G4 F4 Bb4 A4 | G4:2 F4 A4 | A4 A4 D5 C5 | Bb4:2 A4 A4 | A4 A4 Bb4 A4 | ')
MOND_HARMONY = 'F | C7 F Bb F | Bb C7 F:2 | A7 Dm Bb D7 | Gm C7 F:2 | Dm:2 Gm Bb | '
PRINZCHEN_FIRST = 'A4:.5 Bb4:.5 A4:.5 G4:.5 F4:.5 G4:.5 | F4 R:2'

TUNES = {
    'laterne-laterne': Tune(
        'Laterne, Laterne',
        'F4:.5 | C5 A4:.5 F4:.5 | C5 A4 | C5:.5 C5:.5 D5:.5 D5:.5 | C5 A4:.5 F4:.25 A4:.25 | '
        'C5:.5 C5:.5 A4:.5 F4:.25 A4:.25 | C5:.5 C5:.5 A4:.5 F4:.25 A4:.25 | '
        'C5:.5 C5:.25 C5:.25 D5:.25 D5:.25 D5:.5 | C5:.5 C5:.5 A4:.5',
        'F:.5 | F:2 | F:2 | F Bb | F:2 | F:2 | F:2 | F Bb | F:1.5',
        'Traditional lantern song, printed in Kindermund Heimatgrund (1943). '
        'https://www.kinder-wollen-singen.de/lieder/laterne-laterne/',
    ),
    'der-mond-ist-aufgegangen': Tune(
        'Der Mond ist aufgegangen',
        MOND + 'G4:3 | ' + MOND + 'G4 G4 F4:1.5',
        MOND_HARMONY + 'C:3 | ' + MOND_HARMONY + 'C7:2 F:1.5',
        'Johann Abraham Peter Schulz, Lieder im Volkston (1790). '
        'https://en.wikipedia.org/wiki/Der_Mond_ist_aufgegangen#Melody_and_text',
    ),
    'sternlein': Tune(
        'Weißt du, wie viel Sternlein stehen?',
        ' | '.join((STERNLEIN_A, STERNLEIN_A, STERNLEIN_B, STERNLEIN_B,
                    STERNLEIN_A.replace('D5:.5 C5:.5 C5', 'D5 C5'))),
        ' | '.join((STERNLEIN_A_HARMONY, STERNLEIN_A_HARMONY, STERNLEIN_B_HARMONY,
                    STERNLEIN_B_HARMONY, STERNLEIN_A_HARMONY)),
        'Traditional melody, documented with the 19th-century song. '
        'https://de.wikipedia.org/wiki/Wei%C3%9Ft_du,_wie_viel_Sternlein_stehen#Melodie_und_Text',
    ),
    'schlafe-mein-prinzchen': Tune(
        'Schlafe, mein Prinzchen, schlaf ein',
        PRINZCHEN_FIRST + ' | F4:.5 Bb4:.5 Bb4:.5 Bb4:.5 C5:.5 D5:.5 | C5 R:2 | '
        'G4:.5 F#4:.5 G4:.5 G4:.5 F#4:.5 G4:.5 | A4 R:2 | '
        'A4:.5 G4:.5 A4:.5 Bb4:.5 A4:.5 Bb4:.5 | C5 R:2 | '
        'D5:.5 C#5:.5 D5:.5 D5:.5 C#5:.5 D5:.5 | F5 R:2 | '
        'C5:.5 C5:.5 C5:.5 C5:.5 B4:.5 C5:.5 | F5 R:2 | '
        'Bb4:.5 C5:.5 Bb4:.5 A4:.5 Bb4:.5 C5:.5 | G4 R:2 | ' + PRINZCHEN_FIRST,
        'F:1.5 C7:1.5 | F:3 | Bb:3 | F:3 | Gm:3 | F:3 | F:1.5 C7:1.5 | F:3 | '
        'Dm:3 | Dm:3 | C:3 | F:3 | Bb:3 | C7:3 | F:1.5 C7:1.5 | F:3',
        'Tune historically attributed to Flies, after Böhme (1895). '
        'https://www.kinder-wollen-singen.de/lieder/schlafe-mein-prinzchen/',
    ),
}
