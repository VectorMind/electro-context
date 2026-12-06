# Melody score and audio provenance

Drive folder `Flatshare/audio-sounds-app/sources/melodies/` holds the reference bundle. `scores/` is the notation evidence, `midi/` is the exact rendered input, `tools/` identifies the renderer and sample bank, and `SHA256SUMS` identifies every archived file. The delivered WAVs live in `Flatshare/audio-sounds-app/audio/melodies/` and are indexed by the root catalog. `release.json` records their clip metadata, durations and hashes.

| Tune | Archived reference | Source and attribution |
| --- | --- | --- |
| Jingle Bells | `scores/jingle-bells.svg` | Familiar chorus, James Lord Pierpont. The [dacapo score](https://playdacapo.com/pieces/pierpont-jingle-bells) uses the 1909 Chapple songbook. Public-domain tune. |
| Twinkle, Twinkle, Little Star | `scores/twinkle-twinkle.svg` | Traditional French air, also used for the Alphabet Song. The [dacapo score](https://playdacapo.com/pieces/trad-twinkle-twinkle) refers to the 1881 Franklin Square Song Collection. Public-domain tune. |
| Frère Jacques | `scores/frere-jacques.png` | Traditional French round. [Wikimedia engraving](https://commons.wikimedia.org/wiki/File:Fr%C3%A8re_Jacques.png) by Blahedo, CC BY-SA 2.5. The melody is public domain. |
| Laterne, Laterne | `scores/laterne.pdf` | [Kinder wollen singen](https://www.kinder-wollen-singen.de/lieder/laterne-laterne/) names the traditional tune and a 1943 print. The archived engraving is CC0. |
| Der Mond ist aufgegangen | `scores/der-mond-ist-aufgegangen.svg` | [Johann Abraham Peter Schulz’s 1790 setting](https://en.wikipedia.org/wiki/Der_Mond_ist_aufgegangen#Melody_and_text). Public-domain tune. |
| Weißt du, wie viel Sternlein stehen? | `scores/sternlein.svg` | [Traditional melody](https://de.wikipedia.org/wiki/Wei%C3%9Ft_du,_wie_viel_Sternlein_stehen#Melodie_und_Text), with notation citing [Carus/SWR2](https://www.liederprojekt.org/lied27784-Weisst-du-wie-viel-Sternlein-stehen.html). Public-domain tune. |
| La-Le-Lu | `scores/la-le-lu-oktav.pdf`, `scores/la-le-lu.pdf`, `scores/la-le-lu.json` | Heino Gaze. Reference previews by [OKTAV](https://www.oktav.com/de/d/a612dd39) and [Arrangement-Verlag](https://www.arrangement-verlag.de/pdf/sf615.pdf). The JSON is the local refrain reduction with an arranged ending. Keep the references and takes in the private family library. |
| Schlafe, mein Prinzchen, schlaf ein | `scores/prinzchen.pdf` | [Kinder wollen singen](https://www.kinder-wollen-singen.de/lieder/schlafe-mein-prinzchen/) after Böhme (1895). Historical attribution to Flies, with Fleischmann also proposed. The archived engraving is CC0. |

GeneralUser GS is by S. Christian Collins. The release uses SoundFont SHA-256 `9575028c7a1f589f5770fccc8cff2734566af40cd26ed836944e9a5152688cfe` and [FluidSynth 2.6.3](https://github.com/FluidSynth/fluidsynth/releases/tag/v2.6.3). The [FreePats Disklavier](https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html) was a comparison, separate from the release. Its Zenph Studios recordings are CC BY 3.0. See the [trial implementation record](../../../plans/2026-12/06/nfc-reader-local-melodies/implementation.md) for its settings and hash.
