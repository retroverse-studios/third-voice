"""Write takes/listen.html: every take with a player, beside the lyrics. Open it to pick.

Songs waiting to be picked (stage "sung") are listed. Each has a choice of
take, or "none of these", and a note. The choices are kept in the browser as
they are made, and "Save picks" downloads them as third-voice-picks.csv
(slug, title, take, note) for tools/pick.py.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
songs = [s for s in json.loads((ROOT / "songs.json").read_text()) if s["stage"] == "sung"]

# The word check's score for each take, from the reports in takes/words*.txt.
scores = {}
for report in (ROOT / "takes").glob("words*.txt"):
    for m in re.finditer(r"(\S+/take-\d+)\.mp3: (\d+) s, (\d+)% of words heard", report.read_text()):
        scores[m.group(1)] = (int(m.group(2)), int(m.group(3)))

e = lambda s: html.escape(s)
parts = []
for s in songs:
    slug = s["slug"]
    takes = sorted(p for p in (ROOT / "takes" / slug).glob("take-*.mp3") if not p.name.startswith("._"))
    if not takes:
        continue
    rows = []
    for t in takes:
        n = t.stem.split("-")[1]
        info = scores.get(f"{slug}/{t.stem}")
        info = f" <small>{info[0] // 60}:{info[0] % 60:02d}, check heard {info[1]}%</small>" if info else ""
        rows.append(f"<div class=take><label><input type=radio name='{slug}' value='{n}'> <b>Take {n}</b>{info}</label>"
                    f"<audio controls preload=none src='{slug}/{t.name}'></audio></div>")
    rows.append(f"<label class=none><input type=radio name='{slug}' value='none'> None of these</label>")
    rows.append(f"<input class=note name='{slug}' placeholder='A note (optional)'>")
    words = e((ROOT / "lyrics" / f"{slug}.txt").read_text())
    parts.append(f"<section data-slug='{slug}' data-title='{e(s['title'])}'><h2>{e(s['title'])}</h2>"
                 f"<p class=game>{e(s['game'])}, {e(s['genre'])}</p><div class=row><div class=takes>{''.join(rows)}</div>"
                 f"<details open><summary>The words</summary><pre>{words}</pre></details></div></section>")

(ROOT / "takes" / "listen.html").write_text("""<!DOCTYPE html><html lang=en><meta charset=utf-8>
<meta name=viewport content='width=device-width'><title>Third Voice: pick a take</title>
<style>
:root{color-scheme:light dark}body{font:17px/1.5 system-ui;max-width:900px;margin:0 auto;padding:0 1em 4em}
.bar{position:sticky;top:0;background:Canvas;padding:.8em 0;border-bottom:1px solid #8886;display:flex;gap:1em;align-items:center;flex-wrap:wrap;z-index:1}
.bar h1{font-size:1.3em;margin:0;flex:1}
button{font:inherit;padding:.4em 1em;cursor:pointer}
section{border-top:1px solid #8886;padding:1em 0}
section.picked h2::after{content:" ✓";color:#3a3}
h2{margin:.2em 0}.game{margin:0 0 .6em;opacity:.75}
.row{display:flex;flex-wrap:wrap;gap:1em 2em;align-items:flex-start}.takes{flex:1;min-width:300px}
.take{margin:0 0 .8em}.take audio{display:block;width:100%;max-width:420px;margin-top:.2em}
.take small{opacity:.7}.none{display:block;margin:.2em 0 .6em}.note{font:inherit;width:100%;max-width:420px;padding:.3em}
pre{font:inherit;white-space:pre-wrap;margin:.5em 0 0}summary{cursor:pointer}
</style>
<div class=bar><h1>Pick a take</h1><span id=count></span><button id=save type=button>Save picks</button></div>
<p>Choose a take for each song, or none of these. Your choices are kept in this browser as you go. Save picks downloads them as a CSV file.</p>
""" + "".join(parts) + """
<script>
const KEY = 'third-voice-picks', picks = JSON.parse(localStorage.getItem(KEY) || '{}');
const sections = [...document.querySelectorAll('section')];
function show() {
  let n = 0;
  sections.forEach(s => { const p = picks[s.dataset.slug]; s.classList.toggle('picked', !!(p && p.take)); if (p && p.take) n++; });
  document.getElementById('count').textContent = `${n} of ${sections.length} picked`;
}
sections.forEach(s => {
  const slug = s.dataset.slug, p = picks[slug] || {};
  s.querySelectorAll('input[type=radio]').forEach(r => {
    r.checked = r.value === p.take;
    r.addEventListener('change', () => { (picks[slug] ||= {}).take = r.value; save(); });
  });
  const note = s.querySelector('.note');
  note.value = p.note || '';
  note.addEventListener('input', () => { (picks[slug] ||= {}).note = note.value; save(); });
});
function save() { localStorage.setItem(KEY, JSON.stringify(picks)); show(); }
// Starting one player stops the others.
document.addEventListener('play', e => document.querySelectorAll('audio').forEach(a => a !== e.target && a.pause()), true);
document.getElementById('save').addEventListener('click', () => {
  const q = v => '"' + String(v || '').replace(/"/g, '""') + '"';
  const rows = ['slug,title,take,note', ...sections.map(s => {
    const p = picks[s.dataset.slug] || {};
    return [s.dataset.slug, s.dataset.title, p.take, p.note].map(q).join(',');
  })];
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([rows.join('\\n') + '\\n'], {type: 'text/csv'}));
  a.download = 'third-voice-picks.csv';
  a.click();
});
show();
</script></html>
""")
print(f"{len(parts)} songs: {ROOT / 'takes' / 'listen.html'}")
