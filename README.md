# Third Voice

Songs for Atari 2600 cartridges. The console has two sound channels. These songs are the third.

They are music to listen to, free to download with their lyrics. They are not in the cartridges.

**Listen:** https://third-voice.retroverse.studio/

**Status, 2026-12-25:** 88 songs are out, in six albums. [`TRACKS.md`](TRACKS.md) lists every song and where it is.

| Album | Songs | About |
| --- | --- | --- |
| RetroVerse Games | 40 | One for each of [RetroVerse Studios' own games](https://2600.retroverse.studio/), made from the game's manual, book or comic |
| Cartridge Worlds | 12 | One for each [Cartridge World](https://worlds.retroverse.studio/), where old carts by different makers are read as one story |
| Cartridge Classics | 20 | Tributes to classic 2600 cartridges from the book [*Design the Game, Direct the AI*](https://michael-borck.github.io/design-the-game-direct-ai/); some are riddles |
| The Machine | 6 | Songs about the console itself |
| Seasons | 5 | Songs for a time of year, so far Christmas; Switchbox Radio plays them only in their season |
| The Workshop | 5 | Songs for the things made beside the games: [Switchbox](https://switchbox.retroverse.studio/), [The All-Day Picture House](https://picture-house.retroverse.studio/), [Picture Cart](https://picture-cart.retroverse.studio/), [Song to Atari](https://song-to-atari.retroverse.studio/) and [Cartwright](https://cartwright.retroverse.studio/) |

## How it fits together

- Each game's own page has its song: a player, an MP3 and the lyrics. Each Cartridge World's page plays its song from this site.
- Every song's lyrics are in markdown, here in `lyrics/` and as `LYRICS.md` in each game's repository, so the [landing kit](https://github.com/retroverse-studios/landing-kit) can make them a page in each site's own look.
- This repository keeps the masters, so it holds every released version of every song. The game pages get copies.
- [The site](https://third-voice.retroverse.studio/) has a page for each album, with a button that plays the whole album. Each song can be heard as it was made, or Through the Atari: the same recording as the console can play one, in 16 levels of volume.
- The songs for the Cartridge Worlds, the Classics, the Machine, the Workshop and the newer games are written, sung and picked in a separate workshop, Cartridge Classics, and come here when they are released (`tools/import_songs.py`).
- Switchbox Radio, the station that plays these songs, takes the released ones from this site. The album in each MP3's tags says which album it belongs to.

| File | What |
| --- | --- |
| [`TRACKS.md`](TRACKS.md) | Every song and its stage. Made from `songs.json` |
| [`songs.json`](songs.json) | Title, style, settings and stage for each song. Edit this, then run `python3 tools/tracks.py` |
| [`lyrics/`](lyrics/) | The words, one file a song: `.txt` as sung, and `.md`, which becomes the song's lyrics page on the site |
| `songs/` | The released recordings |
| `atari/` | The same songs Through the Atari, and `atari.json`, which lists them for the site and for Switchbox Radio |
| [`tools/sing.py`](tools/sing.py) | Makes a new take of a song with [Canturía](https://github.com/michael-borck/canturia) |
| [`tools/check_words.py`](tools/check_words.py) | Transcribes a take and compares it with the lyrics |
| [`tools/pick.py`](tools/pick.py) | Makes a take the released version of its song, in `songs/` |
| [`tools/to_game.py`](tools/to_game.py) | Puts a song on its game's page, and a note on it in the game's `AI-USE.md` |
| [`tools/to_world.py`](tools/to_world.py) | Puts a world song on its Cartridge World page |
| [`tools/import_songs.py`](tools/import_songs.py) | Brings released songs in from the Cartridge Classics workshop |
| [`tools/to_atari.mjs`](tools/to_atari.mjs) | Makes the Through the Atari version of each released song. Needs [Song to Atari](https://github.com/retroverse-studios/song-to-atari) beside this folder. Run it after `pick.py` or `import_songs.py`, then `site.py` |
| [`tools/site.py`](tools/site.py) | Writes the front page and a page for each album |
| [`tools/lyrics.py`](tools/lyrics.py) | Writes each song's lyrics as markdown and lists them in `pages/pages.json`; then `node ../landing-kit/pages.mjs` makes the lyrics pages |
| [`tools/listen.py`](tools/listen.py) | Makes a local page with every take beside its lyrics, for picking |
| [`MAKING-OF.md`](MAKING-OF.md) | How the songs are made: the steps, the software, the takes and what was chosen |
| [`JOURNAL.md`](JOURNAL.md) | Day-by-day notes behind the making-of |

## Who made this, and how

I have followed the Atari 2600 scene for years, mostly from the edges. Working with generative AI models lets me make things I could not make on my own. The lyrics, the singing, the playing and the tools here are made by generative AI models under my direction, and I choose what is released by listening to it. [`AI-USE.md`](AI-USE.md) says which parts the models made and how the work is checked.

## Licence

Code under the MIT licence ([`LICENSE`](LICENSE)). Songs, lyrics and documents under CC BY-NC-SA 4.0 ([`LICENSE-SONGS`](LICENSE-SONGS)).
