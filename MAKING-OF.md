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

## The other 31 songs

The other 31 were made the same way, all at once. Their words were drafted from each game's own documents, and their style lines chosen to keep the album varied. Each song got three takes, and I picked every one on a listening page that shows each take's length and word-check score beside the words, then saves the picks as a file for [`tools/pick.py`](tools/pick.py). None was sent back to be sung again.

| Game | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| Dot & Dash | Mind the Dots | 1980s new wave | Take 3 | 2:28, 94% | 89–94% |
| Dot & Dash: The Open World | Hale Watches | 1970s cop-show funk | Take 3 | 2:55, 90% | 89–90% |
| Phosphor Deep | Nothing Moves Until You Do | dark minimal synth | Take 3 | 4:29, 52% | 52–89% |
| Please Go On | Only One Word | film-noir jazz ballad | Take 1 | 3:26, 97% | 94–97% |
| Many Worlds | Nothing Comes Free | chamber pop | Take 2 | 2:28, 97% | 96–97% |
| Stella Was Alone | There Had to Be More | dream pop | Take 3 | 3:12, 77% | 77–94% |
| Stella Was Together | Not Every Climb | electropop | Take 1 | 3:26, 96% | 96–97% |
| Spell Caster | Frost for the Ember | power metal | Take 3 | 3:40, 89% | 89–93% |
| Stake & Claim | Stake Beside Stake | Celtic folk rock | Take 3 | 3:15, 96% | 84–97% |
| Keepers: Arcade | Three on a Saturday | early-1980s synth rock | Take 3 | 2:52, 89% | 89–90% |
| Keepers: Junction | Turn Her Round | railroad work song | Take 3 | 3:16, 74% | 74–81% |
| Keepers: Paddock | Feed 'Em and Fence 'Em | 1920s hot jazz | Take 2 | 2:04, 84% | 84–88% |
| Keepers: Roadside | Four Seconds | 1950s doo-wop rock and roll | Take 3 | 2:31, 86% | 86–90% |
| Keepers: Island | Shore to Shore | island folk | Take 1 | 2:57, 90% | 82–90% |
| Keepers: Airfield | Keep the Grass Down | 1940s swing | Take 2 | 2:26, 92% | 90–92% |
| Still Life | Hold Still | chiptune synth-pop | Take 3 | 2:30, 95% | 94–95% |
| B3/S23 | Two of Them Mine | electro-punk duet | Take 3 | 2:23, 92% | 84–92% |
| Agar | Born by the Lamp | acoustic folk | Take 3 | 3:16, 96% | 96–97% |
| Hands-on AI Lab | One Bead Less | 1980s synth-pop | Take 3 | 3:38, 94% | 91–94% |
| Hands-on Security Lab | Make Them Slow | dark industrial electro | Take 3 | 2:23, 97% | 96–97% |
| Hands-on Algorithms Lab | The Next One Better | bossa nova lounge | Take 1 | 2:50, 90% | 83–90% |
| Hands-on CA Lab | The Only Way to Know | math rock | Take 3 | 3:58, 91% | 91–93% |
| Soundings | Listen to the Hull | cinematic folk ballad | Take 3 | 3:23, 94% | 91–96% |
| Downclimb | One for Home | folk-rock | Take 2 | 3:37, 92% | 90–93% |
| Undercut | Dig On Down | dark folk-rock | Take 1 | 3:29, 92% | 85–92% |
| Piton | Grey Rock Will Hold | cinematic folk waltz | Take 2 | 3:10, 92% | 92–93% |
| Rail Ghost | Keep It Lit | driving folk-rock | Take 3 | 3:30, 92% | 87–92% |
| Cloudbase | Above the Cloud | cinematic folk-rock | Take 2 | 3:13, 94% | 63–94% |
| Long Haul | As Old as the Trip | cosmic country | Take 3 | 3:18, 92% | 89–94% |
| Twenty-Seven Fields | When the Bell Rings | martial rock march | Take 3 | 3:11, 89% | 89–96% |
| Mind the Walls | Every Room I Leave | post-punk | Take 1 | 3:29, 92% | 92–98% |

Some things the check found:

