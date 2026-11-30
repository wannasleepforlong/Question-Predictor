"""Stage 3: syllabus mapping + question-family annotation.

Each question -> primary topic (+ secondary topics), skill, format band, family_id.
Mapper = weighted keyword evidence (taxonomy.TOPICS) + MiniLM embedding similarity to topic
descriptions, restricted to topics in the official syllabus scope of the exam year.

family_id = <topic_id>|<format_band>   e.g.  C12.SERIES_PARALLEL|short
"""
import os, re, json
import numpy as np
from taxonomy import TOPICS, CHAPTERS, in_scope

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPIC_IDS = list(TOPICS)
_COMPILED = {k: [(re.compile(p, re.I), w) for p, w in v[1]] for k, v in TOPICS.items()}

SKILLS = [  # (skill, regex) - first match wins, ordered from most to least specific
    ("numerical", r"\bcalculate|\bfind the (value|resistance|current|power|focal|image|magnification|energy|cost|distance|height|size)|\bcompute|\d+\s?(cm|ohm|Ω|v\b|a\b|w\b|kwh|m\b)"),
    ("diagram", r"\bdraw|ray diagram|labelled diagram|diagram (to|showing)|sketch|label the"),
    ("equation", r"chemical equation|balanced equation|write the equation|equations? for"),
    ("reasoning", r"give reasons?|why\b|justify|account for|explain why"),
    ("compare", r"differentiate|distinguish|difference between|compare"),
    ("assertion_reason", r"Assertion\s*\(A\)"),
    ("experiment", r"\bstudent\b|experiment|activity|test tube|laboratory|observ"),
    ("define_state", r"\bdefine|\bstate\b|what is meant|what are|what is|\bname\b|\blist\b|\bwrite\b"),
]

BAND = {"mcq": "objective", "assertion_reason": "objective", "vsa": "objective",
        "short_2": "short", "short_3": "short", "long_5": "long", "case_based": "case"}


def keyword_scores(text):
    s = np.zeros(len(TOPIC_IDS))
    for i, k in enumerate(TOPIC_IDS):
        for rx, w in _COMPILED[k]:
            n = len(rx.findall(text))
            if n:
                s[i] += w * (1 + 0.25 * min(n - 1, 3))
    return s


_model = None
def embed(texts):
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _model.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False)


def topic_texts():
    out = []
    for k in TOPIC_IDS:
        desc, pats = TOPICS[k]
        words = " ".join(re.sub(r"[\\()?|.*+\[\]{}^$]", " ", p) for p, _ in pats[:8])
        out.append(f"{CHAPTERS[k[:3]]}: {desc}. {words}")
    return out


def skill_of(text):
    for name, rx in SKILLS:
        if re.search(rx, text, re.I):
            return name
    return "explain"


def label_all(questions, alpha=6.0):
    texts = [q["text"][:1200] for q in questions]
    E = embed(texts)
    T = embed(topic_texts())
    sims = E @ T.T                                  # cosine similarity
    out = []
    for q, sim in zip(questions, sims):
        kw = keyword_scores(q["text"])
        mask = np.array([in_scope(k, q["year"]) for k in TOPIC_IDS])
        score = kw + alpha * np.clip(sim - 0.15, 0, None)
        score = np.where(mask, score, -1e9)
        order = np.argsort(-score)
        top = TOPIC_IDS[order[0]]
        secondary = [TOPIC_IDS[j] for j in order[1:4] if kw[j] >= 3 and score[j] >= 0.6 * score[order[0]]
                     and TOPIC_IDS[j][:3] != top[:3] or (kw[j] >= 4 and score[j] >= 0.75 * score[order[0]] and TOPIC_IDS[j] != top)]
        conf = float(score[order[0]] - score[order[1]])
        band = BAND.get(q["format"], "short")
        r = dict(q)
        r.update(topic_id=top, chapter_id=top[:3], secondary_topics=secondary, skill=skill_of(q["text"]),
                 band=band, family_id=f"{top}|{band}", map_margin=round(conf, 2), kw_max=float(kw.max()),
                 annotator="auto-mapper-v1", scope=q["year"])
        out.append(r)
    return out


def use_taxonomy(subject):
    """Switch to a Class 12 subject taxonomy ('phy12', 'chem12', 'bio12')."""
    global TOPICS, CHAPTERS, in_scope, TOPIC_IDS, _COMPILED
    import importlib
    mod = importlib.import_module({"phy12": "tax_phy12", "chem12": "tax_chem12", "bio12": "tax_bio12"}[subject])
    TOPICS, CHAPTERS, in_scope = mod.TOPICS, mod.CHAPTERS, mod.in_scope
    TOPIC_IDS = list(TOPICS)
    _COMPILED = {k: [(re.compile(p, re.I), w) for p, w in v[1]] for k, v in TOPICS.items()}


def main(subject=None):
    ddir = os.path.join(ROOT, "data") if subject is None else os.path.join(ROOT, "data", subject)
    if subject is not None:
        use_taxonomy(subject)
    qs = [json.loads(l) for l in open(os.path.join(ddir, "questions.jsonl"), encoding="utf-8")]
    sq = os.path.join(ddir, "sqp_questions.jsonl")
    if os.path.exists(sq):
        qs += [json.loads(l) for l in open(sq, encoding="utf-8")]
    lab = label_all(qs)
    with open(os.path.join(ddir, "questions_labelled.jsonl"), "w", encoding="utf-8") as fh:
        for r in lab:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    from collections import Counter
    c = Counter(r["chapter_id"] for r in lab)
    print({k: c[k] for k in sorted(c)})
    print("low-evidence (kw<2):", sum(r["kw_max"] < 2 for r in lab), "of", len(lab))


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
