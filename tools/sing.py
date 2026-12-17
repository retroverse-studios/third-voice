"""Sing one or more songs: python3 tools/sing.py last-spur wake-diver

Each run adds one take per song to takes/<slug>/, with the take number as its
seed. Canturia does the work; its server comes from ~/.canturia.yaml.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
songs = {s["slug"]: s for s in json.loads((ROOT / "songs.json").read_text())}
failed = []
for slug in sys.argv[1:]:
    song = songs[slug]
    folder = ROOT / "takes" / slug
    folder.mkdir(parents=True, exist_ok=True)
    take = 1
    while (folder / f"take-{take}.mp3").exists():
        take += 1
    print(f"{slug}: take {take}", flush=True)
    done = subprocess.run([
        "canturia", "generate", "--lyrics-file", str(ROOT / "lyrics" / f"{slug}.txt"),
        "-g", song["genre"], "-s", song["style"], "--engine", song["engine"],
        "--seed", str(take), "-o", str(folder / f"take-{take}.mp3")])
    if done.returncode:
        failed.append(slug)
sys.exit(f"failed: {', '.join(failed)}" if failed else 0)
