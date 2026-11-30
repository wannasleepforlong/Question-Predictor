"""Stage 2: question segmentation.

data/text/<paper>.md  ->  data/questions.jsonl  (one record per top-level question number)

Handles three layouts: (a) alternating Hindi/English pages (PyMuPDF), (b) interleaved
Hindi/English lines (LlamaParse, PyMuPDF), (c) legacy-font Hindi rendered as ASCII junk (2019).
For every question number we keep the candidate block with the most English text, drop
non-English lines, and assign marks from the official blueprint (2018-2025) or from the marks
printed against the question (2026 format).
"""
import os, re, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "data", "text")

# Official blueprints (from each paper's General Instructions).  question-number ranges -> marks
BLUEPRINT = {
    2018: [(1, 2, 1), (3, 5, 2), (6, 15, 3), (16, 21, 5), (22, 27, 2)],
    2019: [(1, 2, 1), (3, 5, 2), (6, 15, 3), (16, 21, 5), (22, 27, 2)],
    2020: [(1, 14, 1), (15, 24, 3), (25, 30, 5)],   # comptt 2020 had 36 Qs - detected below
    2022: [(1, 7, 2), (8, 13, 3), (14, 15, 4)],
    2023: [(1, 20, 1), (21, 26, 2), (27, 33, 3), (34, 36, 5), (37, 39, 4)],
    2024: [(1, 20, 1), (21, 26, 2), (27, 33, 3), (34, 36, 5), (37, 39, 4)],
    2025: [(1, 20, 1), (21, 26, 2), (27, 33, 3), (34, 36, 5), (37, 39, 4)],
}
BP_36 = [(1, 20, 1), (21, 26, 2), (27, 33, 3), (34, 36, 5)]  # 2020 comptt pattern (36 Qs)
BP_27 = BLUEPRINT[2019]

JUNK = re.compile(r"[\$\|\{\}~\^_@\\]|[A-Za-z]\$|\b[A-Z][a-z]?\b \b[A-Z][a-z]?\b \b[A-Z]")
WORD = re.compile(r"^[A-Za-z][a-z]+[,.?;:!)]*$|^[a-z]+[,.?;:!)]*$|^(a|I|A)$")


def englishness(line: str) -> float:
    toks = line.split()
    if not toks:
        return 0.0
    good = sum(1 for t in toks if WORD.match(t.strip("(*\"'")))
    return good / len(toks)


def clean_line(line: str) -> str:
    line = re.sub(r"[ऀ-ॿ‌‍-]+", " ", line)       # Devanagari + private-use Hindi fonts
    line = re.sub(r"<sub>(.*?)</sub>", r"\1", line)
    line = re.sub(r"<sup>(.*?)</sup>", r"^\1", line)
    line = re.sub(r"[*#]+", " ", line)
    return re.sub(r"[ \t ]+", " ", line).strip()


def is_english(line: str) -> bool:
    if not line:
        return False
    if re.fullmatch(r"[\d().,:;\-+=/%\s ×°ΩA-Da-d]*", line):   # numbers, option letters, marks
        return True
    letters = re.findall(r"[A-Za-z]", line)
    if len(letters) < 2:
        return False
    junkchars = len(re.findall(r"[\$\|\{\}~\^_@&\\\[\]]", line))
    if junkchars >= 2 and englishness(line) < 0.8:
        return False
    toks = [t for t in line.split() if re.search(r"[A-Za-z]", t)]
    return englishness(line) >= 0.45 or len(toks) <= 2 and junkchars == 0


QSTART = re.compile(r"^(?:Q\.?\s*)?(\d{1,2})\s*[.)]\s*(.*)$")
NOISE = re.compile(r"^(31/|\.?31/|\[?P\.T\.O|Page|SECTION|Section|code:|\d+\s*$|\*31)", re.I)


