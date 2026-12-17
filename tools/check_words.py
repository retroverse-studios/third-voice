"""Compare what was sung with what was written: python3 tools/check_words.py takes/*/*.mp3

Transcribes each take and prints the share of the written words heard in order,
then the lines where fewer than half the words were heard. A transcriber mishears
singing too, so a low line is a place to listen, not proof of a fault.
"""
import difflib
import re
import sys
from pathlib import Path

from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


model = WhisperModel("small.en", device="cpu", compute_type="int8")
for name in sys.argv[1:]:
    path = Path(name).resolve()
    if path.name.startswith("._"):
        continue
    lines = [l for l in (ROOT / "lyrics" / f"{path.parent.name}.txt").read_text().splitlines()
             if l.strip() and not l.startswith("[")]
    written, owner = [], []
    for i, line in enumerate(lines):
        for w in words(line):
            written.append(w)
            owner.append(i)
    segments, info = model.transcribe(str(path), language="en")
    heard_text = " ".join(s.text.strip() for s in segments)
    hit = [False] * len(written)
    for a, _, size in difflib.SequenceMatcher(None, written, words(heard_text), False).get_matching_blocks():
        for k in range(a, a + size):
            hit[k] = True
    print(f"\n{path.parent.name}/{path.name}: {info.duration:.0f} s, "
          f"{100 * sum(hit) / len(hit):.0f}% of words heard")
    for i, line in enumerate(lines):
        mine = [h for h, o in zip(hit, owner) if o == i]
        if sum(mine) * 2 < len(mine):
            print(f"  listen for: {line}")
    path.with_suffix(".heard.txt").write_text(heard_text + "\n")
