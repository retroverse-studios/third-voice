# How AI was used to make Third Voice

## What generative AI models did

- **Lyrics:** drafted the words, from the manuals, books and comics of the games.
- **Music and singing:** a generative music model makes each recording from the lyrics and a short description of the style. No person sings or plays on them.
- **Code:** wrote the tools in [`tools/`](tools/).
- **Text:** wrote the documents.

More than one model was used. The music model's weights are licensed for non-commercial use, and the songs are free.

[`MAKING-OF.md`](MAKING-OF.md) describes each step and the software used.

- **Site:** wrote the album page and the song section on each game's page. The pictures of the games are frames from the cartridges, taken from [RetroVerse 2600](https://2600.retroverse.studio/).

There is no cover art yet.

## What Michael did

Michael Borck had the idea of a song for each game, with its lyrics, gathered into an album. He chose the music model and decided that the songs are for listening, separate from the sound in the cartridges, and that they are free. He directs the work, and a song is released only when he has listened to it and approved it.

## What AI did not make

The Python language and the open-source libraries the tools use were written by people. The games' own pages credit the earlier games and tools they learn from.

## How the work is checked

- Michael Borck picks each song by listening to its takes. Each song so far had three, and he chose one.
- A program transcribes each take and compares it with the lyrics, to find lines that were sung wrongly. It can mishear, so it only says where to listen.
- I check the work by listening to it. I do not review the code line by line.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/third-voice/issues) or send a pull request.

## The project history

Commits made with a model's help carry a co-author line.
