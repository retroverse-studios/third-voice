# Journal

Raw notes for a later account of how this was made.

## 2026-12-17: the idea, and four lyrics

**What Michael asked.** A downloadable song for each Atari game, with lyrics, in a style that suits the game, made with his own tool Canturía and the YuE2 model. The songs go on each game's landing page. Then an album of some kind, as a project of its own: volumes, a playlist, or one searchable page? Should it link to the songs or keep copies, so that it has the history? Is cover art fun, or going too far?

**What came back.** Keep the masters and every released version here and copy the current one to the game's page. One searchable page, grouped into volumes, with a painted cover for each volume. Skip Title Cart and the Combat and Berzerk hacks, which leaves 35 songs. Start with four games.

**What he decided.**

- For fun and free: no Spotify and no paid bundles. That allows YuE2, whose weights are for non-commercial use.
- Music to listen to, not music for the cartridges. Using a game's own music as a starting point was raised and left out of the first pass.
- The name Third Voice, from the 2600's two sound channels. *B-Sides* was the other suggestion.

**What changed on the way.**

- The first plan had three takes of every song. He asked why. Takes differ in tune and voice, so it is a choice by ear, but three before he has seen the words is waste. Now it is one take each, and more only for a song that needs them.
- The Canturía installed on his machine was 0.3.0, too old to have YuE2. It is now 0.5.0.
- The model opened Canturía's web page to see which engines the server had. He asked why, when there is a command line. The command line is used for the songs.
- A line in the Last Spur lyrics called Silas Mercer a dead man. The game only says he is missing, so it became "the surveyor's charts".

**Where the first four lyrics come from.**

| Song | Source |
| --- | --- |
| Pole Ten (Last Spur) | Clara Vance's ledger: a dead telegraph line that clicks |
| Going Down at First Light (Wake Diver) | Calder's chart: one verse for each wreck, and her rule for it |
| Count Them Up (County Seat) | The box comic, *The Count* |
| Give Them a Reason (Lot & Block) | The rule that people build if the town gives them a reason |

**The first takes.** Three of each song, after he said he was happy to pick one of three. Each ran through to its end. The word check, with a transcriber that also mishears singing:

| Song | Take 1 | Take 2 | Take 3 |
| --- | --- | --- | --- |
| Pole Ten | 3:38, 89% | 3:30, 96% | 3:27, 94% |
| Going Down at First Light | 2:38, 84% | 3:11, 88% | 3:00, 63% |
| Count Them Up | 2:08, 98% | 2:10, 91% | 2:36, 94% |
| Give Them a Reason | 3:22, 92% | 3:50, 97% | 3:18, 95% |

"A light that stays on" was heard as "a life" in all three takes of Give Them a Reason, and "Haul away down" was never heard cleanly in the shanty. Those may be lines to rewrite.

## 2026-12-18: the picks

He listened to all twelve on the local page and picked take 2 of Pole Ten, Going Down at First Light and Count Them Up, and take 1 of Give Them a Reason. These are version 1 of each, in `songs/`, with the title, album, licence and lyrics written into the MP3.

**A making-of.** He asked for the process to be written down: the software, how the lyrics were made, the takes. `MAKING-OF.md` is the account for readers and grows with each song; this journal stays as the raw notes. Each game's page is to get one line that links to it. The music model is described there without its name, by the rule in the studio's CLAUDE.md.

**Published.** He asked for the project on GitHub, public, with the songs on the game pages and a landing page at third-voice.retroverse.studio (he had already pointed the name at GitHub). The album page is one page, built from `songs.json`: a section per volume, a frame from each game beside its song, a button that plays them all in order, and the 31 songs still to come. Each game's page got a "The song" section before its "How it is made" part, written in that page's own style, and its `AI-USE.md` a short section on the song. The pages were checked from screenshots at desktop and phone widths; the phone layout first ran off the right edge and was fixed.

**A button at the top.** He asked whether each game page should have a call to action for the song, as it does for play, the manual and the ROM, since the pages are long. Each page now has a "Listen to the song" button with the others that jumps to the song section. Lot & Block's opening has no buttons, so it got this one alone.

**The rest of the songs.** He asked for the next batch, or all of them if the process is sound, while he was out. The lyrics for the other 31 were drafted in four groups (Vol. 1, Vol. 2, Vol. 3 with the three unfinished games, and the Deep Six as a song cycle), each from the same brief: the game's own documents only, no spoilers, no invented facts, short singable lines, and words that are not easily misheard. Each lyric is reviewed before it is sung.

**Reviewing the 31 lyrics.** Each group came back with its doubts listed. What was changed before singing:

