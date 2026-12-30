"""Writes people.md, firms.md and papers.md from data/*.jsonl. Run: python3 tools/pages.py"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
rows = lambda n: [json.loads(l) for l in open(R / "data" / (n + ".jsonl"), encoding="utf-8")]
cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
HEAD = "<!-- written by tools/pages.py from data/{0}.jsonl; change the data, not this page -->\n# {1}\n\n{2}\n"
WEIGHT = {3: "Weight 3: changed a decision of ours", 2: "Weight 2: useful, some of it used", 1: "Weight 1: good to know"}

def page(name, title, intro, head, line, data):
    out = [HEAD.format(data, title, intro)]
    for w in (3, 2, 1):
        part = [d for d in rows(data) if d["weight"] == w]
        out.append(f"\n## {WEIGHT[w]} ({len(part)})\n\n{head}\n" + "".join(line(d) for d in part))
    (R / name).write_text("".join(out), encoding="utf-8")

row = lambda *c: "| " + " | ".join(cell(x) for x in c) + " |\n"
link = lambda text, url: f"[{cell(text)}]({url})"

page("people.md", "People", "Only what they say in public about building software. The role is the one a source states. Weight is about us, not about them.",
     "| Who | Role | Stands for | What we took | Why this weight | How sure |\n|---|---|---|---|---|---|",
     lambda d: row(link(d["name"], d["link"]) + (" " + d["handle"] if d["handle"] and d["handle"].strip("@") not in d["name"] else ""),
                   d["role"], d["stands_for"], d["took"], d["why"], d["sure"]), "people")
page("firms.md", "Firms and open source projects", "The link goes to the text that says most to us, not to the home page.",
     "| Who | Kind | Stands for | What we took | Why this weight | How sure |\n|---|---|---|---|---|---|",
     lambda d: row(link(d["name"], d["link"]), d["kind"], d["stands_for"], d["took"], d["why"], d["sure"]), "firms")
page("papers.md", "Papers, articles, talks, code and posts", "Claims are the authors' own unless it says otherwise. Limits of each source stand in data/sources.jsonl.",
     "| Source | Date | Claim | Numbers | Measured or said | What we took |\n|---|---|---|---|---|---|",
     lambda d: row(link(d["title"], d["link"]) + "<br>" + cell(d["who"]) + ", " + d["kind"], d["date"] or "no date",
                   d["claim"], d["numbers"] or "none", d["basis"] + "; " + d["sure"], d["took"]), "sources")