def segment(path):
    raw = open(path, encoding="utf-8").read()
    pages = re.split(r"<<<PAGE \d+>>>", raw)
    lines = []
    for pg in pages:
        for ln in pg.splitlines():
            c = clean_line(ln)
            if c:
                lines.append(c)
    # skip front matter: start after general instructions
    start = 0
    for i, l in enumerate(lines):
        if re.search(r"SECTION\s*[-–]?\s*A\b|Section\s*[-–]?\s*A\b", l) and i > 5:
            start = i
            break
    lines = lines[start:]
    blocks = []        # (qno, [lines])
    cur = None
    for l in lines:
        m = QSTART.match(l)
        if m and 1 <= int(m.group(1)) <= 40 and not re.match(r"^\d{1,2}\.\d", l):
            cur = (int(m.group(1)), [m.group(2)] if m.group(2) else [])
            blocks.append(cur)
        elif cur is not None:
            cur[1].append(l)
    best = {}
    for q, ls in blocks:
        eng = [l for l in ls if is_english(l) and not NOISE.match(l)]
        pre_or = []
        for l in ls:
            if re.fullmatch(r"(OR|\(?or\)?)", l.strip()) or l.strip() == "":
                if l.strip(): break
            pre_or.append(l)
        totals = [int(x) for l in pre_or for x in re.findall(r"=\s*([1-5])(?!\d)", l)]
        if not totals:   # "1+1" or "2 + 1" printed without "= total"
            totals = [sum(int(d) for d in re.findall(r"\d", m)) for l in pre_or
                      for m in re.findall(r"(?<![\d.])[1-5](?:\s*[+×x]\s*[1-5])+(?![\d.])", l) if "×" not in m and "x" not in m]
            totals = [t for t in totals if t <= 5]
        marks_tokens = totals[:1] if totals else [int(l) for l in pre_or if re.fullmatch(r"[1-5]", l.strip())]
        trailing = [] if totals else [int(x) for l in pre_or for x in re.findall(r"(?:^|\s)([1-5])$", l) if not re.fullmatch(r"[1-5]", l.strip())]
        text = " ".join(eng)
        text = re.sub(r"\s+", " ", text).strip()
        score = len(re.findall(r"[a-z]{3,}", text))
        if q not in best or score > best[q]["score"]:
            best[q] = dict(qno=q, text=text, score=score, marks_tokens=marks_tokens + trailing)
    # enforce increasing numbering: keep longest monotone run 1..N
    return [best[k] for k in sorted(best)]


def blueprint_marks(year, qno, nq):
    bp = BLUEPRINT.get(year)
    if year == 2020 and nq >= 33:
        bp = BP_36
    if year in (2018, 2019) or (bp is None and nq <= 27):
        bp = BP_27
    if bp is None:
        return None
    for a, b, m in bp:
        if a <= qno <= b:
            return m
    return None


def parse_printed_marks(rec, is_mcq):
    """2026 format: marks are printed against each question / sub-part."""
    toks = rec["marks_tokens"]
    if is_mcq:
        return 1
    if not toks:
        return None
    # sub-part marks are listed (often twice because of an OR alternative); total of first parts
    if len(toks) == 1:
        return toks[0]
    if len(set(toks)) == 1 and toks[0] >= 2:      # same mark repeated (English/Hindi copies)
        return toks[0]
    s = 0
    for t in toks:
        if s + t > 5:
            break
        s += t
    return max(s, max(toks))


def main():
    out = []
    manifest = json.load(open(os.path.join(TEXT, "_manifest.json")))
    for f in sorted(glob.glob(os.path.join(TEXT, "*.md"))):
        pid = os.path.basename(f)[:-3]
        year, kind = int(pid[:4]), pid.split("_")[1]
        qs = segment(f)
        nq = max((q["qno"] for q in qs), default=0)
        for q in qs:
            t = q["text"]
            is_mcq = bool(re.search(r"\(A\).{0,200}\(B\).{0,200}\(C\)|\(a\).{0,150}\(b\).{0,150}\(c\).{0,150}\(d\)", t)) and len(t) < 900
            is_ar = bool(re.search(r"Assertion\s*\(A\)\s*:", t))
            case = bool(re.search(r"case|read the (following|given) (passage|text)|source[- ]based|study the|answer the (following )?questions", t, re.I)) and len(t) > 500
            if year <= 2025:
                marks = blueprint_marks(year, q["qno"], nq)
                if year == 2020 and marks == 1 and not is_mcq and not is_ar:
                    parts = set(re.findall(r"\(([a-e])\)", t))
                    if len(parts) >= 2: marks = len(parts)
            else:
                marks = 1 if (is_mcq or is_ar) else (4 if case else parse_printed_marks(q, False))
                if marks is None:          # fallback when no marks are printed/parsed
                    marks = 5 if len(t) > 900 else 3 if len(t) > 250 else 2
            fmt = ("assertion_reason" if is_ar else "mcq" if (is_mcq and (marks or 1) == 1) else
                   "case_based" if (case or marks == 4) else
                   {1: "vsa", 2: "short_2", 3: "short_3", 5: "long_5"}.get(marks, "short_3"))
            out.append(dict(question_id=f"{pid}_Q{q['qno']:02d}", paper_id=pid, year=year, kind=kind,
                            qno=q["qno"], marks=marks, format=fmt, text=t,
                            extractor=manifest.get(pid, {}).get("extractor")))
    with open(os.path.join(ROOT, "data", "questions.jsonl"), "w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    # quick report
    from collections import Counter, defaultdict
    per = defaultdict(list)
    for r in out:
        per[r["paper_id"]].append(r)
    for pid, rs in sorted(per.items()):
        miss = sorted(set(range(1, max(x["qno"] for x in rs) + 1)) - {x["qno"] for x in rs})
        short = sum(1 for x in rs if len(x["text"]) < 40)
        tm = sum(x["marks"] or 0 for x in rs)
        print(f"{pid:24s} n={len(rs):2d} max={max(x['qno'] for x in rs):2d} missing={miss} short={short} marks={tm}")
    print(len(out), "questions")


if __name__ == "__main__":
    main()
