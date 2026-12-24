"""Release songs written in the Cartridge Classics workshop on Third Voice:
python3 tools/import_songs.py worlds machine

Cartridge Classics (../cartridge-classics) is where the songs about other
people's cartridges, about the console, and lately about our own newer games and
tools, are written, sung and picked. This moves each picked song of the named
sets (worlds, machine, classics, seasons, games, tools) from its
songs/ folder to songs/<slug>/ here, copies its lyrics to lyrics/, sets the MP3's album tag, adds the song to
songs.json at the "in album" stage, and marks it "in third voice" there. Run
site.py and tracks.py afterwards.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOP = ROOT.parent / "cartridge-classics"
ALBUMS = {"worlds": "Cartridge Worlds", "machine": "The Machine", "classics": "Cartridge Classics", "seasons": "Seasons",
          "games": "RetroVerse Games", "tools": "The Workshop"}
VOLUMES = {"games": "Later"}  # the rest: the album is its own volume, and a season is named
SOURCE = {"worlds": "the world's page", "machine": "the book and published references",
          "classics": "the book and published sources", "seasons": "published sources"}
KEEP = ["game", "season", "title", "genre", "style", "engine", "picked", "version", "seed", "about", "riddle", "carts", "sources", "repo"]

sets = sys.argv[1:]
assert sets and all(s in ALBUMS for s in sets), f"name one or more of {list(ALBUMS)}"
shop = json.loads((SHOP / "songs.json").read_text())
songs = json.loads((ROOT / "songs.json").read_text())
for w in shop:
    album = w.get("set", "classics")
    if album not in sets or w["stage"] != "picked":
        continue
    src = SHOP / "songs" / w["slug"]
    mp3 = next(p for p in src.glob("*.mp3") if not p.name.startswith("._"))
    dest = ROOT / "songs" / w["slug"]
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp3),
                    "-map_metadata", "0", "-c", "copy", "-id3v2_version", "3",
                    "-metadata", f"album=Third Voice: {ALBUMS[album]}", str(dest / mp3.name)], check=True)
    shutil.copy(mp3.with_suffix(".txt"), dest / mp3.with_suffix(".txt").name)
    shutil.copy(SHOP / "lyrics" / f"{w['slug']}.txt", ROOT / "lyrics" / f"{w['slug']}.txt")
    entry = {"slug": w["slug"], "album": album, "volume": w["season"].title() if album == "seasons" else VOLUMES.get(album, ALBUMS[album]),
             "page": w.get("page") or w.get("world"),
             **{k: w[k] for k in KEEP if k in w}, "stage": "in album", "source": w.get("source") or SOURCE[album]}
    songs = [s for s in songs if s["slug"] != w["slug"]] + [entry]
    shutil.rmtree(src, ignore_errors=True)
    w["stage"] = "in third voice"
    print(f"{w['slug']}: {ALBUMS[album]}, version {w['version']}")
(ROOT / "songs.json").write_text(json.dumps(songs, indent=2, ensure_ascii=False) + "\n")
(SHOP / "songs.json").write_text(json.dumps(shop, indent=2, ensure_ascii=False) + "\n")
