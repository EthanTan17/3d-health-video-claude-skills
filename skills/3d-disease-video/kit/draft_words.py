"""draft_words.py (med kit v0.1) - placeholder word timings from script.txt, BEFORE any voice exists.

    python3 draft_words.py script.txt <id|en> [out=words.json]

Writes words.json in the same format as audio/align.py, with "draft": true, at the measured kit pace
(Indonesian about 6.3 syllables per second, English about 2.7 words per second) plus short pauses at commas and full stops.
Use it only to block out the scene and take free CPU previews before the credit gate. It must be replaced by the real
words.json from asr.py + align.py before the final previews and the render; scene cues written with T() move with it.
"""
import json, re, sys

src = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else 'id'; out = sys.argv[3] if len(sys.argv) > 3 else 'words.json'
syl = lambda w: max(len(re.findall(r"[aeiouy]+" if lang == 'en' else r"[aiueo]", re.sub(r"[^a-z]", "", w.lower()))), 1)
words, t = [], 0.0
for line in open(src, encoding='utf8'):
    line = line.strip()
    if not line or line.startswith('#') or '|' not in line: continue
    sid, text = line.split('|', 1); toks = [w for w in text.replace(' / ', ' ').split() if re.search(r"[A-Za-z]", w)]
    for w in toks:
        d = (1 / 2.7) if lang == 'en' else syl(w) / 6.3
        clean = re.sub(r"[^A-Za-z-]", "", w)
        words.append([sid, clean, round(t, 2), round(t + d * 0.92, 2)]); t += d
        if re.search(r"[.!?…]$", w): t += 0.30
        elif re.search(r"[,:;]$", w): t += 0.12
dur = round(t, 3)
json.dump({"dur": dur, "draft": True, "words": words}, open(out, 'w', encoding='utf8'), ensure_ascii=False)
print(f'{out}: {len(words)} words, {dur:.1f} s of voice (draft timing, replace with align.py output before rendering)')
