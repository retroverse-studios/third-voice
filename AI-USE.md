# How AI was used to make Third Voice

## What generative AI models did

- **Lyrics:** drafted the words. For RetroVerse Studios' games, from their manuals, books and comics. For the Workshop's tools and pages, from each project's own README. For the Cartridge Worlds, from each world's page only. For the Machine and the Classics, from the book *Design the Game, Direct the AI* and published sources, such as the Stella Programmer's Guide and encyclopedia articles; a model checked each fact against them, and lines that could not be confirmed were left out. For the Seasons album, Christmas songs about a console under the tree, from the facts of what came in the box; one, *Deck the Den*, puts new words to the carol *Deck the Hall*, whose words and tune are in the public domain, and keeps its last verse nearly as it was.
- **Music and singing:** a generative music model makes each recording from the lyrics and a short description of the style. No person sings or plays on them.
- **Code:** wrote the tools in [`tools/`](tools/). One of them makes the Through the Atari versions. No AI model is used in that step: it is ordinary sound processing, applied to the released song.
- **Text:** wrote the documents.

More than one model was used. The music model's weights are licensed for non-commercial use, and the songs are free.

[`MAKING-OF.md`](MAKING-OF.md) describes each step and the software used.

- **Site:** wrote the album pages, a lyrics page for each song, and the song section on each game's and each world's page. The pictures of the games are frames from the cartridges, taken from [RetroVerse 2600](https://2600.retroverse.studio/). The world pictures are the Cartridge Worlds paintings, made with an open image model, as that project's [`AI-USE.md`](https://github.com/retroverse-studios/cartridge-worlds/blob/main/AI-USE.md) says. The Workshop's pictures are screens and trailer pictures from its own projects. The Classics and the Machine have no pictures: no box art, labels or screens of other people's games are used.

There is no cover art yet.

## What Michael did

Michael Borck had the idea of a song for each game, with its lyrics, gathered into an album, and then of the other albums: the worlds, the classics from his book, and the console itself. He asked for songs for the tools and rooms made beside the games. He chose the music model and decided that the songs are for listening, separate from the sound in the cartridges, and that they are free. He asked for the Through the Atari versions after hearing Song to Atari play a recording. He directs the work, and a song is released only when he has listened to it and approved it.

## What AI did not make

The Python language and the open-source libraries the tools use were written by people. The games' own pages credit the earlier games and tools they learn from. The carol *Deck the Hall* is traditional, with English words from the 1860s. The classic cartridges the songs are about were made by their designers and belong to their owners, who have no part in these songs; the songs sing about the cartridges, not as their characters, and use none of their music or art. The facts about the console come from the people who documented it, among them the Stella Programmer's Guide and Kevin Horton's notes on bank switching.

## How the work is checked

- Michael Borck picks each song by listening to its takes. Each song so far had three, and he chose one.
- A program transcribes each take and compares it with the lyrics, to find lines that were sung wrongly. It can mishear, so it only says where to listen.
- The Through the Atari versions are made from the approved songs by a program, all with the same settings. The program can check that every song has an up-to-date one (`node tools/to_atari.mjs --check`).
- I check the work by listening to it. I do not review the code line by line.

Mistakes may remain. If you find one, please [open an issue](https://github.com/retroverse-studios/third-voice/issues) or send a pull request.

## The project history

Commits made with a model's help carry a co-author line.
