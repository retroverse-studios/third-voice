# Third Voice

Songs for [RetroVerse Studios' Atari 2600 games](https://2600.retroverse.studio/). The console has two sound channels. These songs are the third.

They are music to listen to, free to download with their lyrics. They are not in the cartridges.

**Listen:** https://third-voice.retroverse.studio/

**Status, 2026-12-18:** four songs are out, on the album page and on their games' pages: Last Spur, Wake Diver, County Seat and Lot & Block. [`TRACKS.md`](TRACKS.md) lists all 35 and where each one is.

## How it fits together

- Each game's own page has its song: a player, an MP3 and the lyrics.
- This repository keeps the masters, so it holds every released version of every song. The game pages get copies.
- [The album page](https://third-voice.retroverse.studio/) lists every song in one place, grouped into volumes, with a button that plays them all.

| File | What |
| --- | --- |
| [`TRACKS.md`](TRACKS.md) | Every song and its stage. Made from `songs.json` |
| [`songs.json`](songs.json) | Title, style, settings and stage for each song. Edit this, then run `python3 tools/tracks.py` |
| [`lyrics/`](lyrics/) | The words, one file a song |
| `songs/` | The released recordings, when there are some |
| [`tools/sing.py`](tools/sing.py) | Makes a new take of a song with [Canturía](https://github.com/michael-borck/canturia) |
| [`tools/check_words.py`](tools/check_words.py) | Transcribes a take and compares it with the lyrics |
| [`tools/pick.py`](tools/pick.py) | Makes a take the released version of its song, in `songs/` |
| [`tools/to_game.py`](tools/to_game.py) | Puts a song on its game's page, and a note on it in the game's `AI-USE.md` |
| [`tools/site.py`](tools/site.py) | Writes the album page, `site/index.html` |
| [`tools/listen.py`](tools/listen.py) | Makes a local page with every take beside its lyrics, for picking |
| [`MAKING-OF.md`](MAKING-OF.md) | How the songs are made: the steps, the software, the takes and what was chosen |
| [`JOURNAL.md`](JOURNAL.md) | Day-by-day notes behind the making-of |

## Who made this, and how

I have followed the Atari 2600 scene for years, mostly from the edges. Working with generative AI models lets me make things I could not make on my own. The lyrics, the singing, the playing and the tools here are made by generative AI models under my direction, and I choose what is released by listening to it. [`AI-USE.md`](AI-USE.md) says which parts the models made and how the work is checked.

## Licence

Code under the MIT licence ([`LICENSE`](LICENSE)). Songs, lyrics and documents under CC BY-NC-SA 4.0 ([`LICENSE-SONGS`](LICENSE-SONGS)).
