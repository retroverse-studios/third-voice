"""Put the world songs on their Cartridge World pages: python3 tools/to_world.py [slug ...]

Writes a "song" field into ../cartridge-world/worlds/<slug>.json for each song
in the Cartridge Worlds album (or the ones named). The world page plays the
MP3 from this site, so the file is kept in one place. Then build the world
pages there with python3 tools/build.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORLDS = ROOT.parent / "cartridge-world" / "worlds"
SITE = "https://third-voice.retroverse.studio/"

names = sys.argv[1:]
for s in json.loads((ROOT / "songs.json").read_text()):
    if s["album"] != "worlds" or s["stage"] not in ("on game page", "in album") or (names and s["slug"] not in names):
        continue
    mp3 = next(p for p in (ROOT / "songs" / s["slug"]).glob("*.mp3") if not p.name.startswith("._"))
    txt = mp3.with_suffix(".txt")
    words = txt.read_text().split("\n\n", 1)[1].rsplit("\n\nWords and music", 1)[0].strip()
    path = WORLDS / f"{s['slug']}.json"
    world = json.loads(path.read_text())
    world["song"] = {
        "title": s["title"], "genre": s["genre"], "about": s["about"], "version": s["version"],
        "mp3": f"{SITE}songs/{s['slug']}/{mp3.name}", "mb": round(mp3.stat().st_size / 1e6, 1),
        "lyrics": f"{SITE}songs/{s['slug']}/{txt.name}", "album": f"{SITE}worlds.html#{s['slug']}",
        "making_of": f"{SITE}making-of.html", "words": words,
    }
    path.write_text(json.dumps(world, indent=2, ensure_ascii=False) + "\n")
    print(f"{s['slug']}: {s['title']}")
