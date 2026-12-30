"""Search everything here. Run: python3 find.py WORDS    (all words must be in the entry or line)"""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent
words = [w.lower() for w in sys.argv[1:]]
if not words:
    sys.exit(__doc__)
hit = lambda t: all(w in t.lower() for w in words)
n = 0
for name in ("sources", "people", "firms"):
    for l in open(R / "data" / (name + ".jsonl"), encoding="utf-8"):
        d = json.loads(l)
        if hit(" ".join(map(str, d.values()))):
            n += 1
            print(f"[{name}, weight {d['weight']}] {d.get('title') or d['name']} ({d.get('who') or d.get('firm') or d.get('kind')}) {d.get('date', '')}")
            print(f"    {d.get('claim') or d['stands_for']}\n    took: {d['took']}\n    {d['link']}")
for p in sorted(R.rglob("*")):
    if p.suffix in (".md", ".txt") and p.name not in ("people.md", "firms.md", "papers.md"):
        for i, l in enumerate(open(p, encoding="utf-8"), 1):
            if hit(l):
                n += 1
                print(f"[page] {p.relative_to(R)}:{i}  {l.strip()[:220]}")
print(n, "found")
