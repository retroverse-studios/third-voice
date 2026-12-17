"""Make a take the released version of its song: python3 tools/pick.py last-spur 2

Copies takes/<slug>/take-<n>.mp3 to songs/<slug>/<title>.mp3 with its title,
album, licence and lyrics written into the file, writes the lyrics beside it as
plain text, and moves the song to the "picked" stage with the next version
number. Git keeps every earlier version.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOLUMES = {"Adventures and Arcade": "Vol. 1", "Towns and Keepers": "Vol. 2",
           "Life and Labs": "Vol. 3"}
LICENCE = "CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/"

slug, take = sys.argv[1], int(sys.argv[2])
path = ROOT / "songs.json"
songs = json.loads(path.read_text())
song = next(s for s in songs if s["slug"] == slug)
source = ROOT / "takes" / slug / f"take-{take}.mp3"
assert source.exists(), source

name = re.sub(r"[^a-z0-9]+", "-", song["title"].lower()).strip("-")
folder = ROOT / "songs" / slug
folder.mkdir(parents=True, exist_ok=True)
for old in folder.glob("*.mp3"):
    old.unlink()

words = (ROOT / "lyrics" / f"{slug}.txt").read_text()
plain = re.sub(r"\n{3,}", "\n\n", re.sub(r"^\[.*\]\n", "", words, flags=re.M)).strip() + "\n"
volume = song["volume"]
album = f"Third Voice, {VOLUMES[volume]}: {volume}" if volume in VOLUMES else f"Third Voice: {volume}"
version = song["version"] + 1
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
                "-map_metadata", "-1", "-c", "copy", "-id3v2_version", "3",
                "-metadata", f"title={song['title']}",
                "-metadata", "artist=RetroVerse Studios",
                "-metadata", f"album={album}",
                "-metadata", f"genre={song['genre']}",
                "-metadata", "date=2026",
                "-metadata", f"comment=A song for {song['game']}, {song['page']} . "
                             f"Version {version}. {LICENCE}",
                "-metadata", f"lyrics={plain}",
                str(folder / f"{name}.mp3")], check=True)
(folder / f"{name}.txt").write_text(f"{song['title']}\nA song for {song['game']}\n\n{plain}\n"
                                   f"Words and music made with generative AI models. {LICENCE}\n")
song.update(stage="picked", picked=take, seed=take, version=version)
path.write_text(json.dumps(songs, indent=2, ensure_ascii=False) + "\n")
print(f"{slug}: take {take} is version {version}, {folder / (name + '.mp3')}")