- The best take of every song but one had at least 88% of its words heard. Keepers: Junction's takes were heard at 74 to 81%, mostly on its call "Turn her round".
- "B three, S twenty-three", the name of the Life rule in the B3/S23 song, was never transcribed as written.
- Two takes clearly lost their words: the third of Phosphor Deep (52%) and the first of Cloudbase (63%). Neither was chosen.
- The singing stopped partway once, when an update on the music server broke it. `sing.py` now stops after three failures in a row instead of failing every song.

## The Cartridge Worlds and the Machine

These songs are not about RetroVerse Studios' own games, so they were written in a separate workshop, Cartridge Classics, with the same tools, and brought here when they were picked (`tools/import_songs.py`). Each Cartridge World's song keeps to what the world's own page says, and names none of its carts, makers or characters. The Machine's songs were checked, fact by fact, against the book *Design the Game, Direct the AI*, the Stella Programmer's Guide, Kevin Horton's notes on bank switching and encyclopedia articles on the 2600 and its chip. A fact the sources disagreed on, such as the console's launch price, was left out.

Each song had three takes, and I picked one of each on the same kind of listening page.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| The Ark Cycle | Sail On, Little Ark | space rock sea shanty | Take 1 | 2:51, 93% | 93–96% |
| The Cartridge Games | A Nation of One | stadium pop anthem | Take 1 | 2:57, 90% | 90–92% |
| The Chalice Kingdom | What Became of the Chalice | folk ballad | Take 2 | 3:47, 92% | 92–95% |
| The Last Range | The Silver Watch | cowboy ballad | Take 1 | 3:13, 97% | 92–97% |
| Lights Out | One Small Light | dark synth ballad | Take 3 | 3:46, 99% | 97–99% |
| The Long War | Nobody Remembers | solemn marching folk | Take 2 | 3:14, 84% | 84–98% |
| One Bad Day | Stop the Presses | ska | Take 3 | 2:44, 92% | 87–92% |
| One Driver | Number Nine | heartland rock road song | Take 3 | 3:48, 92% | 91–94% |
| One Year | The Almanac | gentle folk | Take 3 | 3:27, 98% | 94–98% |
| The Other Expeditions | Leave a Rope | adventure folk rock | Take 2 | 3:27, 97% | 92–97% |
| The Space Age | Flight One-Oh-One | 1960s space-age pop | Take 3 | 3:37, 84% | 82–88% |
| The Resort | A Week at Halcyon Key | lounge pop | Take 3 | 3:51, 89% | 52–89% |

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| The console | Six Switches | late-1970s funk pop | Take 2 | 3:26, 86% | 86–90% |
| The 6507 | The Cheaper Chip | blues shuffle | Take 3 | 4:26, 93% | 91–93% |
| Racing the beam | Racing the Beam | driving synth-pop | Take 1 | 3:32, 89% | 89–95% |
| 128 bytes of RAM | A Hundred and Twenty-Eight | quiet piano ballad | Take 2 | 3:18, 83% | 83–96% |
| Bank switching | Swap the Banks | comic patter song | Take 1 | 2:29, 89% | 89–90% |
| Design the Game, Direct the AI | Keep the Thinking | bright indie rock | Take 3 | 2:47, 92% | 90–92% |

One take was clearly lost: the second of A Week at Halcyon Key, heard at 52%. "One-oh-one" in Flight One-Oh-One was rarely transcribed as sung, which is why that song scored lower.

## The Cartridge Classics

