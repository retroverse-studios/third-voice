"""Write the site from songs.json and songs/: index.html, the front page, and
one page for each album (games.html, worlds.html, classics.html,
machine.html, seasons.html, workshop.html). An album appears once it has a released song.

Songs at the "on game page" or "in album" stage are listed with a player;
the rest are listed as still to come. Also writes site/style.css, which the
document pages share (pages/template.html; build them with
node ../landing-kit/pages.mjs), and copies songs/ and atari/ into site/ to look
at the site locally. A song listed in atari/atari.json (tools/to_atari.mjs) gets
a switch between the original and its "Through the Atari" version.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/retroverse-studios/third-voice"
VOLUMES = {"Adventures and Arcade": "Vol. 1", "Towns and Keepers": "Vol. 2", "Life and Labs": "Vol. 3"}
LIVE = {"on game page", "in album"}
CSS = """:root { --bg:#0b0b0e; --surface:#18181f; --text:#ecebe4; --muted:#a3a2ac; --line:#2b2b36;
  --yellow:#fcfc54; --blue:#75b5ef; --orange:#f0a040; --green:#6ccf6c;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
  --display:"Avenir Next Condensed","Futura Condensed ExtraBold","Arial Narrow","Roboto Condensed",Impact,sans-serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--text); font:17px/1.6 var(--sans); }
