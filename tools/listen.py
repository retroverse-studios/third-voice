"""Write takes/listen.html: every take with a player, beside the lyrics. Open it to pick."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
songs = json.loads((ROOT / "songs.json").read_text())
parts = []
for s in songs:
    takes = sorted(p for p in (ROOT / "takes" / s["slug"]).glob("take-*.mp3"))
    if not takes:
        continue
    players = "".join(
        f"<p><b>{t.stem.replace('-', ' ').capitalize()}</b><br>"
        f"<audio controls preload=metadata src='{s['slug']}/{t.name}'></audio></p>" for t in takes)
    words = html.escape((ROOT / "lyrics" / f"{s['slug']}.txt").read_text())
    parts.append(f"<section><h2>{html.escape(s['title'])}</h2><p>{html.escape(s['game'])}, "
                 f"{html.escape(s['genre'])}</p><div class=row><div>{players}</div><pre>{words}</pre></div></section>")
(ROOT / "takes" / "listen.html").write_text(
    "<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width'>"
    "<title>Third Voice: pick a take</title><style>body{font:17px/1.5 system-ui;max-width:900px;margin:2em auto;"
    "padding:0 1em;color-scheme:light dark}section{border-top:1px solid #8886;padding:1em 0}"
    ".row{display:flex;flex-wrap:wrap;gap:2em}pre{font:inherit;white-space:pre-wrap;margin:0}</style>"
    "<h1>Pick a take</h1>" + "".join(parts) +
    # Starting one player stops the others.
    "<script>document.addEventListener('play',e=>document.querySelectorAll('audio').forEach("
    "a=>a!==e.target&&a.pause()),true)</script></html>")
print(f"{len(parts)} songs: {ROOT / 'takes' / 'listen.html'}")