Twenty tributes to classic 2600 cartridges, written in the same workshop from the book *Design the Game, Direct the AI* and published histories, with each fact checked. The songs sing about the cartridges and the stories around them, not as their characters, and use none of their music. Five are riddles: the song never names its cartridge, and the album page keeps the answer folded away.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| A riddle | A Name in the Wall | baroque pop | Take 2 | 3:14, 93% | 93–96% |
| Combat | One More Round | garage rock | Take 2 | 2:40, 91% | 90–91% |
| Pitfall! | Twenty Minutes | jungle surf rock | Take 3 | 3:38, 87% | 79–87% |
| Enduro | Pass Them by Morning | night-drive synthwave | Take 1 | 3:51, 90% | 85–90% |
| Berzerk | Through the Walls | new wave | Take 3 | 3:46, 93% | 93–96% |
| River Raid | Fly Up the River | 1980s arena rock | Take 3 | 4:03, 89% | 87–93% |
| A riddle | Eight Million | bittersweet bubblegum pop | Take 1 | 2:35, 90% | 87–90% |
| Warlords | Four Castles | galloping hard rock | Take 2 | 3:16, 95% | 94–95% |
| Superman | The City in Any Order | bright 1970s power pop | Take 1 | 3:15, 93% | 93–96% |
| Raiders of the Lost Ark | Two Joysticks | desert blues rock | Take 3 | 4:29, 92% | 92–95% |
| A riddle | The Sword Nobody Won | epic prog rock ballad | Take 2 | 4:39, 96% | 87–96% |
| A riddle | Spelled Backwards | glitchy synth funk | Take 1 | 2:20, 88% | 88–92% |
| Haunted House | Nine Lives and a Box of Matches | gothic cabaret | Take 3 | 2:19, 98% | 97–98% |
| A riddle | What the Desert Kept | desert country ballad | Take 3 | 4:18, 96% | 91–96% |
| Space Invaders | The One That Sold the Box | new wave march | Take 1 | 3:08, 93% | 76–93% |
| Kaboom! | Catch | frantic rockabilly | Take 1 | 3:21, 95% | 87–98% |
| Breakout | Two Walls | power pop | Take 1 | 2:47, 98% | 93–98% |
| Montezuma's Revenge | Keys and Doors | big band swing | Take 2 | 3:27, 95% | 92–98% |
| Video Chess | Ten Hours to Think | cool jazz ballad | Take 3 | 3:37, 95% | 93–95% |
| H.E.R.O. | Power Running Down | 1980s action synth rock | Take 2 | 5:14, 94% | 94–96% |

The word check first scored two takes of Power Running Down at 0%. Both were sung in full: the transcriber had stuck on a long instrumental opening and written "music" over and over. `check_words.py` now transcribes each stretch on its own, and the two takes scored 96% and 94%. The lowest take kept was 87%; the lowest heard was the second take of The One That Sold the Box, at 76%.

## Seasons: Christmas

Five Christmas songs, written in the workshop on 20 December 2026 for Switchbox Radio to play in December: the box under the tree, setting it up on channel three, playing on Christmas night, a carol, and the old console still working decades later. Their facts are what came in the box: the wood-grain console, two joysticks, a pair of paddles and Combat, with its 27 games. *Deck the Den* puts new words to *Deck the Hall*, a carol in the public domain. The music model makes its own tune from the words, so it keeps the carol's rhythm and its "fa la la", not its melody.

| Song | Style | Chosen take | Word check, all three takes |
| --- | --- | --- | --- |
| The Box Under the Tree | 1970s Christmas soft rock | Take 3, 2:24, 94% | 91–94% |
| Channel Three | Motown Christmas soul | Take 1, 2:36, 79% | 79–88% |
| One More Game | late-1970s Christmas power pop | Take 1, 2:49, 96% | 94–96% |
| Deck the Den | rousing Christmas carol | Take 2, 2:34, 78% | 71–81% |
| It Still Works | nostalgic acoustic Christmas ballad | Take 3, 3:00, 94% | 92–97% |

The "fa la la"s pull Deck the Den's scores down: the transcriber writes them as it hears them. The chosen take sings all three verses.

## The Workshop, and four newer games

Nine songs from 24 December 2026, written in the workshop. Four are for cartridges that came out after the first album, and joined RetroVerse Games. Five are for the things made beside the games, and began a sixth album, The Workshop. Their words come from each project's own README and manual.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| NUMERON | Drop a Coin | fairground waltz | Take 1 | 2:49, 93% | 93–98% |
| ASTRON | Two on One Wheel | dreamy seventies soul | Take 3 | 4:26, 92% | 92–97% |
| Mawkin | While I Can See You | dark lullaby | Take 1 | 3:55, 95% | 93–95% |
| Pick & Mix | What's in the Bag? | party ska-pop | Take 3 | 2:31, 93% | 92–94% |
| Switchbox | One at a Time | warm seventies soft rock | Take 1 | 4:22, 98% | 97–98% |
| The All-Day Picture House | The Same Moment | silent-film ragtime | Take 3 | 2:55, 95% | 90–95% |
| Picture Cart | Cart of Memories | tender piano ballad | Take 1 | 3:48, 95% | 92–95% |
| Song to Atari | Hum It to Me | playful electro-pop | Take 1 | 3:04, 96% | 90–96% |
| Cartwright | When This, Then That | upbeat workshop folk-pop | Take 2 | 3:02, 93% | 92–93% |