a { color:var(--blue); } a:hover { color:var(--yellow); }
.wrap { max-width:1000px; margin:0 auto; padding:0 24px; }
.stripe { height:6px; background:linear-gradient(90deg,var(--blue) 0 33%,var(--green) 33% 66%,var(--yellow) 66%); }
nav { border-bottom:1px solid var(--line); }
nav .wrap { display:flex; justify-content:space-between; align-items:center; gap:16px; flex-wrap:wrap; min-height:56px; }
.mark { font:700 18px var(--mono); color:var(--yellow); text-decoration:none; }
nav .links a { color:var(--muted); text-decoration:none; margin-left:16px; font-size:14.5px; }
nav .links a:hover { color:var(--text); }
header { padding:56px 0 40px; border-bottom:1px solid var(--line); }
h1 { font:800 clamp(3rem,9vw,5.5rem)/0.95 var(--display); margin:0 0 18px; letter-spacing:.01em; }
.bars { display:inline-flex; gap:8px; align-items:flex-end; height:.8em; margin-left:.2em; }
.bars i { display:block; width:.22em; }
.lede { font-size:1.25rem; max-width:40rem; color:var(--text); margin:0 0 12px; }
.sub { color:var(--muted); max-width:40rem; margin:0 0 24px; }
.btn { display:inline-block; font:700 1rem/1 var(--sans); padding:.75rem 1.2rem; border:2px solid var(--yellow);
  background:var(--yellow); color:#141400; border-radius:4px; cursor:pointer; text-decoration:none; }
.btn:hover { background:transparent; color:var(--yellow); }
h2 { font:800 2rem/1.1 var(--display); margin:48px 0 8px; }
.song { display:grid; grid-template-columns:minmax(0,300px) 1fr; gap:28px; padding:28px 0; border-bottom:1px solid var(--line); }
.song img { width:100%; height:auto; display:block; border:1px solid var(--line); image-rendering:pixelated; }
.song h3 { font:800 1.7rem/1.1 var(--display); margin:0 0 4px; }
.song p { margin:0 0 10px; }
.num { font:700 .9rem var(--mono); color:var(--yellow); margin:0 0 4px !important; }
.game, .links { color:var(--muted); font-size:.95rem; }
audio { width:100%; max-width:34rem; display:block; margin:12px 0; }
.take { display:inline-flex; border:2px solid var(--line); border-radius:4px; overflow:hidden; margin:4px 0 0; vertical-align:middle; }
.take button { font:700 .9rem/1 var(--sans); padding:0 .9rem; min-height:44px; border:0; background:none; color:var(--muted); cursor:pointer; }
.take button:hover { color:var(--text); } .take button:focus-visible { outline:3px solid var(--blue); outline-offset:-3px; }
.take button[aria-pressed=true] { background:var(--orange); color:#1a1000; }
.controls { display:flex; flex-wrap:wrap; gap:12px 20px; align-items:center; }
.playing h3 { color:var(--yellow); }
summary { cursor:pointer; color:var(--muted); }
.words { white-space:pre-line; margin-top:10px !important; }
.prose { max-width:44rem; }
footer { border-top:1px solid var(--line); margin-top:56px; padding:28px 0 48px; color:var(--muted); font-size:.95rem; }
.song.nopic { grid-template-columns:minmax(0,1fr); }
.carts { color:var(--muted); font-size:.9rem; }
.riddle summary { color:var(--yellow); }
.nav-albums a[aria-current] { color:var(--yellow); }
.albums { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr)); gap:28px; padding:40px 0 8px; }
.album { background:var(--surface); border:1px solid var(--line); border-radius:6px; overflow:hidden; display:flex; flex-direction:column; }
.album .pic { aspect-ratio:16/9; background:#000; display:flex; align-items:flex-end; justify-content:center; gap:10%; overflow:hidden; }
.album .pic img { width:100%; height:100%; object-fit:cover; display:block; image-rendering:auto; }
.album .pic i { display:block; width:14%; }
.album .pic.bars-pic { padding:14% 0 0; }
.album .in { padding:20px 22px 24px; display:flex; flex-direction:column; gap:10px; flex:1; }
.album h2 { margin:0; }
.album p { margin:0; }
.album .count { font:700 .9rem var(--mono); color:var(--yellow); }
.album .btn { align-self:flex-start; margin-top:auto; }
.soon { color:var(--muted); }
@media (max-width:640px) { .song { grid-template-columns:minmax(0,1fr); gap:14px; } nav .links { display:flex; flex-wrap:wrap; gap:4px 16px; } nav .links a { margin:0; } }

/* Document pages, made from the markdown by ../landing-kit/pages.mjs */
.doc-head { padding:44px 0 28px; border-bottom:1px solid var(--line); }
.doc-head .over { font:700 .85rem var(--mono); color:var(--yellow); margin:0 0 8px; letter-spacing:.04em; }
.doc-head h1 { font-size:clamp(2.4rem,7vw,4rem); margin:0; }
.doc-wrap { padding-top:28px; }
.doc-wrap.has-toc { display:grid; grid-template-columns:minmax(0,220px) minmax(0,1fr); gap:40px; }
.toc { position:sticky; top:16px; align-self:start; font-size:.92rem; }
.toc ol { list-style:none; margin:0; padding:0; border-left:3px solid var(--line); }
.toc li { margin:0 0 6px; padding-left:12px; }
.toc li.l3 { padding-left:24px; font-size:.88rem; }
.toc a { color:var(--muted); text-decoration:none; } .toc a:hover { color:var(--yellow); }
.doc { max-width:44rem; min-width:0; }
.doc h2 { font-size:1.8rem; margin:40px 0 10px; } .doc h2:first-child { margin-top:0; }
.doc h3 { font:800 1.35rem/1.2 var(--display); margin:28px 0 8px; }
.doc code { font:.9em var(--mono); background:var(--surface); padding:.1em .3em; border-radius:3px; }
.doc pre { background:var(--surface); border:1px solid var(--line); padding:14px; overflow-x:auto; }
.doc pre code { background:none; padding:0; }
.doc table { border-collapse:collapse; display:block; overflow-x:auto; margin:16px 0; font-size:.95rem; }
.doc th, .doc td { border:1px solid var(--line); padding:6px 10px; text-align:left; vertical-align:top; }
.doc th { background:var(--surface); }
.doc li { margin:0 0 6px; }
.doc blockquote { margin:16px 0; padding:4px 16px; border-left:3px solid var(--yellow); color:var(--muted); }
.pdf { display:inline-block; margin-top:16px; }
@media (max-width:760px) { .doc-wrap.has-toc { display:block; } .toc { position:static; margin-bottom:24px; } }
@media print {
  body { background:#fff; color:#000; font-size:11pt; } a { color:#000; }
  .stripe, nav, .toc, .pdf, footer { display:none; }
  .doc-head, .doc th, .doc code, .doc pre { background:none; border-color:#999; }
  .doc-head .over { color:#555; }
}
"""
e = lambda s: html.escape(s, quote=False)
a = lambda s: html.escape(s, quote=True)

ALBUMS = {
    "games": dict(file="games.html", name="RetroVerse Games",
                  blurb="One song for each of RetroVerse Studios' own Atari 2600 games, made from the game's own world: its manual, its book or its comic.",
                  pic="img/last-spur.png"),
    "worlds": dict(file="worlds.html", name="Cartridge Worlds",
                   blurb="One song for each <a href=\"https://worlds.retroverse.studio/\">Cartridge World</a>, where old carts by different makers are read as the chapters of one story.",
                   pic="img/album-worlds.jpg"),
    "classics": dict(file="classics.html", name="Cartridge Classics",
                     blurb="Tribute songs about classic 2600 cartridges and the stories around them. Some are riddles: the song never names its cartridge.",
                     pic=None),
    "machine": dict(file="machine.html", name="The Machine",
                    blurb="Songs about the console itself: its switches, its cheaper chip, its 128 bytes and the beam it races.",
                    pic=None),
    "seasons": dict(file="seasons.html", name="Seasons",
                    blurb="Songs for a time of the year: Christmas mornings with a new console under the tree, and more seasons to come.",
                    pic=None),
    "tools": dict(file="workshop.html", name="The Workshop",
                  blurb="Songs for the things we make beside the games: a living room that works, a picture house, and tools for making pictures, tunes and cartridges of your own.",
                  pic="img/switchbox.jpg"),
}
TRADEMARKS = ("Atari and Atari 2600 are trademarks of their owner. The cartridges named on these pages belong to their makers "
              "and owners, who have no part in these songs.")

songs = json.loads((ROOT / "songs.json").read_text())
live = [s for s in songs if s["stage"] in LIVE]
later = [s for s in songs if s["stage"] not in LIVE]
atari = json.loads((ROOT / "atari" / "atari.json").read_text()) if (ROOT / "atari" / "atari.json").exists() else {}


def picture(s):
    for ext in ("png", "jpg"):
        img = ROOT / "site" / "img" / f"{s['slug']}.{ext}"
        if img.exists():
            from PIL import Image
            w, h = Image.open(img).size
            alt = f"A frame from {s['game']}" if ext == "png" else f"The painting for the Cartridge World {s['game']}" if s["album"] == "worlds" else f"A picture of {s['game']}"
            link = s.get("page")
            tag = f'<img src="img/{img.name}" width="{w}" height="{h}" alt="{a(alt)}" loading="lazy">'
            return f'<a href="{a(link)}">{tag}</a>' if link else tag
    return ""


def credit(s):
    g = f'<a href="{a(s["page"])}">{e(s["game"])}</a>' if s.get("page") else e(s["game"])
    if s["album"] == "worlds":
        return f'A song for the Cartridge World {g} · {e(s["genre"])}'
    if s["album"] == "machine":
        return f'A song about the 2600: {g} · {e(s["genre"])}'
    if s["album"] == "seasons":
        return f'A {e(s["season"].title())} song · {e(s["genre"])}'
    if s["album"] == "classics":
        return (f'A riddle · {e(s["genre"])}' if s.get("riddle") else f'A tribute to {g} · {e(s["genre"])}')
    return f'A song for {g} · {e(s["genre"])}'


def card(s, n):
    mp3 = next(p for p in (ROOT / "songs" / s["slug"]).glob("*.mp3") if not p.name.startswith("._"))
    txt = mp3.with_suffix(".txt")
    words = txt.read_text().split("\n\n", 1)[1].rsplit("\n\nWords and music", 1)[0].strip()
    pic = picture(s)
    carts = (f'<p class="carts">The carts: {e(", ".join(s["carts"]))}</p>' if s.get("carts") else "")
    riddle = (f'<details class="riddle"><summary>Which cartridge?</summary><p>{e(s["riddle"])}</p></details>'
              if s.get("riddle") else "")
    chip = atari.get(s["slug"])
    src = f"songs/{s['slug']}/{mp3.name}"
    take = (f'<div class="take" role="group" aria-label="Which version of {a(s["title"])}"><button type="button" aria-pressed="true" data-src="{src}">Original</button>'
            f'<button type="button" aria-pressed="false" data-src="atari/{chip["file"]}">Through the Atari</button></div>') if chip else ""
    chip_link = f' · <a href="atari/{chip["file"]}" download="{mp3.stem}-through-the-atari.mp3">Through the Atari, {chip["bytes"] / 1e6:.1f} MB</a>' if chip else ""
    return f"""<article class="song{'' if pic else ' nopic'}" id="{s['slug']}">
  {pic}
  <div>
    <p class="num">{n:02d}</p>
    <h3>{e(s['title'])}</h3>
    <p class="game">{credit(s)}</p>
    <p>{e(s['about'])}</p>
    {carts}
    {take}
    <audio controls preload="none" src="{src}"></audio>
    <p class="links"><a href="songs/{s['slug']}/{mp3.name}" download>MP3, {mp3.stat().st_size / 1e6:.1f} MB</a>{chip_link} · <a href="lyrics-{s['slug']}.html">Lyrics</a> · version {s['version']}</p>
    {riddle}
    <details><summary>The words</summary><p class="words">{e(words)}</p></details>
  </div>
</article>"""


def shell(title, desc, here, body, script=""):
    albums = "".join(f'<a href="{x["file"]}"{" aria-current=page" if k == here else ""}>{e(x["name"])}</a>'
                     for k, x in ALBUMS.items() if any(s["album"] == k for s in live))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{a(desc)}">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:image" content="https://third-voice.retroverse.studio/img/last-spur.png">
<link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="style.css">
<script src="https://2600.retroverse.studio/bar.js" defer></script>
</head>
<body>
<div class="stripe"></div>
<nav><div class="wrap"><a class="mark" href="./">THIRD VOICE</a><span class="links nav-albums">
  {albums}<a href="making-of.html">Making of</a><a href="{REPO}">GitHub</a></span></div></nav>
<main>
{body}
</main>
<footer><div class="wrap prose">
  <p><strong>Who made this, and how.</strong> I have followed the Atari 2600 scene for years, mostly from the edges, and I am not an expert; the people who built the scene are. Working with generative AI models lets me make things I could not make alone. The words, the music and the singing here were made by generative AI models under my direction, and I picked each song by listening. <a href="ai-use.html">How AI was used</a> says which parts the models made and how the work is checked.</p>
  <p>More: <a href="https://2600.retroverse.studio/">RetroVerse 2600</a> · <a href="https://worlds.retroverse.studio/">Cartridge Worlds</a> · the book <a href="https://michael-borck.github.io/design-the-game-direct-ai/"><em>Design the Game, Direct the AI</em></a></p>
  <p>Songs and lyrics under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>, code under MIT. {TRADEMARKS} Michael Borck · <a href="https://retroverse.studio/">RetroVerse Studios</a></p>
</div></footer>
{script}
</body>
</html>
"""


BARS = ('<span class="bars" aria-hidden="true"><i style="height:45%;background:var(--blue)"></i>'
        '<i style="height:70%;background:var(--green)"></i><i style="height:100%;background:var(--yellow)"></i></span>')
PLAYER_JS = """<script>
// One song at a time; "Play all" plays each song on the page in order.
const players = [...document.querySelectorAll('audio')];
let playAll = false;
document.addEventListener('play', e => {
  players.forEach(p => { if (p !== e.target) p.pause(); p.closest('.song').classList.toggle('playing', p === e.target); });
}, true);
players.forEach((p, i) => p.addEventListener('ended', () => {
  p.closest('.song').classList.remove('playing');
  if (playAll && players[i + 1]) { players[i + 1].scrollIntoView({behavior: 'smooth', block: 'center'}); players[i + 1].play(); }
  else playAll = false;
}));
// Original or Through the Atari: the song carries on from the same moment
function take(song, which) {
  const b = song.querySelectorAll('.take button')[which], p = song.querySelector('audio');
  if (!b || b.getAttribute('aria-pressed') === 'true') return;
  song.querySelectorAll('.take button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const at = p.currentTime, on = !p.paused && !p.ended;
  p.src = b.dataset.src;
  if (at) { p.preload = 'metadata'; p.addEventListener('loadedmetadata', () => { p.currentTime = at; }, {once: true}); }
  if (on) p.play();
}
document.querySelectorAll('.song .take button').forEach(b => b.addEventListener('click', () => take(b.closest('.song'), [...b.parentNode.children].indexOf(b))));
document.querySelectorAll('#album-take button').forEach((b, i, all) => b.addEventListener('click', () => {
  all.forEach(x => x.setAttribute('aria-pressed', x === b));
  document.querySelectorAll('.song').forEach(s => take(s, i));
}));
document.getElementById('all').addEventListener('click', () => { playAll = true; players[0].currentTime = 0; players[0].play(); });
</script>"""

written = []
for key, al in ALBUMS.items():
    mine = [s for s in live if s["album"] == key]
    out = ROOT / "site" / al["file"]
    if not mine:
        out.unlink(missing_ok=True)
        continue
    parts, n = [], 0
    for vol in dict.fromkeys(s["volume"] for s in mine):
        label = f"{VOLUMES[vol]}: {vol}" if vol in VOLUMES else (vol if key == "seasons" else "")
        cards = []
        for s in (x for x in mine if x["volume"] == vol):
            n += 1
            cards.append(card(s, n))
        h2 = f"<h2>{e(label)}</h2>\n" if label else ""
        parts.append(f'<section class="volume">{h2}' + "\n".join(cards) + "</section>")
    todo = [s for s in later if s["album"] == key]
    still = (f'<section class="prose">\n  <h2>Still to come</h2>\n  <p>{len(todo)} more songs, one for each of these: '
             + ", ".join(f'<a href="{a(s["page"])}">{e(s["game"])}</a>' if s.get("page") else e(s["game"]) for s in todo)
             + '.</p>\n</section>') if todo and key == "games" else ""
    chips = ('<div class="take" id="album-take" role="group" aria-label="Which version of every song"><button type="button" aria-pressed="true">Original</button>'
             '<button type="button" aria-pressed="false">Through the Atari</button></div>') if any(s["slug"] in atari for s in mine) else ""
    body = f"""<header><div class="wrap">
  <p class="num">THIRD VOICE · {len(mine)} SONGS</p>
  <h1>{e(al['name'])}{BARS}</h1>
  <p class="lede">{al['blurb']}</p>
  <p class="sub">They are for listening, not music from the cartridges. Every song is free to download, with its lyrics.</p>
  {f'<p class="sub"><a href="./#through-the-atari">Through the Atari</a> is the same song as the console can play a recording: 16 levels of volume, and some hiss.</p>' if chips else ''}
  <div class="controls"><button class="btn" id="all" type="button">Play all {len(mine)} songs</button>{chips}</div>
</div></header>
<div class="wrap" id="songs">
{chr(10).join(parts)}
{still}
</div>"""
    out.write_text(shell(f"{al['name']}: Third Voice", re.sub("<[^>]+>", "", al["blurb"]), key, body, PLAYER_JS))
    written.append((key, len(mine)))

tiles = []
for key, al in ALBUMS.items():
    count = sum(s["album"] == key for s in live)
    pic = (f'<img src="{al["pic"]}" alt="" loading="lazy">' if al["pic"] else
           '<i style="height:45%;background:var(--blue)"></i><i style="height:70%;background:var(--green)"></i><i style="height:100%;background:var(--yellow)"></i>')
    if count:
        act = f'<p class="count">{count} SONGS</p>', f'<a class="btn" href="{al["file"]}">Listen</a>'
    else:
        act = '<p class="count soon">COMING SOON</p>', ""
    tiles.append(f"""<article class="album"><div class="pic{'' if al['pic'] else ' bars-pic'}">{pic}</div><div class="in">
  {act[0]}<h2>{e(al['name'])}</h2><p>{al['blurb']}</p>{act[1]}
</div></article>""")
through = """<section class="prose" id="through-the-atari">
  <h2>Through the Atari</h2>
  <p>An Atari 2600 can play a recording as well as notes, with no extra chip. It sets its volume to one of 16 levels, about 7,850 times a second. Every song here has a second version made that way: the same singing and playing, with less treble and some hiss. Choose it on any song, and it carries on from the same moment.</p>
  <p>These are made with a computer model of the console's sound chip, not recorded from a console. A whole song would need well over a megabyte, far more than an ordinary cartridge holds. To try it on a recording of your own, use <a href="https://song-to-atari.retroverse.studio/">Song to Atari</a>. For tunes played on the chip's own notes, from real cartridges, there is <a href="https://two-voices.retroverse.studio/">Two Voices</a>.</p>
</section>
""" if atari else ""
slugs = {s["slug"]: ALBUMS[s["album"]]["file"] for s in live}
index = f"""<header><div class="wrap">
  <h1>Third Voice{BARS}</h1>
  <p class="lede">Songs for Atari 2600 cartridges. The console has two sound channels. These songs are the third.</p>
  <p class="sub">{len(live)} songs in {len(written)} albums, for listening, not music from the cartridges. Every song is free to download, with its lyrics.</p>
</div></header>
<div class="wrap">
<div class="albums">
{chr(10).join(tiles)}
</div>
{through}<section class="prose" id="made">
  <h2>How they are made</h2>
  <p>A generative AI model drafts each song's words from its sources: a game's manual, book or comic, a tool's own description, a Cartridge World's page, or, for the classics and the machine, the book <a href="https://michael-borck.github.io/design-the-game-direct-ai/"><em>Design the Game, Direct the AI</em></a> and published histories, with each fact checked. A music model on my own server sings them, through <a href="https://github.com/michael-borck/canturia">Canturía</a>, three times over. A program checks each take's words against the lyrics, and I listen to all three and keep one. <a href="making-of.html">How the songs are made</a> has the steps, the software and the results.</p>
</section>
</div>"""
# Songs used to sit on this page; send an old link such as /#last-spur to the song's album.
redirect = f"""<script>
const where = {json.dumps(slugs)};
const h = location.hash.slice(1);
if (where[h]) location.replace(where[h] + '#' + h);
</script>"""
(ROOT / "site" / "index.html").write_text(shell("Third Voice: songs for Atari 2600 cartridges",
    "Free songs with lyrics about Atari 2600 cartridges. The console has two sound channels. These songs are the third.",
    "", index, redirect))
(ROOT / "site" / "style.css").write_text(CSS)
# The Pages workflow copies songs/ into the site when it publishes. A local
# copy (ignored by git) lets the site be opened and checked here.
shutil.copytree(ROOT / "songs", ROOT / "site" / "songs", dirs_exist_ok=True,
                ignore=shutil.ignore_patterns("._*"))
if atari:
    shutil.copytree(ROOT / "atari", ROOT / "site" / "atari", dirs_exist_ok=True, ignore=shutil.ignore_patterns("._*"))
print(", ".join(f"{k} {n}" for k, n in written), f"· {len(later)} to come")
