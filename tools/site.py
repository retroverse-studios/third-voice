"""Write site/index.html, the album page, from songs.json and songs/.

Songs at the "on game page" or "in album" stage are listed with a player;
the rest are listed as still to come. Also writes site/style.css, which the
document pages share (pages/template.html; build them with
node ../landing-kit/pages.mjs), and copies songs/ to site/songs/ to look at
the site locally.
"""
import html
import json
import shutil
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
nav .links a { color:var(--muted); text-decoration:none; margin-left:20px; font-size:15px; }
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
.playing h3 { color:var(--yellow); }
summary { cursor:pointer; color:var(--muted); }
.words { white-space:pre-line; margin-top:10px !important; }
.prose { max-width:44rem; }
footer { border-top:1px solid var(--line); margin-top:56px; padding:28px 0 48px; color:var(--muted); font-size:.95rem; }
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

songs = json.loads((ROOT / "songs.json").read_text())
live = [s for s in songs if s["stage"] in LIVE]
later = [s for s in songs if s["stage"] not in LIVE]


def card(s, n):
    mp3 = next((ROOT / "songs" / s["slug"]).glob("*.mp3"))
    txt = mp3.with_suffix(".txt")
    words = txt.read_text().split("\n\n", 1)[1].rsplit("\n\nWords and music", 1)[0].strip()
    img = f"img/{s['slug']}.png"
    pic = (f'<a href="{a(s["page"])}"><img src="{img}" width="640" height="424" alt="A frame from {a(s["game"])}" loading="lazy"></a>'
           if (ROOT / "site" / img).exists() else "")
    return f"""<article class="song" id="{s['slug']}">
  {pic}
  <div>
    <p class="num">{n:02d}</p>
    <h3>{e(s['title'])}</h3>
    <p class="game">A song for <a href="{a(s['page'])}">{e(s['game'])}</a> · {e(s['genre'])}</p>
    <p>{e(s['about'])}</p>
    <audio controls preload="none" src="songs/{s['slug']}/{mp3.name}"></audio>
    <p class="links"><a href="songs/{s['slug']}/{mp3.name}" download>MP3, {mp3.stat().st_size / 1e6:.1f} MB</a> · <a href="songs/{s['slug']}/{txt.name}">Lyrics</a> · version {s['version']}</p>
    <details><summary>The words</summary><p class="words">{e(words)}</p></details>
  </div>
</article>"""


parts, n = [], 0
for vol in dict.fromkeys(s["volume"] for s in live):
    label = f"{VOLUMES[vol]}: {vol}" if vol in VOLUMES else vol
    cards = []
    for s in (x for x in live if x["volume"] == vol):
        n += 1
        cards.append(card(s, n))
    parts.append(f'<section class="volume"><h2>{e(label)}</h2>\n' + "\n".join(cards) + "</section>")
still = (f'<section class="prose">\n  <h2>Still to come</h2>\n  <p>{len(later)} more songs, one for each of these: '
         + ", ".join(f'<a href="{a(s["page"])}">{e(s["game"])}</a>' for s in later) + '.</p>\n</section>') if later else ""
to_come = ", ".join(f'<a href="{a(s["page"])}">{e(s["game"])}</a>' for s in later)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Third Voice: songs for Atari 2600 games</title>
<meta name="description" content="Free songs with lyrics, one for each of RetroVerse Studios' Atari 2600 games. The console has two sound channels. These songs are the third.">
<meta property="og:title" content="Third Voice">
<meta property="og:description" content="Free songs with lyrics, one for each of RetroVerse Studios' Atari 2600 games.">
<meta property="og:image" content="https://third-voice.retroverse.studio/img/last-spur.png">
<link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="stripe"></div>
<nav><div class="wrap"><a class="mark" href="./">THIRD VOICE</a><span class="links">
  <a href="#songs">Songs</a><a href="#made">How they are made</a><a href="{REPO}">GitHub</a><a href="https://2600.retroverse.studio/">RetroVerse 2600</a></span></div></nav>
<main>
<header><div class="wrap">
  <h1>Third Voice<span class="bars" aria-hidden="true"><i style="height:45%;background:var(--blue)"></i><i style="height:70%;background:var(--green)"></i><i style="height:100%;background:var(--yellow)"></i></span></h1>
  <p class="lede">Songs for Atari 2600 games. The console has two sound channels. These songs are the third.</p>
  <p class="sub">One song for each of <a href="https://2600.retroverse.studio/">RetroVerse Studios' games</a>, made from the game's own world. They are for listening, not music from the cartridges. Every song is free to download, with its lyrics.</p>
  <button class="btn" id="all" type="button">Play all {len(live)} songs</button>
</div></header>
<div class="wrap" id="songs">
{chr(10).join(parts)}
{still}
<section class="prose" id="made">
  <h2>How they are made</h2>
  <p>A generative AI model drafts each song's words from the game's manual, book or comic. A music model on my own server sings them, through <a href="https://github.com/michael-borck/canturia">Canturía</a>, three times over. A program checks each take's words against the lyrics, and I listen to all three and keep one. <a href="making-of.html">How the songs are made</a> has the steps, the software and every take's results.</p>
</section>
</div>
</main>
<footer><div class="wrap prose">
  <p><strong>Who made this, and how.</strong> I have followed the Atari 2600 scene for years, mostly from the edges, and I am not an expert; the people who built the scene are. Working with generative AI models lets me make things I could not make alone. The words, the music and the singing here were made by generative AI models under my direction, and I picked each song by listening. <a href="ai-use.html">How AI was used</a> says which parts the models made and how the work is checked.</p>
  <p>More: <a href="https://2600.retroverse.studio/">RetroVerse 2600</a> · <a href="https://worlds.retroverse.studio/">Cartridge Worlds</a> · the book <a href="https://michael-borck.github.io/design-the-game-direct-ai/"><em>Design the Game, Direct the AI</em></a></p>
  <p>Songs and lyrics under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>, code under MIT. Michael Borck · <a href="https://retroverse.studio/">RetroVerse Studios</a></p>
</div></footer>
<script>
// One song at a time; "Play all" plays each song in order.
const players = [...document.querySelectorAll('audio')];
let playAll = false;
document.addEventListener('play', e => {{
  players.forEach(p => {{ if (p !== e.target) p.pause(); p.closest('.song').classList.toggle('playing', p === e.target); }});
}}, true);
players.forEach((p, i) => p.addEventListener('ended', () => {{
  p.closest('.song').classList.remove('playing');
  if (playAll && players[i + 1]) {{ players[i + 1].scrollIntoView({{behavior: 'smooth', block: 'center'}}); players[i + 1].play(); }}
  else playAll = false;
}}));
document.getElementById('all').addEventListener('click', () => {{ playAll = true; players[0].currentTime = 0; players[0].play(); }});
</script>
</body>
</html>
"""
(ROOT / "site" / "index.html").write_text(page)
(ROOT / "site" / "style.css").write_text(CSS)
# The Pages workflow copies songs/ into the site when it publishes. A local
# copy (ignored by git) lets the site be opened and checked here.
shutil.copytree(ROOT / "songs", ROOT / "site" / "songs", dirs_exist_ok=True,
                ignore=shutil.ignore_patterns("._*"))
print(f"{len(live)} songs on the page, {len(later)} to come")
