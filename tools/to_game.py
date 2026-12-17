"""Put a song on its game's page: python3 tools/to_game.py last-spur

Copies the released MP3 and lyrics into ../<repo>/site/song/, writes a section
for the song into ../<repo>/site/index.html between two marker comments (so a
new version replaces it), and adds a section on the song to ../<repo>/AI-USE.md.
Commit and push the game's repository afterwards.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAKING_OF = "https://github.com/retroverse-studios/third-voice/blob/main/MAKING-OF.md"
ALBUM = "https://third-voice.retroverse.studio/"
START, END = "<!-- third-voice:song -->", "<!-- /third-voice:song -->"

# Where each page takes the section, and how its own sections are written.
PAGES = {
    "last-spur": dict(before='<section id="made">', over="Third Voice · A song for the Basin",
                      h2="The Song", wrap="", go="btn primary",
                      cta_after='>Gazetteer (Lore)</a>', cta="Listen to the Song"),
    "wake-diver": dict(before='<section id="log">', over="Third Voice · A song for the chart",
                       h2="The song", wrap="buttons", go="btn primary",
                       cta_after='<a class="btn" href="#chart">See the chart</a>'),
    "county-seat": dict(before='<section id="made"', over="", h2="The song", wrap="buttons", go="btn go",
                        cta_after='<a class="btn" href="county-seat.bin" download>Download the ROM</a>\n      <a class="btn" href="manual.html">The manual</a>'),
    "lot-and-block": dict(before='<section>\n  <div class="sheet">\n    <h2>How it is made</h2>',
                          over="", h2="The song", wrap="", go="btn go", sheet=True,
                          cta_after='<p class="lede">A city-building game for the Atari 2600. Found a town on empty land and grow it one lot at a time.</p>',
                          cta_block=True),
}

slug = sys.argv[1]
song = next(s for s in json.loads((ROOT / "songs.json").read_text()) if s["slug"] == slug)
page = PAGES[song["repo"]]
game = ROOT.parent / song["repo"]
src = ROOT / "songs" / slug
mp3 = next(src.glob("*.mp3"))
txt = mp3.with_suffix(".txt")
dest = game / "site" / "song"
if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True)
shutil.copy2(mp3, dest / mp3.name)
shutil.copy2(txt, dest / txt.name)

title = html.escape(song["title"], quote=False)
size = f"{mp3.stat().st_size / 1e6:.1f} MB"
words = txt.read_text().split("\n\n", 1)[1].rsplit("\n\nWords and music", 1)[0].strip()
buttons = (f'<a class="{page["go"]}" href="song/{mp3.name}" download>Download the MP3 <small>{size}</small></a>\n'
           f'    <a class="btn" href="song/{txt.name}">The lyrics</a>')
buttons = f'<div class="buttons">\n    {buttons}\n  </div>' if page["wrap"] else f"<p>{buttons}</p>"
over = f'<p class="over">{page["over"]}</p>\n  ' if page["over"] else ""
body = f"""{over}<h2>{page['h2']}</h2>
  <p><em>{title}</em>, {html.escape(song['genre'], quote=False)}. {html.escape(song['about'], quote=False)} It is a song to listen to, not music from the cartridge.</p>
  <audio controls preload="none" src="song/{mp3.name}" style="display:block;width:100%;max-width:36rem;margin:1rem 0"></audio>
  {buttons}
  <details style="margin:1rem 0"><summary>The words</summary><p style="white-space:pre-line">{html.escape(words, quote=False)}</p></details>
  <p class="small">Words and music made with generative AI models, and picked by ear by Michael Borck from three takes. <a href="{MAKING_OF}">How the song was made</a> · <a href="{ALBUM}">A song for every game, on Third Voice</a> · CC BY-NC-SA 4.0</p>"""
if page.get("sheet"):
    body = f'<div class="sheet">\n  {body}\n  </div>'
section = f'{START}\n<section id="song">\n  {body}\n</section>\n{END}\n\n'

index = game / "site" / "index.html"
text = index.read_text()
if START in text:
    text = re.sub(re.escape(START) + ".*?" + re.escape(END) + "\n\n", lambda m: section, text, flags=re.S)
else:
    assert text.count(page["before"]) == 1, f"{index}: anchor not found once"
    text = text.replace(page["before"], section + page["before"])
# A button at the top of the page that jumps to the song.
CTA_START, CTA_END = "<!-- third-voice:cta -->", "<!-- /third-voice:cta -->"
button = f'<a class="btn" href="#song">{page.get("cta", "Listen to the song")}</a>'
if page.get("cta_block"):
    button = f'<p style="margin-top:1.2rem">{button}</p>'
cta = f"{CTA_START}{button}{CTA_END}"
if CTA_START in text:
    text = re.sub(re.escape(CTA_START) + ".*?" + re.escape(CTA_END), lambda m: cta, text, flags=re.S)
else:
    after = page["cta_after"]
    assert text.count(after) == 1, f"{index}: button anchor not found once"
    indent = "\n    " if page.get("cta_block") else "\n      "
    text = text.replace(after, after + indent + cta)
index.write_text(text)

ai = game / "AI-USE.md"
note = (f"## The song\n\n*{song['title']}*, the song on the game's page, is not in the cartridge. "
        f"Generative AI models wrote its words, from {song['source']}, and made its music and singing. "
        f"Michael Borck picked it by ear from three takes. [How the song was made]({MAKING_OF}) is told "
        f"in the Third Voice project, which keeps a song for each game.\n\n")
text = ai.read_text()
if "## The song\n" in text:
    text = re.sub(r"## The song\n\n.*?\n\n", lambda m: note, text, count=1, flags=re.S)
else:
    anchor = next(h for h in ("## What AI did not make", "## What was not done with AI") if h in text)
    text = text.replace(anchor, note + anchor, 1)
ai.write_text(text)
print(f"{slug}: {dest}, {index.name}, {ai.name}")
