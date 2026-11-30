"""Official CBSE Sample Question Papers (SQP) as pre-exam evidence.

The SQP for session (t-1)-(t) is published ~July/September of year t-1, i.e. before the exam in
year t, so it is legitimately available to the forecast for year t (proposal section 2.1).
Layout: single column, question number on its own line, marks on their own line after the text.
Output: data/sqp_questions.jsonl  (kind = "sqp", year = exam year it precedes)
"""
import os, re, json
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {2020: "sqp_2019_20.pdf", 2023: "sqp_2022_23.pdf", 2024: "sqp_2023_24.pdf",
         2025: "sqp_2024_25.pdf", 2026: "sqp_2025_26.pdf"}
BP = {2020: [(1, 14, 1), (15, 24, 3), (25, 30, 5)]}
BP_39 = [(1, 20, 1), (21, 26, 2), (27, 33, 3), (34, 36, 5), (37, 39, 4)]


def segment(path, year):
    L = [l.strip() for p in fitz.open(path) for l in p.get_text().splitlines() if l.strip()]
    start = next(i for i, l in enumerate(L) if re.match(r"^(SECTION|Section)\s*[-–]?\s*A", l))
    qs, cur, nxt = [], None, 1
    for l in L[start:]:
        m = re.match(r"^(?:Q\.?\s*)?(\d{1,2})\s*[.)]?\s*(.*)$", l)
        if m and int(m.group(1)) == nxt and (m.group(2) == "" or not re.match(r"^\d", m.group(2))):
            cur = dict(qno=nxt, lines=[m.group(2)] if m.group(2) else []); qs.append(cur); nxt += 1
            if nxt > 39:
                nxt = 99
        elif cur is not None:
            cur["lines"].append(l)
    out = []
    for q in qs:
        text = re.sub(r"\s+", " ", " ".join(x for x in q["lines"] if not re.fullmatch(r"[1-5]|Marks|Page \d+.*", x))).strip()
        text = re.split(r"\*Please note|Section\s*[-–]\s*[BCDE]\b|SECTION\s*[-–]?\s*[BCDE]\b", text)[0].strip()
        bp = BP.get(year, BP_39)
        marks = next((mk for a, b, mk in bp if a <= q["qno"] <= b), None)
        if year == 2026:   # subject-sectioned format: marks are printed after each question
            toks = [int(x) for x in q["lines"] if re.fullmatch(r"[1-5]", x)]
            tot = [int(x) for l in q["lines"] for x in re.findall(r"=\s*([1-5])(?!\d)", l)]
            marks = tot[0] if tot else (toks[0] if toks else 3)
        is_ar = bool(re.search(r"Assertion\s*\(A\)\s*:", text))
        is_mcq = bool(re.search(r"(^|\s)\(?A[.)]\s.{0,200}(^|\s)\(?B[.)]\s|\(a\).{0,150}\(b\).{0,150}\(c\)", text)) and marks == 1
        case = marks == 4
        fmt = "assertion_reason" if is_ar else "mcq" if is_mcq else "case_based" if case else \
            {1: "vsa", 2: "short_2", 3: "short_3", 5: "long_5"}.get(marks, "short_3")
        out.append(dict(question_id=f"{year}_sqp_Q{q['qno']:02d}", paper_id=f"{year}_sqp", year=year, kind="sqp",
                        qno=q["qno"], marks=marks, format=fmt, text=text, extractor="pymupdf"))
    return out


def main():
    allq = []
    for y, f in FILES.items():
        qs = segment(os.path.join(ROOT, "data", "raw", "sqp", f), y)
        print(y, len(qs), "questions, marks =", sum(q["marks"] or 0 for q in qs))
        allq += qs
    with open(os.path.join(ROOT, "data", "sqp_questions.jsonl"), "w", encoding="utf-8") as fh:
        for q in allq:
            fh.write(json.dumps(q, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
