"""Put a song on its game's page: python3 tools/to_game.py last-spur

Copies the released MP3 into the page's song/ folder, writes a section for the
song into the page's index.html between two marker comments (so a new version
replaces it), adds a button near the top that jumps to it, and adds a section
on the song to ../<repo>/AI-USE.md. PAGES says where each page is and how its
own sections are written. Where one page carries several songs (Dot & Dash,
Stella's Evolution), each has its own section and folder, song/<slug>/.

The lyrics: if the game's site is built with the landing kit (it has
pages/pages.json), writes ../<repo>/LYRICS.md from lyrics/<slug>.txt and
songs.json, lists it in pages.json, runs ../landing-kit/pages.mjs, and links
the song section to lyrics.html. Otherwise it writes ../<repo>/LYRICS.md with
every song of that repository (tools/lyrics.py), ready for the kit, and the
song section links the song's lyrics page on Third Voice until then.
Run `node ../landing-kit/pages.mjs check` in the game's repository, then
commit and push it.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAKING_OF = "https://third-voice.retroverse.studio/making-of.html"
ALBUM = "https://third-voice.retroverse.studio/"
START, END = "<!-- third-voice:song -->", "<!-- /third-voice:song -->"
CTA_START, CTA_END = "<!-- third-voice:cta -->", "<!-- /third-voice:cta -->"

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

# The pages added later. Keys: repo; dir (the page's folder in the repo, "" for
# the top); before (the text the section goes in front of); inner (a wrapper
# inside the section); h2; h2span; go and alt (button classes); wrap (the class
# of the div around the buttons, or "" for a plain paragraph); cta_in (the first button row near the
# top, where the "Listen" button is added); cta_cls; attrs (on the section tag).
RETRO = dict(dir="", before='<section id="download">', inner=('<div class="container">', '</div>'),
             h2="THE SONG", go="btn", alt="btn btn-ghost", wrap="cta-row", cta_in='<div class="cta-row">',
             cta_cls="btn btn-ghost")
LAB = dict(dir="", before='<section id="how">', go="btn primary", wrap="buttons", cta_in='<div class="buttons">')
PULP = dict(dir="", before='<section id="made" style="border-top:1px solid var(--line)">',
            attrs=' style="border-top:1px solid var(--line)"', go="btn go", wrap="buttons",
            cta_in='<div class="buttons">')
SERIES = dict(before='<section id="download">', go="btn primary", wrap="buttons", cta_in='<div class="buttons">')
OPEN = dict(before='<section id="made"><div class="in">', inner=('<div class="in">', '</div>'), go="btn main",
            wrap="go", cta_in='<div class="go">')
LATER = {
    "dot-and-dash": dict(repo="dot-and-dash", before='<section id="made">', h2span=True, go="btn go",
                         wrap="buttons", cta_in='<div class="buttons">'),
    "phosphor-deep": dict(RETRO, repo="phosphor-deep"),
    "please-go-on": dict(PULP, repo="please-go-on"),
    "many-worlds": dict(PULP, repo="many-worlds"),
    "stellas-evolution-1": dict(LAB, repo="stellas-evolution", before='<section id="the-arc">'),
    "spell-caster": dict(repo="hey-stella", dir="landing", before='  <section id="how">',
                         inner=('<div class="container">', '</div>'), go="btn", alt="btn btn-ghost",
                         wrap="cta-row", cta_in='<p class="cta-row">', cta_cls="btn btn-ghost"),
    "stake-and-claim": dict(repo="stake-and-claim", before='<section id="made" class="prose">', go="btn go",
                            wrap="buttons", cta_in='<div class="buttons">'),
    "still-life": dict(RETRO, repo="still-life"),
    "b3s23": dict(RETRO, repo="b3s23"),
    "agar": dict(RETRO, repo="agar", h2="The song"),
    "hands-on-ai": dict(LAB, repo="hands-on-ai-lab"),
    "hands-on-security": dict(LAB, repo="hands-on-security-lab"),
    "hands-on-algorithms": dict(LAB, repo="hands-on-algorithms-lab"),
    "hands-on-ca": dict(LAB, repo="hands-on-ca-lab"),
    "long-haul": dict(repo="long-haul", before='<section id="made">', go="btn go", wrap="buttons",
                      cta_in='<div class="buttons">'),
    "twenty-seven-fields": dict(OPEN, repo="twenty-seven-fields"),
    "mind-the-walls": dict(OPEN, repo="mind-the-walls"),
}
# Newer cartridges, and the Workshop's tools and rooms. index: the file to edit where the page
# is built from another (then build is the command that makes it). audio: where the player
# gets the song, for a page whose server does not hold it. page=False: the page has a player
# of its own, so only the song, LYRICS.md and AI-USE.md are written.
SITE = dict(before='<section id="made">', go="btn go", wrap="buttons", cta_in='<div class="buttons">')
TOOL = dict(index="page/page.html", build=["node", "src/build.mjs"], before='<footer class="band foot">',
            attrs=' class="band"', inner=('<div class="in">', '</div>'), go='btn go" style="text-decoration:none', alt='btn" style="text-decoration:none',
            wrap="do", cta_after_block=True)
LATER.update({
    "numeron-2600": dict(SITE, repo="numeron-2600"),
    "astron-2600": dict(SITE, repo="astron-2600"),
    "arcanon-2600": dict(SITE, repo="arcanon-2600"),
    "mawkin": dict(SITE, repo="mawkin"),
    "points-and-crossings": dict(SITE, repo="points-and-crossings"),
    "collateral": dict(SITE, repo="collateral", dir="."),
    "cut-and-fill": dict(repo="cut-and-fill", before='<section>\n  <h2>What inspired it</h2>', go="btn", alt="btn",
                         wrap="", cta_in='<p class="lede">', cta_after_block=True),
    "sparrow-2600": dict(repo="sparrow-2600", dir="docs", before='<section>\n  <h2>How it is made</h2>', go="", alt="",
                         wrap="links", cta_in='<p class="lede">', cta_cls="", cta_after_block=True),
    "pick-and-mix": dict(SITE, repo="pick-and-mix", wrap="row", cta_in='<div class="row">'),
    "song-to-atari": dict(TOOL, repo="song-to-atari", cta_in='<p class="lede">'),
    "picture-cart": dict(TOOL, repo="picture-cart", cta_in='<p class="lede">'),
    "cartwright": dict(repo="cartwright", before='<section id="credits">', go="button primary", alt="button",
                       wrap='cta" style="justify-content:flex-start', cta_in='<div class="cta">', cta_cls="button"),
    "picture-house": dict(repo="picture-house", index="page/index.html", before="<h2>Who made this, and how</h2>",
                          audio=ALBUM + "songs/picture-house/", go="button", alt="button", wrap="do",
                          cta_in='<p class="do">', cta_cls="button"),
    "switchbox": dict(repo="switchbox", page=False, go="", wrap=""),
    "last-lamp-down": dict(repo="lamp-down", before='<section id="books"><div class="wrap">',
                           inner=('<div class="wrap">', '</div>'), go="btn primary", wrap="buttons",
                           cta_in='<div class="buttons">'),
})
# The Fortune Machines' own pages: the song goes before the row of the eight machines.
FORTUNE = dict(before='<section class="kin">', attrs=' class="phone"', go="go", alt="", wrap="act",
               cta_in='<p class="act">', cta_cls="")
for m in ("hexon", "esperon", "sablon", "bioron", "runon", "bestion"):
    LATER[f"{m}-2600"] = dict(FORTUNE, repo=f"{m}-2600")
LATER["dot-and-dash-open"] = LATER["dot-and-dash"]
LATER["stellas-evolution-2"] = LATER["stellas-evolution-1"]
for g in ("arcade", "junction", "paddock", "roadside", "island", "airfield"):
    LATER[f"keepers-{g}"] = dict(SERIES, repo="keepers", dir=f"site/{g}")
for g in ("soundings", "downclimb", "undercut", "piton", "rail-ghost", "cloudbase"):
    LATER[f"deep-six-{g}"] = dict(SERIES, repo="deep-six", dir=f"hub/{g}")
DEFAULTS = dict(dir="site", inner=None, h2="The song", h2span=False, alt="btn", over="", attrs="",
                cta_cls="btn", cta="Listen to the song")
PAGES = {k: dict(v, repo=k) for k, v in PAGES.items()}
PAGES.update(LATER)

slug = sys.argv[1]
songs = json.loads((ROOT / "songs.json").read_text())
song = next(s for s in songs if s["slug"] == slug)
page = {**DEFAULTS, **PAGES[slug]}
game = ROOT.parent / page["repo"]
pagedir = game / page["dir"]
# The songs that share this page, in songs.json order.
mates = [s["slug"] for s in songs if s["slug"] in PAGES
         and PAGES[s["slug"]]["repo"] == page["repo"] and {**DEFAULTS, **PAGES[s["slug"]]}["dir"] == page["dir"]]
multi = len(mates) > 1
first = mates[0] == slug
sid = "song" if first else f"song-{slug}"
rel = page.get("audio") or (f"song/{slug}/" if multi else "song/")
if multi:
    START, END = f"<!-- third-voice:song:{slug} -->", f"<!-- /third-voice:song:{slug} -->"
src = ROOT / "songs" / slug
mp3 = next(p for p in src.glob("*.mp3") if not p.name.startswith("._"))
txt = mp3.with_suffix(".txt")
dest = pagedir / rel
if not page.get("audio"):
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    shutil.copy2(mp3, dest / mp3.name)
kit = (game / "pages" / "pages.json").exists()
assert not (kit and multi), "a kit page with several songs needs a lyrics page for each"
if kit:
    lyrics_href = "lyrics.html"
else:
    lyrics_href = f"https://third-voice.retroverse.studio/lyrics-{slug}.html"

title = html.escape(song["title"], quote=False)
tool = song["album"] == "tools"
LISTEN = "It is a song to listen to." if tool else "It is a song to listen to, not music from the cartridge."
size = f"{mp3.stat().st_size / 1e6:.1f} MB"
words = txt.read_text().split("\n\n", 1)[1].rsplit("\n\nWords and music", 1)[0].strip()
buttons = (f'<a class="{page["go"]}" href="{rel}{mp3.name}" download>Download the MP3&nbsp;<small>{size}</small></a>\n'
           f'    <a class="{page["alt"]}" href="{lyrics_href}">The lyrics</a>')
if page["wrap"]:
    buttons = f'<div class="{page["wrap"]}">\n    {buttons}\n  </div>'
else:
    buttons = f"<p>{buttons}</p>"
over = f'<p class="over">{page["over"]}</p>\n  ' if page["over"] else ""
h2 = page["h2"] if not multi else f"A song for {html.escape(song['game'], quote=False)}"
h2 = f"<h2><span>{h2}</span></h2>" if page["h2span"] else f"<h2>{h2}</h2>"
body = f"""{over}{h2}
  <p><em>{title}</em>, {html.escape(song['genre'], quote=False)}. {html.escape(song['about'], quote=False)} {LISTEN}</p>
  <audio controls preload="none" src="{rel}{mp3.name}" style="display:block;width:100%;max-width:36rem;margin:1rem 0"></audio>
  {buttons}
  <details style="margin:1rem 0"><summary>The words</summary><p style="white-space:pre-line">{html.escape(words, quote=False)}</p></details>
  <p class="small" style="font-size:.9em">Words and music made with generative AI models, and picked by ear by Michael Borck from three takes. <a href="{MAKING_OF}">How the song was made</a> · <a href="{ALBUM}">{'More songs' if tool else 'A song for every game'}, on Third Voice</a> · CC BY-NC-SA 4.0</p>"""
if page.get("sheet"):
    body = f'<div class="sheet">\n  {body}\n  </div>'
elif page["inner"]:
    body = f'{page["inner"][0]}\n  {body}\n  {page["inner"][1]}'
section = f'{START}\n<section id="{sid}"{page["attrs"]}>\n  {body}\n</section>\n{END}\n\n'

index = game / page["index"] if page.get("index") else pagedir / "index.html"
text = index.read_text() if page.get("page", True) else START + CTA_START
if START in text:
    text = re.sub(re.escape(START) + ".*?" + re.escape(END) + "\n\n", lambda m: section, text, flags=re.S)
else:
    assert text.count(page["before"]) == 1, f"{index}: anchor not found once"
    text = text.replace(page["before"], section + page["before"])
# A button at the top of the page that jumps to the song (or to the first of them).
button = f'<a class="{page["cta_cls"]}" href="#song">{page.get("cta") if not multi else "Listen to the songs"}</a>'
if page.get("cta_after_block"):
    button = f"<p>{button.replace('<a ', '<a style="text-decoration:none" ', 1)}</p>"
if page.get("cta_block"):
    button = f'<p style="margin-top:1.2rem">{button}</p>'
cta = f"{CTA_START}{button}{CTA_END}"
if CTA_START in text:
    text = re.sub(re.escape(CTA_START) + ".*?" + re.escape(CTA_END), lambda m: cta, text, flags=re.S)
elif page.get("cta_after"):
    after = page["cta_after"]
    assert text.count(after) == 1, f"{index}: button anchor not found once"
    indent = "\n    " if page.get("cta_block") else "\n      "
    text = text.replace(after, after + indent + cta)
elif page.get("cta_after_block"):   # a paragraph of its own, after the one that starts with cta_in
    end = text.index("</p>", text.index(page["cta_in"])) + len("</p>")
    text = text[:end] + "\n" + cta + text[end:]
else:
    at = text.index(page["cta_in"])
    close = "</div>" if page["cta_in"].startswith("<div") else "</p>"
    end = text.index(close, at)
    indent = re.search(r"\n([ \t]*)" + re.escape(close), text[at:end + len(close)])
    pad = indent.group(1) if indent else ""
    text = text[:end].rstrip() + f"\n{pad}  {cta}\n{pad}" + text[end:]
if page.get("page", True):
    index.write_text(text)
if page.get("build"):
    subprocess.run(page["build"], cwd=game, check=True)

ai = game / "AI-USE.md"
family = [s for s in songs if s["slug"] in PAGES and PAGES[s["slug"]]["repo"] == page["repo"]
          and s["stage"] in ("picked", "on game page", "in album")]
if len(family) > 1:
    names = [f"*{s['title']}* for {s['game']}" for s in family]
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    note = (f"## The songs\n\nThe songs on the games' pages, {listed}, are not in the cartridges. "
            "Generative AI models wrote their words, each from its game's own documents, and made their music "
            "and singing. Michael Borck picked each one by ear from three takes. "
            f"[How the songs were made]({MAKING_OF}) is told in the Third Voice project, which keeps a song "
            "for each game.\n\n")
else:
    where = "the song on this project's page, is one to listen to." if tool else "the song on the game's page, is not in the cartridge."
    note = (f"## The song\n\n*{song['title']}*, {where} "
            f"Generative AI models wrote its words, from {song['source']}, and made its music and singing. "
            f"Michael Borck picked it by ear from three takes. [How the song was made]({MAKING_OF}) is told "
            f"in the Third Voice project, which keeps {'our songs' if tool else 'a song for each game'}.\n\n")
if ai.exists():
    text = ai.read_text()
    if re.search(r"^## The songs?\n", text, flags=re.M):
        text = re.sub(r"^## The songs?\n\n.*?\n\n", lambda m: note, text, count=1, flags=re.S | re.M)
    else:
        anchor = next(h for h in ("## What AI did not make", "## What was not done with AI",
                                  "## How the work is checked") if h in text)
        text = text.replace(anchor, note + anchor, 1)
    ai.write_text(text)
else:
    print(f"{slug}: {game.name} has no AI-USE.md, so no song note was added")


def lyrics_markdown():
    """The lyrics as a document: title, the game, then each part under a label."""
    site = f"https://{(game / 'site' / 'CNAME').read_text().strip()}/"
    out = [f"# {song['title']}", "",
           f"A song for [{song['game']}]({site}), {song['genre']}. {song['about']} "
           f"{LISTEN}", "",
           f"[Listen, or download the MP3]({site}#song)", ""]
    for part in (ROOT / "lyrics" / f"{slug}.txt").read_text().strip().split("\n\n"):
        lines = part.strip().splitlines()
        if lines[0].startswith("[") and lines[0].endswith("]"):
            out += [f"**{lines[0][1:-1]}**", ""]
            lines = lines[1:]
        if lines:
            out += [" \\\n".join(lines), ""]
    out += ["---", "",
            f"Version {song['version']}. Words and music made with generative AI models, and picked by ear "
            f"by Michael Borck from three takes. [How the song was made]({MAKING_OF}) · "
            f"[{'More songs' if tool else 'A song for every game'}, on Third Voice]({ALBUM}) · "
            "[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)", ""]
    return "\n".join(out)


if not kit:
    def heard(s):
        """Where a song of this repository is played: its page, and its section there."""
        p = {**DEFAULTS, **PAGES[s["slug"]]}
        shared = [m["slug"] for m in songs if m["slug"] in PAGES and PAGES[m["slug"]]["repo"] == p["repo"]
                  and {**DEFAULTS, **PAGES[m["slug"]]}["dir"] == p["dir"]]
        if not p.get("page", True):
            return s["page"]
        return s["page"] + ("#song" if shared[0] == s["slug"] else f"#song-{s['slug']}")
    sys.path.insert(0, str(ROOT / "tools"))
    from lyrics import repo_lyrics
    (game / "LYRICS.md").write_text(repo_lyrics(family, {s["slug"]: heard(s) for s in family}))

if kit:
    (game / "LYRICS.md").write_text(lyrics_markdown())
    conf_path = game / "pages" / "pages.json"
    conf = conf_path.read_text()
    if '"LYRICS.md"' not in conf:
        entry = '{ "from": "LYRICS.md", "to": "lyrics.html" }'
        new = re.sub(r"\}(\s*)\n(\s*)\]", lambda m: f"}},\n    {entry}{m.group(1)}\n{m.group(2)}]", conf, count=1)
        if new == conf:  # a layout the line above does not know
            data = json.loads(conf)
            data["pages"].append({"from": "LYRICS.md", "to": "lyrics.html"})
            new = json.dumps(data, indent=2) + "\n"
        conf_path.write_text(new)
    subprocess.run(["node", str(ROOT.parent / "landing-kit" / "pages.mjs")], cwd=game, check=True)
print(f"{slug}: {index.relative_to(ROOT.parent)}")
