"""Move drafts/<slug>.json into songs.json: python3 tools/merge_drafts.py slug ...

Copies title, genre, style, about, source and game, sets the stage to "draft",
and deletes the draft file.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "songs.json"
songs = json.loads(path.read_text())
for slug in sys.argv[1:]:
    draft_path = ROOT / "drafts" / f"{slug}.json"
    draft = json.loads(draft_path.read_text())
    song = next(s for s in songs if s["slug"] == slug)
    for key in ("title", "genre", "style", "about", "source", "game"):
        if draft.get(key):
            song[key] = draft[key]
    assert (ROOT / "lyrics" / f"{slug}.txt").exists(), slug
    song["stage"] = "draft"
    draft_path.unlink()
    print(f"{slug}: {song['title']}")
path.write_text(json.dumps(songs, indent=2, ensure_ascii=False) + "\n")
