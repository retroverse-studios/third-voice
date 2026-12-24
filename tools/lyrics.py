"""Write every song's lyrics as markdown, and list them as pages of the site: python3 tools/lyrics.py

For each song in songs.json, writes lyrics/<slug>.md from lyrics/<slug>.txt:
the title, what the song is about, a link to hear it, the words with each part
under its label, and the credit. A riddle keeps its answer folded away.

Lists each file in pages/pages.json as lyrics-<slug>.html, so the landing kit
(node ../landing-kit/pages.mjs) makes it a page in the site's own look.
repo_lyrics() is used by to_game.py for the LYRICS.md in a game's repository.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://third-voice.retroverse.studio/"
MAKING_OF = SITE + "making-of.html"
ALBUM_FILE = {"games": "games.html", "worlds": "worlds.html", "classics": "classics.html", "machine": "machine.html",
              "seasons": "seasons.html", "tools": "workshop.html"}
ALBUM_NAME = {"games": "RetroVerse Games", "worlds": "Cartridge Worlds", "classics": "Cartridge Classics",
              "machine": "The Machine", "seasons": "Seasons", "tools": "The Workshop"}


def credit(s):
    """Who or what the song is for, in markdown, as the album pages say it."""
    g = f"[{s['game']}]({s['page']})" if s.get("page") else s["game"]
    if s["album"] == "worlds":
        return f"A song for the Cartridge World {g}"
    if s["album"] == "machine":
        return f"A song about the Atari 2600: {g}"
    if s["album"] == "seasons":
        return f"A {s['season'].title()} song about the Atari 2600"
    if s["album"] == "classics":
        return "A riddle" if s.get("riddle") else f"A tribute to {g}"
    return f"A song for {g}"


def words(slug):
    """The words, each part under its label in bold, with the lines kept as they are sung."""
    out = []
    for part in (ROOT / "lyrics" / f"{slug}.txt").read_text().strip().split("\n\n"):
        lines = part.strip().splitlines()
        if lines[0].startswith("[") and lines[0].endswith("]"):
            out += [f"**{lines[0][1:-1]}**", ""]
            lines = lines[1:]
        if lines:
            out += [" \\\n".join(lines), ""]
    return out


def foot(s):
    album = ALBUM_NAME[s["album"]]
    return (f"Version {s['version']}. Words and music made with generative AI models, and picked by ear "
            f"by Michael Borck from three takes. [How the songs are made]({MAKING_OF}) · "
            f"[{album}, on Third Voice]({SITE}{ALBUM_FILE[s['album']]}) · "
            "[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)")


def markdown(s, listen=None, heading="#"):
    """One song's lyrics as a document. listen: where to hear it (its place on the album by default)."""
    listen = listen or f"{SITE}{ALBUM_FILE[s['album']]}#{s['slug']}"
    out = [f"{heading} {s['title']}", "",
           f"{credit(s)}, {s['genre']}. {s['about']}"
           + ("" if s["album"] in ("machine", "seasons") else " It is a song to listen to." if s["album"] == "tools" else " It is a song to listen to, not music from the cartridge."), "",
           f"[Listen, or download the MP3]({listen})", ""]
    out += words(s["slug"])
    if s.get("riddle"):
        out += ["<details><summary>Which cartridge?</summary>", "", s["riddle"], "", "</details>", ""]
    return out


def repo_lyrics(family, listen):
    """LYRICS.md for a game's repository. family: its songs; listen: slug -> where each is heard."""
    if len(family) == 1:
        s = family[0]
        return "\n".join(markdown(s, listen[s["slug"]]) + ["---", "", foot(s), ""])
    n = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}.get(len(family), str(len(family)))
    out = ["# The songs", "", f"{n} songs, one for each game, from the Third Voice album "
           f"[RetroVerse Games]({SITE}games.html).", ""]
    for s in family:
        out += markdown(s, listen[s["slug"]], heading="##") + [f"*Version {s['version']}.*", ""]
    out += ["---", "", "Words and music made with generative AI models, and each song picked by ear by "
            f"Michael Borck from three takes. [How the songs are made]({MAKING_OF}) · "
            "[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)", ""]
    return "\n".join(out)


if __name__ == "__main__":
    songs = [s for s in json.loads((ROOT / "songs.json").read_text()) if s["stage"] == "in album"]
    for s in songs:
        text = markdown(s) + ["---", "", foot(s), ""]
        (ROOT / "lyrics" / f"{s['slug']}.md").write_text("\n".join(text))
    conf_path = ROOT / "pages" / "pages.json"
    conf = json.loads(conf_path.read_text())
    keep = [p for p in conf["pages"] if not p["from"].startswith("lyrics/")]
    conf["pages"] = keep + [{"from": f"lyrics/{s['slug']}.md", "to": f"lyrics-{s['slug']}.html",
                             "description": f"The words of {s['title']}, a Third Voice song."} for s in songs]
    conf_path.write_text(json.dumps(conf, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(songs)} lyrics written to lyrics/*.md and listed in pages/pages.json")