Two things the check missed in every take: the "la la la" lines of Hum It to Me, which are not words, and the last "Press on play" of When This, Then That.

## ARCANON

One song from 25 December 2026, for the third cartridge of the set that NUMERON and ASTRON began. Its words come from the cartridge's own card readings.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| ARCANON | Leap, but Look First | hot-club gypsy swing | Take 3 | 3:44, 95% | 93–95% |

The first title was Take the Dog, from the same reading of the Fool's card. Michael found it confusing, so the song took the first line of its chorus instead. The words did not change.

## Nine more games

Nine songs from 31 December 2026: Points & Crossings, the rest of the Fortune Machines (HEXON, ESPERON, SABLON, BIORON and RUNON), Collateral, Cut & Fill, and Sparrow 2600, a mahjong cartridge still being built. Each one's words come from its game's own README, manual, guide or spec, and Michael read them all before they were sung. The Fortune Machine songs keep ARCANON's line: the coins, cards, sand and stones do not know your question. Sparrow's keeps to mahjong and the two ways its plan says it will be played.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| Points & Crossings | Which Track? | Eurobeat | Take 2 | 4:21, 88% | 88–91% |
| HEXON | Three Coins, Six Times | 1950s doo-wop | Take 3 | 3:23, 96% | 93–96% |
| ESPERON | Thirty-Six Cards and Two Dice | French cafe chanson | Take 2 | 4:13, 93% | 93–96% |
| SABLON | Marks in the Sand | bossa nova | Take 3 | 3:49, 78% | 78–94% |
| BIORON | Your Ups and Downs | four-on-the-floor disco | Take 1 | 4:15, 93% | 88–93% |
| RUNON | Three Stones from the Bag | fireside chamber folk | Take 3 | 3:46, 94% | 85–94% |
| Collateral | The Bank Holds the Ship | calypso | Take 3 | 3:19, 89% | 87–94% |
| Cut & Fill | Dig at Low Tide | skiffle | Take 3 | 3:12, 87% | 59–88% |
| Sparrow 2600 | Pull Up a Chair | jazz waltz | Take 1 | 3:40, 96% | 96% |

## Two more, in the new year

Two songs from 2 January 2027, for BESTION, the ninth Fortune Machine (a Chinese horoscope), and Last Lamp Down, where Wren Tallow goes down a shaft to light five furnaces with a lamp that burns her money. BESTION's keeps the Fortune Machines' line: it's just for fun, and the wheel knows your year, not your future. Last Lamp Down's bridge is the Lamplighters' Round, from the game's own book of folklore.

| For | Song | Style | Chosen | Chosen take | Word check, all three takes |
| --- | --- | --- | --- | --- | --- |
| BESTION | Which Animal Are You? | New Orleans second-line brass | Take 3 | 3:33, 93% | 65–93% |
| Last Lamp Down | Mind Your Light | high lonesome bluegrass | Take 3 | 3:32, 92% | 84–92% |

## Lyrics pages

Each song's lyrics are also written as markdown (`tools/lyrics.py`), and the [landing kit](https://github.com/retroverse-studios/landing-kit) turns each one into a page of this site, with the parts labelled and a riddle's answer folded away. The game repositories get the same markdown as `LYRICS.md`, so each game's site can show its lyrics in its own look.

## Through the Atari

An Atari 2600 can play a recording by setting its volume to one of 16 levels, about 7,850 times a second. [Film to Atari](https://film-to-atari.retroverse.studio/) does it on a cartridge for its films, and [Song to Atari](https://song-to-atari.retroverse.studio/) does it in a web page for any recording. `tools/to_atari.mjs` puts every released song through Song to Atari's code. It uses that page's "Band" version, which keeps the most bass and holds the loud parts down.

They are made with a model of the console's sound chip and were not recorded from a console. No song is on a cartridge: at one byte a sample, a song of three and a half minutes needs about 1.6 MB.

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
node tools/to_atari.mjs                # its Through the Atari version
python3 tools/site.py                  # the site
```

Canturía reads its server from `~/.canturia.yaml`. A music model gives a different take on a different server or a later version, even from the same seed.
