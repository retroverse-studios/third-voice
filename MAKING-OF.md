# How the songs are made

Each song starts from a game's own documents, is sung several times by a music model on my own server, and is released only after I have listened to every take and chosen one. This page describes the steps, the software and what was tried, and grows as songs are added. The day-by-day notes are in [the journal](JOURNAL.md).

## The steps

1. **Lyrics.** A generative AI model drafts the words from what the game already says: its manual, its companion book, its comic. Each song keeps to the game's facts and leaves its mysteries alone. The words are written in sections (`[Verse]`, `[Chorus]`, `[Bridge]`) of short lines, about 20 to 30 lines a song, since the music model sings a line in roughly eight seconds.
2. **Style.** One line for each song: a genre and a short description of the voice and the instruments, chosen to suit the game. Both are in [`songs.json`](songs.json).
3. **Takes.** [`tools/sing.py`](tools/sing.py) sends the lyrics and the style to the music model through [Canturía](https://github.com/michael-borck/canturia). Each run makes one more take, and the take's number is its seed, so take 2 can be made again from the same words and style. The model chooses the tune, the voice, the arrangement and the length. A take took three or four minutes to make.
4. **A word check.** [`tools/check_words.py`](tools/check_words.py) transcribes each take and compares what was sung with what was written. It prints the share of words it heard and the lines where it heard fewer than half. It mishears singing too, so it only says where to listen.
5. **Picking.** [`tools/listen.py`](tools/listen.py) makes a page on my own computer with every take beside its lyrics. I listen and choose one take of each song.
6. **Release.** [`tools/pick.py`](tools/pick.py) copies the chosen take to [`songs/`](songs/), writes the title, album, licence and lyrics into the MP3, and writes the lyrics beside it as plain text. That is version 1. A new version replaces it, and git keeps every earlier one.
7. **The pages.** [`tools/to_game.py`](tools/to_game.py) copies the song to its game's own page, with a player, the download and the lyrics, and adds a note on the song to the game's `AI-USE.md`. Where the game's site makes pages from its documents with the [landing kit](https://github.com/retroverse-studios/landing-kit), the lyrics become a page of that site, in its own look; elsewhere they are a plain text file. [`tools/site.py`](tools/site.py) rebuilds [the album page](https://third-voice.retroverse.studio/), which lists every released song.

Takes that were not chosen stay on my computer. They are not in this repository.

## The software

| What | Used for | Made by |
| --- | --- | --- |
| [Canturía](https://github.com/michael-borck/canturia) 0.5.0 | Sends lyrics and a style to the music server and saves the song. Used from the command line | Michael Borck |
| [Batuta](https://github.com/michael-borck/batuta) | The song gateway on my own server, which runs the music models | Michael Borck |
| A generative music model | Sings and plays each song from the lyrics and the style. Its weights are open and licensed for non-commercial use, which is one reason the songs are free | Its researchers, who published it openly |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) 1.2.1 | Transcribes takes for the word check | Open source |
| [FFmpeg](https://ffmpeg.org/) 9.0.2 | Writes the tags into each MP3, and checks takes for long silences | Open source |
| Python | Runs the tools in [`tools/`](tools/) | Open source |

## The first four songs

| Game | Song | Drawn from | Style | Takes | Chosen |
| --- | --- | --- | --- | --- | --- |
| Last Spur | Pole Ten | Clara Vance's ledger in the companion book: a telegraph line, cut three years ago, that clicks | Slow western ballad, low female voice, fingerpicked guitar, pedal steel | 3 | Take 2 |
| Wake Diver | Going Down at First Light | Ruth Calder's chart in the manual: a verse for each wreck and her rule for it | Sea shanty, a lead voice and a crew answering, concertina and fiddle | 3 | Take 2 |
| County Seat | Count Them Up | *The Count*, the comic in the box | Fast bluegrass, banjo and fiddle, a man and a woman singing | 3 | Take 2 |
| Lot & Block | Give Them a Reason | The game's rule that people build only if the town gives them a reason | 1980s synth-pop, drum machine, a big chorus | 3 | Take 1 |

What the word check found, as the share of written words it heard:

| Song | Take 1 | Take 2 | Take 3 |
| --- | --- | --- | --- |
| Pole Ten | 3:38, 89% | **3:30, 96%** | 3:27, 94% |
| Going Down at First Light | 2:38, 84% | **3:11, 88%** | 3:00, 63% |
| Count Them Up | 2:08, 98% | **2:10, 91%** | 2:36, 94% |
| Give Them a Reason | **3:22, 92%** | 3:50, 97% | 3:18, 95% |

The chosen takes are in bold. The clearest take was not always the one chosen: words matter, but so do the tune and the voice, which only a listener can judge. Some things the check found:

- Every take of Give Them a Reason was heard as "a life that stays on" (or "stays home") where the words say "a light". The first take was chosen all the same.
- The shanty's answering line, "Haul away down", was never heard as written. Two takes were heard as "All the way down", which still works as a line.
- The third take of the shanty lost its words near the end, and was the one take that clearly failed.

## What was decided along the way

- **Music to listen to, separate from the cartridges.** The songs are not in the games, and the first songs do not borrow from the games' own tunes.
- **Free, for fun.** No streaming services and no paid bundles. That also suits the music model's non-commercial licence.
- **Three takes, then a choice.** The first plan made three takes of every song before the words had been read. That was changed to one take first, then back to three once the words were settled and I said I was happy to choose one of three.
- **The command line, not a web page.** Canturía has both. The songs are made from the command line, so each step can be run again.
- **Facts from the games, nothing invented that matters.** A draft line called Last Spur's missing surveyor a dead man. The game only says he is missing, so it became "the surveyor's charts".

## Making a song again

```bash
python3 tools/sing.py last-spur        # one more take, in takes/last-spur/
python3 tools/check_words.py takes/last-spur/*.mp3
python3 tools/listen.py                # then open takes/listen.html
python3 tools/pick.py last-spur 2      # make take 2 the released version
python3 tools/tracks.py                # update TRACKS.md
```

Canturía reads its server from `~/.canturia.yaml`. A music model gives a different take on a different server or a later version, even from the same seed.
