"""Stage 2 for Class 12 Physics/Chemistry/Biology.

Reuses the bilingual block segmenter from segment.py. Marks and format come from each paper's own
General Instructions, parsed into (first_q, last_q, marks, is_case) ranges. Printed marks are the fallback.
Also segments the official SQPs (single-column English layout).
Output: data/<subject>/questions.jsonl
"""
import os, re, json, glob, sys
from collections import Counter
import fitz
import segment as S

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "eighteen": 18, "twenty": 20}
SQP_FILES = {2020: "2019_20", 2023: "2022_23", 2024: "2023_24", 2025: "2024_25", 2026: "2025_26"}
SUBJ_NAME = {"phy12": "Physics", "chem12": "Chemistry", "bio12": "Biology"}


def norm(t):
    t = re.sub(r"[^\x00-\x7F]+", " ", t)
    t = re.sub(r"<[^>]+>|[*#]", " ", t)
    t = re.sub(r"\s+", " ", t)
    for w, n in WORDS.items():
        t = re.sub(r"\b" + w + r"\b", str(n), t, flags=re.I)
    return t


def parse_blueprint(raw):
    t = norm(raw)
    i = t.lower().find("general instruction")
    if i < 0:
        return None, None
    seg = t[i:i + 2200]
    seg = re.split(r"SECTION\s*[-:]?\s*A\b(?!\s*(:|contains|has|questions|q\.))", seg)[0] if False else seg
    nq = re.search(r"(?:contains|comprises|consists of|there are)\s*(?:total\s*)?(\d{2})\s*questions", seg, re.I)
    nq = int(nq.group(1)) if nq else None
    ranges = []
    for m in re.finditer(r"(?:Q(?:uestions?)?\.?\s*(?:No|Nos|numbers?|number|no)?\.?\s*)(\d{1,2})\s*(?:to|-|–)\s*(\d{1,2})(.{0,170}?)(\d)\s*marks?", seg, re.I):
        a, b, mid, mk = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
        if a <= b <= 40 and 1 <= mk <= 5:
            ranges.append((a, b, mk, bool(re.search(r"case|value|source|passage", mid + m.group(0), re.I))))
    for m in re.finditer(r"(?:Q(?:uestion)?\.?\s*(?:No|number|no)?\.?\s*)(\d{1,2})\s+(?:is|are)\s+(.{0,80}?)(\d)\s*marks?", seg, re.I):
        a, mid, mk = int(m.group(1)), m.group(2), int(m.group(3))
        if not any(r[0] <= a <= r[1] for r in ranges):
            ranges.append((a, a, mk, bool(re.search(r"case|value|source", mid, re.I))))
    for m in re.finditer(r"(?:Q(?:uestions?)?\.?\s*(?:No|Nos|numbers?|no)?\.?\s*)(\d{1,2})\s*(?:and|&)\s*(\d{1,2})(.{0,120}?)(\d)\s*marks?", seg, re.I):
        a, b, mid, mk = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
        if a < b and not any(r[0] <= a <= r[1] for r in ranges):
            ranges.append((a, b, mk, bool(re.search(r"case|value|source", mid + m.group(0), re.I))))
    covered = sum(b - a + 1 for a, b, _, _ in ranges)
    if not ranges or (nq and covered < 0.6 * nq):
        # count style: "Section A contains 5 questions of 1 mark each ... 1 value based question of 4 marks"
        cnt = []
        for m in re.finditer(r"(\d{1,2})\s+((?:value[- ]based|case[- ]based|case study based|very short answer|short answer|long answer|\w+[- ]?\w*)\s+)?(?:type\s*-?I*\s*)?questions?\s+(?:of|carrying)\s+(\d)\s*marks?", seg, re.I):
            cnt.append((int(m.group(1)), int(m.group(3)), bool(re.search(r"case|value", m.group(0), re.I))))
        for m in re.finditer(r"(?:has|contains)\s+(?:a|1)\s+(case[- ]based|value[- ]based)\s+question\s+of\s+(\d)\s*marks?", seg, re.I):
            cnt.append((1, int(m.group(2)), True))
        if cnt:
            ranges, q = [], 1
            for n, mk, cs in cnt:
                ranges.append((q, q + n - 1, mk, cs)); q += n
    ranges = sorted(set(ranges))
    return (ranges or None), nq


def marks_for(ranges, qno):
    for a, b, mk, cs in ranges or []:
        if a <= qno <= b:
            return mk, cs
    return None, False


def fmt_of(marks, is_case, text):
    if re.search(r"Assertion\s*\(A\)\s*:", text):
        return "assertion_reason"
    if marks == 1:
        return "mcq" if re.search(r"\(A\).{0,250}\(B\)|\(a\).{0,200}\(b\).{0,200}\(c\)", text) else "vsa"
    if is_case or marks == 4:
        return "case_based"
    return {2: "short_2", 3: "short_3", 5: "long_5"}.get(marks, "short_3")