- Stake & Claim: the bridge was a list of prices, hard to sing. It became the game's one-action-a-turn rule. A first rewrite listed looking as an action, but the song says looking is free, so "look" came out.
- Stella's Evolution, game 2: the bridge and the title ("The Hour Before Dawn") gave away the sky's meaning, which is only in a draft for the manual, not in the manual. The bridge became the three-way switch between Stella, Alex and Marcus, and the title "Not Every Climb", a line the manual does print.
- Hands-on Algorithms: the chorus said the 37% rule always finds the best. It finds it about 37 times in a hundred; corrected.
- Hands-on Security: the bridge crammed three rooms' figures into six lines and lost their sense. Cut to the cipher's two lines. A line about slow hashing was reworded.

Kept as the writers chose: the Keepers six share a chorus about the keeper's clothes (brown cap, white shirt, blue trousers: in the series notes), each ending on that game's goal date. The Deep Six are one cycle, each song ending where the next begins. The three unfinished games' songs keep to what their pages already say, and may need redoing as those games are built.

**The singing stopped.** All three runs failed from the first take: the music server could not load its model after an update overnight. No takes were made, and nothing public changed. `sing.py` now stops after three failures in a row. Michael is fixing the server.

**Documents on the site.** The making-of, this journal and the AI statement are now pages of third-voice.retroverse.studio, made from the markdown with the landing kit, in the album's look. The album page's styles moved to `site/style.css` so all the pages share them. The song sections on the game pages now link to the making-of page, not to the markdown on GitHub.

**Lyrics pages.** On a game whose site uses the landing kit, `to_game.py` writes `LYRICS.md` in the game's repository (the title, the game, then each part under a label), adds it to the kit's list and builds `lyrics.html`. Only Last Spur uses the kit so far, so it has the first lyrics page. The other three keep the plain text file until their sites move to the kit.

**The other 93 takes.** Once the server was fixed, all 31 songs were sung three times in one run, one take of each song per round: about seven hours. One take failed when the server dropped off the network for a moment, and was sung again at the end. The word check heard 74% to 98% of the words; the best take of every song but one scored 88% or more. The lowest, *Keepers Junction*, loses most of its score on a short repeated line, "Turn her round", which the transcriber misses in every take. *B3/S23*'s "B three, S twenty-three" is heard as letters and numbers in all three. Two takes stand out as garbled by the check (*Phosphor Deep* take 3 at 52%, *Cloudbase* take 1 at 63%), as *Wake Diver*'s take 3 was. The takes wait on the listening page for Michael to pick.

## 2026-12-19: All 31 picked

Michael picked a take for each of the 31 new songs on the listening page, with the words beside each take, and none was marked "none of these". His pick file is kept in `picks/`. `tools/pick.py` made each one a master in `songs/<slug>/`, version 1. With the first four, every RetroVerse game now has its song. They still have to go on their game pages and the album page.

## 2026-12-19: All 35 out

With Michael's go-ahead, the 31 new songs went public. `tools/to_game.py` learnt the other game pages: where each one's song section goes, how its headings and buttons are written, and that some pages hold several songs (Dot & Dash and Stella's Evolution have two each, in `song/<slug>/` folders). Each song went onto its game's page with a player, the download, the words and a "Listen" button near the top, and each repo's `AI-USE.md` got a note on its song or songs. The Keepers and Deep Six songs went on each game's own page. Twenty-Seven Fields, built with the landing kit, got a lyrics page; its kit check passed. Long Haul had another session's work in progress, so only the song's own changes were committed there. Stella's Evolution has no `AI-USE.md`, so its note could not be added.

The song sections were checked in screenshots on eight of the pages, in each of their layouts, before they were pushed. The album page now lists all 35, with pictures from the RetroVerse 2600 hub where it had one.

## 2026-12-19: Four albums

Michael's call: Third Voice is the third voice for any cartridge, not only his own games, so it holds every song. The site now has a front page and a page for each album: RetroVerse Games (35), Cartridge Worlds (12), The Machine (6), and Cartridge Classics, which is still being sung. The worlds and machine songs moved here from the Cartridge Classics workshop with a new tool, `tools/import_songs.py`, which also sets each MP3's album tag to "Third Voice: <album>". Each Cartridge World's page got a song section and a "Listen to the song" button, playing the MP3 from this site (`tools/to_world.py` writes the song into the world's file), and the worlds hub got a "Listen to the world songs" button. An old link to a song on the front page, such as `/#last-spur`, is sent on to the song's album page.


## 2026-12-20: The classics, and lyrics in markdown

