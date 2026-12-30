"""Checks the data, the links' form and what must never be in here. Run: python3 tools/check.py"""
import hashlib, json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
NEED = {"sources": "id kind title who date link claim numbers basis limits topics took weight sure read_on".split(),
        "people": "name handle role firm stands_for link took weight why sure".split(),
        "firms": "name kind stands_for link took weight why sure".split()}
bad, count = [], {}
for name, keys in NEED.items():
    seen = set()
    for i, l in enumerate(open(R / "data" / (name + ".jsonl"), encoding="utf-8"), 1):
        where = f"data/{name}.jsonl:{i}"
        try:
            d = json.loads(l)
        except ValueError as e:
            bad.append(f"{where} is not JSON: {e}"); continue
        if set(d) != set(keys): bad.append(f"{where} wrong fields: {sorted(set(d) ^ set(keys))}")
        if d.get("weight") not in (1, 2, 3): bad.append(f"{where} weight must be 1, 2 or 3")
        if not re.fullmatch(r"https://[^\s|()]+", d.get("link", "")): bad.append(f"{where} link: {d.get('link')!r}")
        if not re.fullmatch(r"(\d{4}(-\d\d(-\d\d)?)?)?", d.get("date", "")): bad.append(f"{where} date: {d['date']!r}")
        for t in d.get("topics", []):
            if t != "machines" and not (R / "topics" / (t + ".md")).exists(): bad.append(f"{where} no page for topic {t}")
        key = d.get("id") or d.get("name")
        if key in seen: bad.append(f"{where} double: {key}")
        seen.add(key)
    count[name] = len(seen)
# Words of your own that must never get in: one sha256 (first 16 characters) per line in tools/forbidden.txt. That file stays on your machine.
# Add one: python3 -c "import hashlib;print(hashlib.sha256(b'word in small letters').hexdigest()[:16])" >> tools/forbidden.txt
LOCAL = R / "tools" / "forbidden.txt"
FORBIDDEN = set(LOCAL.read_text().split()) if LOCAL.exists() else set()
SHAPES = {"e-mail": r"[\w.+-]+@[\w-]+\.[a-z]{2,}\b", "server address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "private path": r"/(?:Users|home|srv|root)/\w",
          "wallet or key": r"(?<![\w/=-])(?=\w*\d)(?=\w*[a-z])(?=\w*[A-Z])[1-9A-HJ-NP-Za-km-z]{32,88}(?![\w-])",
          "secret": r"\b(?:sk|ghp|gho|xox[bp]|AKIA)[-_A-Za-z0-9]{16,}|PRIVATE KEY"}
files = [p for p in subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=R, capture_output=True, text=True, check=True).stdout.split("\0") if p]
for f in files:
    raw = f.startswith("grok/") and f.endswith(".txt")
    for i, l in enumerate(open(R / f, encoding="utf-8"), 1):
        if f != "tools/forbidden.txt" and any(hashlib.sha256(w.encode()).hexdigest()[:16] in FORBIDDEN for w in re.findall(r"[a-z0-9]+", l.lower())):
            bad.append(f"{f}:{i} holds a forbidden name")
        for what, shape in SHAPES.items():
            if re.search(shape, l) and f != "tools/check.py": bad.append(f"{f}:{i} looks like: {what}")
        if not raw and re.search("[\u2013\u2014]", l): bad.append(f"{f}:{i} has a long dash")
print("\n".join(bad) if bad else f"good: {count}, {len(files)} files")
sys.exit(bool(bad))