def segment_papers(subj):
    tdir = os.path.join(ROOT, "data", "text12", subj)
    man = json.load(open(os.path.join(tdir, "_manifest.json")))
    out, report = [], []
    for f in sorted(glob.glob(os.path.join(tdir, "*.md"))):
        pid = os.path.basename(f)[:-3]
        year, kind = int(pid[:4]), pid.split("_")[1]
        raw = open(f, encoding="utf-8").read()
        ranges, nq = parse_blueprint(raw)
        qs = S.segment(f)
        n = max((q["qno"] for q in qs), default=0)
        if nq:
            qs = [q for q in qs if q["qno"] <= nq]
        tot = 0
        for q in qs:
            mk, cs = marks_for(ranges, q["qno"])
            if mk is None:
                toks = q["marks_tokens"]
                mk = toks[0] if toks else (1 if len(q["text"]) < 200 else 3)
            tot += mk
            out.append(dict(question_id=f"{pid}_Q{q['qno']:02d}", paper_id=pid, year=year, kind=kind, qno=q["qno"],
                            marks=mk, format=fmt_of(mk, cs, q["text"]), text=q["text"], subject=subj,
                            extractor=man.get(pid, {}).get("extractor")))
        miss = sorted(set(range(1, (nq or n) + 1)) - {q["qno"] for q in qs})
        report.append((pid, len(qs), nq, len(miss), tot, bool(ranges)))
    return out, report


def segment_sqps(subj):
    out = []
    for year, tag in SQP_FILES.items():
        p = os.path.join(ROOT, "data", "raw12", "sqp", f"sqp_{SUBJ_NAME[subj]}_{tag}.pdf")
        if not os.path.exists(p):
            continue
        L = [l.strip() for pg in fitz.open(p) for l in pg.get_text().splitlines() if l.strip()]
        raw = "\n".join(L)
        ranges, nq = parse_blueprint(raw)
        start = next((i for i, l in enumerate(L) if re.match(r"^(SECTION|Section)\s*[-–:]?\s*A\b", l)), 0)
        qs, cur, nxt = [], None, 1
        for l in L[start:]:
            m = re.match(r"^(?:Q\.?\s*)?(\d{1,2})\s*[.)]?\s*(.*)$", l)
            if m and int(m.group(1)) == nxt and (m.group(2) == "" or not re.match(r"^\d", m.group(2))):
                cur = dict(qno=nxt, lines=[m.group(2)] if m.group(2) else []); qs.append(cur); nxt += 1
            elif cur is not None:
                cur["lines"].append(l)
        for q in qs:
            if nq and q["qno"] > nq:
                break
            text = re.sub(r"\s+", " ", " ".join(x for x in q["lines"] if not re.fullmatch(r"[1-5]|Marks|Page \d+.*", x))).strip()
            text = re.split(r"SECTION\s*[-–]?\s*[BCDE]\b|Section\s*[-–]\s*[BCDE]\b", text)[0].strip()
            mk, cs = marks_for(ranges, q["qno"])
            if mk is None:
                toks = [int(x) for x in q["lines"] if re.fullmatch(r"[1-5]", x)]
                mk = toks[0] if toks else 3
            out.append(dict(question_id=f"{year}_sqp_Q{q['qno']:02d}", paper_id=f"{year}_sqp", year=year, kind="sqp",
                            qno=q["qno"], marks=mk, format=fmt_of(mk, cs, text), text=text, subject=subj, extractor="pymupdf"))
    return out


def main(subjects):
    for subj in subjects:
        qs, rep = segment_papers(subj)
        sq = segment_sqps(subj)
        od = os.path.join(ROOT, "data", subj); os.makedirs(od, exist_ok=True)
        with open(os.path.join(od, "questions.jsonl"), "w", encoding="utf-8") as fh:
            for r in qs + sq:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        with open(os.path.join(od, "segment_report.txt"), "w") as fh:
            for r in rep:
                fh.write(" ".join(map(str, r)) + "\n")
        bad = [r for r in rep if r[3] > 0 or not r[5]]
        mt = Counter(r[4] for r in rep)
        print(subj, "papers", len(rep), "questions", len(qs), "| sqp", Counter(q["year"] for q in sq),
              "| papers with missing q or no blueprint:", len(bad), "| marks totals:", dict(mt.most_common(6)))
        for r in bad[:8]:
            print("   ", r)


if __name__ == "__main__":
    main(sys.argv[1:] or ["phy12", "chem12", "bio12"])