The last 16 classics were sung, three takes each, after a network drop stopped the first run partway. The word check scored two takes of H.E.R.O.'s song at 0%: the transcriber had stuck on the long instrumental opening, and both were sung in full. `check_words.py` was changed so it no longer carries text from one stretch to the next, and the two scored 96% and 94%. Michael picked one take of each, and all 20 came here with `tools/import_songs.py classics`. Before they went public, each riddle song's description, tags and lyrics were checked for its cartridge's name. With that, all four albums are out: 73 songs.

Michael asked for every song's lyrics in markdown, since the landing kit makes a page in each site's own look from markdown. `tools/lyrics.py` writes `lyrics/<slug>.md` for every song, and the kit makes each one a lyrics page here, which the album pages and the Cartridge World pages now link instead of the plain text file. Each game's repository now has the same markdown as `LYRICS.md` (one file with all its songs where it has several), and the 30 game pages that are not yet built with the kit link the song's lyrics page here instead of a plain text file. The five built with the kit already had their own lyrics page.

## 2026-12-20: Seasons, and Christmas

With Switchbox Radio in mind, Michael asked for seasonal songs held back for their season. A fifth album, Seasons: each song has a season, and the radio plays it only then. Five Christmas songs were written and sung in the workshop the same day, three takes each, and he picked one of each: The Box Under the Tree, Channel Three, One More Game, Deck the Den and It Still Works. Deck the Den puts new words to the public-domain carol Deck the Hall. Canturía cannot give the model a tune, so the song keeps the carol's rhythm and its "fa la la" but not its melody; Michael is testing whether the music server can follow a given tune. Ideas for other seasons are in the workshop's brief: the 2600's 50th birthday in September 2027, Easter eggs at Easter, Halloween, New Year and more. The album pages' nav was tightened to fit five albums.

## 2026-12-22: Through the Atari

Song to Atari, a sister project, learnt to play a recording the way the console can: 16 levels of volume, about 7,850 a second. Michael liked the sound, and saw what it could add here and on Switchbox Radio. He considered three kinds of sound: the song as it was made, the song through the Atari, and the notes on the Two Voices cartridges. He ruled out turning these songs into Two Voices tunes. Two Voices works because people already know its songs, and these are new.

`tools/to_atari.mjs` makes the new version of every released song with Song to Atari's own code, so both sound the same. All 78 came to 121 MB, as mono MP3s at 64 kbps and as loud as the originals. They have a folder of their own, `atari/`, because several tools take the first MP3 they find in a song's folder. Each song page has a switch between the two that carries on from the same moment, and each album has one for all its songs. `atari/atari.json` lists them, and the radio reads it.

The model chose the name "Through the Atari" and the "Band" settings, for Michael to confirm by ear. The page says how the versions are made and that no cartridge holds them.

## 2026-12-24: Nine more, and a sixth album

Michael asked for the projects that had no song yet to get one, made the same way: three takes each, and he picks. Four were newer cartridges, NUMERON, ASTRON, Mawkin and Pick & Mix, and they join RetroVerse Games, now 39 songs. The other five are not games: Switchbox, The All-Day Picture House, Picture Cart, Song to Atari and Cartwright. They start a sixth album, The Workshop.

The words were written in the Cartridge Classics workshop from each project's README and manual, and a few lines were corrected against them before anything was sung. Michael picked one take of each. `tools/import_songs.py` learnt the two sets, and `tools/to_game.py` learnt the nine pages. Some of those are tools whose page is built from another file, so the song section goes into the source, not the built page.

## 2026-12-25: A song for ARCANON

Michael had just added ARCANON, a tarot toy, and asked for a song and a place for it on the game's page. The words use the cartridge's own readings: "Leap, but look first. Take the dog" is what the Fool suggests, and the lion, the Hanged Man, the Tower and the Moon's coat on a chair are in it too. The model called it *Take the Dog*, which Michael found confusing, so it became *Leap, but Look First*. He picked the third of three takes. RetroVerse Games is now 40 songs.

## 2026-12-31: Nine more games

Michael asked for songs for the games added since ARCANON, and for Sparrow, his mahjong game in development. Nine were written in the workshop: Points & Crossings (with its new Mountains), HEXON, ESPERON, SABLON, BIORON, RUNON, Collateral, Cut & Fill and Sparrow 2600. He read the lyrics and said "all seem fine", then picked one of three takes of each by ear. The music server timed out twice while RUNON was being sung, and the takes were sung again. RetroVerse Games is now 49 songs, and Third Voice 97.

## 2027-01-02: BESTION and Last Lamp Down

Michael asked for songs for two new games, BESTION and Last Lamp Down, for the radio. The words were written in the workshop from each game's manual, readings and folklore. The first try at singing them timed out: the music server was busy with a trailer, and Michael asked to hold off until it was free. Then three takes of each were sung, and he picked take 3 of both by ear. RetroVerse Games is now 51 songs, and Third Voice 99.
