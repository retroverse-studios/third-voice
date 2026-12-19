"""Write TRACKS.md from songs.json. Run it after any change to songs.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ["to write", "draft", "sung", "picked", "on game page", "in album"]
songs = json.loads((ROOT / "songs.json").read_text())

out = ["# Tracks", "", "Made from `songs.json` by `tools/tracks.py`. Do not edit by hand.", "",
       "Stages, in order: " + ", ".join(f"**{s}**" for s in STAGES) + ".", "",
       "| Stage | Songs |", "| --- | --- |"]
for stage in STAGES:
    out.append(f"| {stage} | {sum(s['stage'] == stage for s in songs)} |")
out.append(f"| **All** | **{len(songs)}** |")
for volume in dict.fromkeys(s["volume"] for s in songs):
    out += ["", f"## {volume}", "", "| For | Song | Style | Stage | Released |",
            "| --- | --- | --- | --- | --- |"]
    for s in songs:
        if s["volume"] != volume:
            continue
        assert s["stage"] in STAGES, s
        title = f"[{s['title']}](lyrics/{s['slug']}.txt)" if s["title"] else ""
        version = f"v{s['version']}" if s["version"] else ""
        game = f"[{s['game']}]({s['page']})" if s.get("page") else s["game"]
        out.append(f"| {game} | {title} | {s['genre']} | {s['stage']} | {version} |")
(ROOT / "TRACKS.md").write_text("\n".join(out) + "\n")
print(f"{len(songs)} songs")
