"""Convert paper.tex into a GitHub-readable Markdown file.

Run from the paper folder: python3 scripts/make_markdown.py
Handles only the LaTeX this paper uses: sections, abstract, natbib citations,
references to sections/figures/tables, the two tabularx tables, figures and quotes.
"""
import re
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = open(os.path.join(ROOT, "paper.tex"), encoding="utf-8").read()
BIB = open(os.path.join(ROOT, "references.bib"), encoding="utf-8").read()
OUT = os.path.join(ROOT, "internet-oligopoly-retrospective.md")
PDF = "Is-the-Internet-an-Oligopoly-Seven-Year-Retrospective.pdf"


def unlatex(s):
    rep = [(r"\{\\c\{c\}\}", "ç"), (r"\{\\\"o\}", "ö"), (r"\{\\\"a\}", "ä"), (r"\{\\v\{s\}\}", "š"),
           (r"\\'e", "é"), (r"\{\\'e\}", "é")]
    for a, b in rep:
        s = re.sub(a, b, s)
    s = s.replace("{", "").replace("}", "")
    return s


# ---- bibliography
entries = {}
for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", BIB, re.S):
    typ, key, body = m.group(1), m.group(2).strip(), m.group(3)
    f = {}
    for fm in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|\d+)", body):
        v = fm.group(2)
        f[fm.group(1).lower()] = unlatex(v[1:-1] if v.startswith("{") else v)
    f["_type"] = typ
    entries[key] = f


def surnames(key):
    a = entries[key]["author"]
    names = [x.strip() for x in a.split(" and ")]
    sn = [n if n in CORPORATE else (n.split(",")[0].strip() if "," in n else n.split()[-1]) for n in names]
    if len(sn) == 1:
        return sn[0]
    if len(sn) == 2:
        return f"{sn[0]} and {sn[1]}"
    return f"{sn[0]} et al."


def citet(keys):
    return "; ".join(f"{surnames(k)} ({entries[k]['year']})" for k in keys.split(","))


def citep(keys):
    return "(" + "; ".join(f"{surnames(k)}, {entries[k]['year']}" for k in keys.split(",")) + ")"


CORPORATE = {"Stigler Committee on Digital Platforms"}
CITED = set()
for _m in re.finditer(r"\\cite[tp]?(?:\[[^\]]*\])*\{([^}]*)\}", TEX):
    CITED.update(x.strip() for x in _m.group(1).split(","))

# ---- labels
labels = {}
sec = 0
_main, _, _app = TEX.partition("\\appendix")
for m in re.finditer(r"\\section\{[^}]*\}\\label\{([^}]*)\}", _main):
    sec += 1
    labels[m.group(1)] = str(sec)
for i, m in enumerate(re.finditer(r"\\section\{[^}]*\}\\label\{([^}]*)\}", _app)):
    labels[m.group(1)] = "ABCDEFG"[i]
for i, m in enumerate(re.finditer(r"\\label\{(fig:[^}]*)\}", TEX), 1):
    labels[m.group(1)] = str(i)
for i, m in enumerate(re.finditer(r"\\label\{(tab:[^}]*)\}", TEX), 1):
    labels[m.group(1)] = str(i)


def _notes(a, b):
    # natbib: one optional argument is a post-note; two are pre-note and post-note
    if b is None:
        return "", (a or "")
    return a, b


def citet_opt(m):
    pre, post = _notes(m.group(1), m.group(2))
    k = m.group(3)
    post = post.replace("~", " ").replace("--", "\u2013")
    return f"{surnames(k)} ({entries[k]['year']}{', ' + post if post else ''})"


def citep_opt(m):
    pre, post = _notes(m.group(1), m.group(2))
    k = m.group(3)
    post = post.replace("~", " ").replace("--", "\u2013")
    return f"({pre + ' ' if pre else ''}{surnames(k)}, {entries[k]['year']}{', ' + post if post else ''})"


def inline(s):
    s = re.sub(r"\\citet\[([^\]]*)\](?:\[([^\]]*)\])?\{([^},]*)\}", citet_opt, s)
    s = re.sub(r"\\citep\[([^\]]*)\](?:\[([^\]]*)\])?\{([^},]*)\}", citep_opt, s)
    s = re.sub(r"\\citet\{([^}]*)\}", lambda m: citet(m.group(1)), s)
    s = re.sub(r"\\citep\{([^}]*)\}", lambda m: citep(m.group(1)), s)
    s = re.sub(r"\\ref\{([^}]*)\}", lambda m: labels.get(m.group(1), "?"), s)
    s = s.replace("~", " ")
    s = re.sub(r"\\emph\{([^}]*)\}", r"*\1*", s)
    s = s.replace("``", "\u201c").replace("''", "\u201d").replace("`", "\u2018")
    s = s.replace("\\dots\\ ", "\u2026 ").replace("\\dots", "\u2026")
    s = s.replace("\\%", "%").replace("\\&", "&").replace("\\$", "$")
    s = re.sub(r"\$\s*-\s*([0-9.]+)(%?)\s*\$", "\u2212\\1\\2", s)
    s = re.sub(r"\$\+([0-9.]+)(%?)\$", "+\\1\\2", s)
    s = re.sub(r"\$([0-9.]+)\$", "\\1", s)
    s = re.sub(r"\$10\^\{(\d+)\}\$", "10<sup>\\1</sup>", s)
    s = s.replace("v.\\ ", "v. ").replace("Va.\\ ", "Va. ").replace("D.\\ ", "D. ")
    s = s.replace("Cr\\'emer", "Crémer")
    s = re.sub(r"(?<=\d)--(?=\d)", "\u2013", s).replace("Microsoft--OpenAI", "Microsoft\u2013OpenAI")
    s = s.replace("\\quad ", "\u2003\u2003").replace("\\quad", "\u2003\u2003")
    s = s.replace("\\\\", " ").replace("\\ ", " ")
    return s


def table(block):
    cap = re.search(r"\\caption\{(.*)\}\\label", block, re.S).group(1)
    body = block.split("\\midrule", 1)[1].split("\\bottomrule")[0].replace("\\midrule", "")
    headr = block.split("\\toprule")[1].split("\\midrule")[0]
    rows = [r.strip() for r in body.split("\\\\") if r.strip()]
    h = [inline(c.strip()) for c in headr.replace("\\\\", "").split("&")]
    out = ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)]
    for r in rows:
        mc = re.match(r"\\multicolumn.*\\emph\{([^}]*)\}", r, re.S) if r.startswith("\\multicolumn") else None
        if mc:
            label = inline(mc.group(1))
            out.append("| **" + label + "** |" + " |" * (len(h) - 1))
            continue
        out.append("| " + " | ".join(inline(c.strip()) for c in r.split("&")) + " |")
    lab = re.search(r"\\label\{(tab:[^}]*)\}", block).group(1)
    return "\n".join(out) + f"\n\n*Table {labels[lab]}: {inline(cap)}*\n"


def figure(block):
    path = re.search(r"\\includegraphics\[[^\]]*\]\{([^}]*)\}", block).group(1).replace(".pdf", ".png")
    cap = re.search(r"\\caption\{(.*?)\}\\label", block, re.S).group(1)
    lab = re.search(r"\\label\{(fig:[^}]*)\}", block).group(1)
    return f"![Figure {labels[lab]}]({path})\n\n*Figure {labels[lab]}: {inline(cap)}*\n"


doc = TEX.split("\\begin{document}")[1].split("\\bibliographystyle")[0]
appendix = TEX.split("\\appendix")[1].split("\\end{document}")[0] if "\\appendix" in TEX else ""
abstract = doc.split("\\begin{abstract}")[1].split("\\end{abstract}")[0].strip()
body = doc.split("\\end{abstract}")[1]
body = re.sub(r"\\begin\{table\}.*?\\end\{table\}", lambda m: table(m.group(0)), body, flags=re.S)
body = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", lambda m: figure(m.group(0)), body, flags=re.S)
secn = [0, 0]


def heading(m):
    level, title = m.group(1), m.group(2)
    if level == "section":
        secn[0] += 1
        secn[1] = 0
        return f"## {secn[0]}. {inline(title)}"
    secn[1] += 1
    return f"### {inline(title)}"


body = re.sub(r"\\(section|subsection)\{([^}]*)\}(\\label\{[^}]*\})?", heading, body)
body = inline(body)
appendix = re.sub(r"\\begin\{table\}.*?\\end\{table\}", lambda m: table(m.group(0)), appendix, flags=re.S)
_app_n = [0]


def app_heading(m):
    _app_n[0] += 1
    return f"## Appendix {'ABCDEFG'[_app_n[0] - 1]}. {inline(m.group(1))}"


appendix = inline(re.sub(r"\\section\{([^}]*)\}(\\label\{[^}]*\})?", app_heading, appendix))

prim = TEX.split("\\subsection*{Primary documents and data}")[1].split("\\appendix")[0].split("\\end{document}")[0]


def ref_line(k):
    e = entries[k]
    def short(n):
        n = n.strip()
        if n in CORPORATE:
            return n
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
        else:
            first, last = " ".join(n.split()[:-1]), n.split()[-1]
        ini = " ".join(w[0] + "." for w in first.replace("-", " ").split() if w and w[0].isalpha())
        return f"{last}, {ini}" if ini else last
    names = [short(n) for n in e["author"].split(" and ")]
    auth = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    title = e["title"].replace("--", "\u2013").replace("`", "\u2018").replace("'.", "\u2019.")
    title = title[:-1] + "\u2019" if title.endswith("'") else title
    parts = [f"{auth} ({e['year']}). {title}."]
    venue = e.get("journal") or e.get("booktitle") or e.get("howpublished") or e.get("institution") or e.get("publisher")
    if venue:
        v = venue
        if e.get("type"):
            v = f"{e['type']} {e['number']}, {venue}" if e.get("number") else f"{e['type']}, {venue}"
            e = dict(e); e.pop("number", None)
        if e.get("volume"):
            v += f" {e['volume']}"
        if e.get("number"):
            e["number"] = str(e["number"]).replace("--", "\u2013")
            v += f"({e['number']})" if e.get("volume") else f" {e['number']}"
        if e.get("pages"):
            v += f": {e['pages'].replace('--', '–')}"
        parts.append(f"*{v}*.")
    if e.get("doi"):
        parts.append(f"https://doi.org/{e['doi']}")
    elif e.get("url"):
        parts.append(e["url"])
    return " ".join(parts)


refs = sorted([k for k in entries if k in CITED], key=lambda k: (entries[k]["author"].split(",")[0].split()[-1] if "," not in entries[k]["author"].split(" and ")[0] else entries[k]["author"].split(",")[0], entries[k]["year"]))
out = [f"# Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis\n",
       f"*Stefano Restelli · December 2026 · [PDF]({PDF})*\n",
       "## Abstract\n", inline(abstract) + "\n", body.strip() + "\n",
       "## References\n"] + [f"- {ref_line(k)}" for k in refs] + ["\n### Primary documents and data\n", inline(prim.strip()) + "\n", appendix.strip()]
text = "\n".join(out)
text = re.sub(r"\n{3,}", "\n\n", text)
text = text.replace("``", "\u201c").replace("''", "\u201d")
open(OUT, "w", encoding="utf-8").write(text + "\n")
print("wrote", OUT)
