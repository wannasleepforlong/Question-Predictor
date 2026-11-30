"""Stage 4-8: temporal forecasting, immutable registry, evaluation, rolling-origin backtest.

Prediction unit  : question family  f = (topic, format band)
Probability      : P(family f appears in a randomly drawn official paper set of year t)
Bank item        : (f, k)  = "the k-th question of family f",  scored by P(N_f >= k)
Candidate wording: retrieved historical question of that family (most central + recent)

Information cutoff for target year t: main papers of years < t and compartment papers of
years < t (released in July, i.e. before the next March exam).  The May-2026 second board
exam is never used as history for the Feb-2026 forecast.
"""
import os, json, hashlib, math, time, itertools
from collections import defaultdict, Counter
import numpy as np
from scipy.optimize import linear_sum_assignment
from taxonomy import TOPICS, in_scope, scope_version

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "forecasts")
YEARS = [2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026]
TARGETS = [2020, 2022, 2023, 2024, 2025, 2026]

# Paper structure known *before* each exam from the official sample paper / blueprint.
BANDS_BY_YEAR = {2018: ["objective", "short", "long"], 2019: ["objective", "short", "long"],
                 2020: ["objective", "short", "long"], 2022: ["short", "case"],
                 2023: ["objective", "short", "long", "case"], 2024: ["objective", "short", "long", "case"],
                 2025: ["objective", "short", "long", "case"], 2026: ["objective", "short", "long", "case"]}
PAPER_SIZE = {2018: 27, 2019: 27, 2020: 30, 2022: 15, 2023: 39, 2024: 39, 2025: 39, 2026: 39}
TOPIC_IDS = list(TOPICS)


# ----------------------------------------------------------------------------- data
SUBJECT = "sci10"
DATA = os.path.join(ROOT, "data")
RESULTS = os.path.join(ROOT, "results")


def configure(subject):
    """Switch the module to another exam series (taxonomy, paths, blueprint). 'sci10' = Class 10 Science."""
    global SUBJECT, DATA, RESULTS, REG, TOPIC_IDS, in_scope, scope_version, UNIT, BANDS_BY_YEAR, PAPER_SIZE, TARGETS
    import importlib
    SUBJECT = subject
    if subject == "sci10":     # all-LlamaParse re-run writes to its own result and registry folders
        RESULTS = os.path.join(ROOT, "results", "sci10")
        REG = os.path.join(ROOT, "forecasts", "sci10")
        return
    mod = importlib.import_module({"phy12": "tax_phy12", "chem12": "tax_chem12", "bio12": "tax_bio12"}[subject])
    DATA = os.path.join(ROOT, "data", subject)
    RESULTS = os.path.join(ROOT, "results", subject)
    REG = os.path.join(ROOT, "forecasts", subject)
    TOPIC_IDS = list(mod.TOPICS)
    in_scope, scope_version, UNIT = mod.in_scope, mod.scope_version, mod.UNIT
    Q = [json.loads(l) for l in open(os.path.join(DATA, "questions.jsonl"), encoding="utf-8")]
    BANDS = {"mcq": "objective", "assertion_reason": "objective", "vsa": "objective", "short_2": "short",
             "short_3": "short", "long_5": "long", "case_based": "case"}
    BANDS_BY_YEAR, PAPER_SIZE = {}, {}
    for y in sorted({q["year"] for q in Q}):
        # structure = the target session's SQP if usable, else the published blueprint printed on that year's papers
        sq = [q for q in Q if q["year"] == y and q["kind"] == "sqp"]
        mains = defaultdict(list)
        for q in Q:
            if q["year"] == y and q["kind"] == "main":
                mains[q["paper_id"]].append(q)
        sizes = Counter(len(v) for v in mains.values())
        size = sizes.most_common(1)[0][0] if sizes else len(sq)
        src = sq if len(sq) >= 0.8 * size else [q for v in mains.values() for q in v]
        BANDS_BY_YEAR[y] = sorted({BANDS[q["format"]] for q in src}, key=["objective", "short", "case", "long"].index)
        PAPER_SIZE[y] = size
    TARGETS = [t for t in [2020, 2022, 2023, 2024, 2025, 2026] if t in PAPER_SIZE and any(y < t for y in PAPER_SIZE)]


def load():
    Q = [json.loads(l) for l in open(os.path.join(DATA, "questions_labelled.jsonl"), encoding="utf-8")]
    embp = os.path.join(DATA, "q_emb.npy")
    if os.path.exists(embp) and np.load(embp).shape[0] == len(Q):
        E = np.load(embp)
    else:
        from label import embed
        E = embed([q["text"][:1000] for q in Q]); np.save(embp, E)
    for i, q in enumerate(Q):
        q["_i"] = i
    return Q, E


def papers_of(Q):
    P = defaultdict(list)
    for q in Q:
        P[q["paper_id"]].append(q)
    return P


def history(Q, target_year, use_sqp=True, use_comptt=True, frozen_before=None):
    """Eligible evidence available before the target exam:
    main + compartment papers of earlier years, and the official SQP published for the target session."""
    lim = frozen_before or target_year
    kinds = {"main"} | ({"comptt"} if use_comptt else set())
    out = [q for q in Q if q["year"] < lim and q["kind"] in kinds]
    if use_sqp:
        out += [q for q in Q if q["kind"] == "sqp" and q["year"] <= target_year and (frozen_before is None or q["year"] < frozen_before)]
    return out


UNIT = {"C01": "U1", "C02": "U1", "C03": "U1", "C04": "U1", "C05": "U1", "C06": "U2", "C07": "U2", "C08": "U2",
        "C09": "U2", "C10": "U3", "C11": "U3", "C12": "U4", "C13": "U4", "C14": "U5", "C15": "U5", "C16": "U5"}
# Official unit-wise marks for the 2021-22 Term-2 theory paper (40 marks); used when no SQP structure exists.
UNIT_MARKS_2022 = {"U1": 10, "U2": 13, "U4": 12, "U5": 5}
BAND_COUNT_2022 = {"short": 13, "case": 2}


def quotas(Q, target):
    """(unit, band) slot quotas for the target paper from the official blueprint / SQP of that session."""
    sq = [q for q in Q if q["kind"] == "sqp" and q["year"] == target]
    if sq and len(sq) >= 0.8 * PAPER_SIZE.get(target, 0):
        return Counter((UNIT[q["chapter_id"]], q["band"]) for q in sq)
    if target == 2022 and SUBJECT == "sci10":
        out = Counter()
        for b, n in BAND_COUNT_2022.items():
            for u, mk in UNIT_MARKS_2022.items():
                out[(u, b)] = n * mk / 40
        return out
    return None


def apply_constraints(scores, quota, K):
    """Paper-constraint layer: fill each (unit, band) quota with its most probable items, then rank by probability."""
    items = sorted(((p[k], f, k) for f, p in scores.items() for k in range(3)), key=lambda x: -x[0])
    if not quota:
        return items[:K]
    tot = sum(quota.values())
    target_n = {key: v * K / tot for key, v in quota.items()}
    taken, chosen = Counter(), []
    for p, f, k in items:
        t, b = f.split("|")
        key = (UNIT[t[:3]], b)
        if taken[key] + 1 <= round(target_n.get(key, 0)) and len(chosen) < K:
            chosen.append((p, f, k)); taken[key] += 1
    for it in items:                      # top up if rounding left free slots
        if len(chosen) >= K:
            break
        if it not in chosen:
            chosen.append(it)
    return sorted(chosen, key=lambda x: -x[0])


def data_hash(qs):
    h = hashlib.sha256()
    for q in sorted(qs, key=lambda x: x["question_id"]):
        h.update((q["question_id"] + q["family_id"] + q["text"][:200]).encode("utf-8"))
    return h.hexdigest()[:16]


SCOPED = True   # ablation switch: use the official syllabus-version scope mask


def universe(year):
    return [f"{t}|{b}" for t in TOPIC_IDS if (in_scope(t, year) or not SCOPED) for b in BANDS_BY_YEAR[year]]


# ----------------------------------------------------------------------------- statistics
def yearly_stats(hist):
    """Per year: number of papers, and for each family the fraction of papers with >= k occurrences."""
    by_paper = papers_of(hist)
    st = {}
    for pid, qs in by_paper.items():
        y = qs[0]["year"]
        s = st.setdefault(y, dict(n=0, ge=defaultdict(lambda: np.zeros(3)), topic=defaultdict(float), band=Counter()))
        s["n"] += 1
        c = Counter(q["family_id"] for q in qs)
        for f, n in c.items():
            for k in range(min(n, 3)):
                s["ge"][f][k] += 1
        for t in {q["topic_id"] for q in qs}:
            s["topic"][t] += 1
        for q in qs:
            s["band"][(q["chapter_id"], q["band"])] += 1
    for y, s in st.items():
        for f in s["ge"]:
            s["ge"][f] = s["ge"][f] / s["n"]
        for t in s["topic"]:
            s["topic"][t] /= s["n"]
    return st


def eligible(fam, year):
    t, b = fam.split("|")
    return (in_scope(t, year) or not SCOPED) and b in BANDS_BY_YEAR[year]


def score_families(hist, target, method, lam=0.7, m=2.0, rng=None):
    """Return {family: np.array([P(N>=1), P(N>=2), P(N>=3)])} for the target year."""
    U = universe(target)
    if method == "B0_random":
        r = rng if rng is not None else np.random.default_rng(0)
        return {f: np.sort(r.random(3))[::-1] * 0.5 for f in U}
    st = yearly_stats(hist)
    years = sorted(st)
    out = {}
    if method == "B1_frequency":
        for f in U:
            ys = [y for y in years if eligible(f, y) and y < target]
            out[f] = np.mean([st[y]["ge"].get(f, np.zeros(3)) for y in ys], axis=0) if ys else np.zeros(3)
        return out
    # recency weights (years with gaps, e.g. no 2021 exam, still decay by calendar distance)
    def w(y):
        # SQP of the target session has year == target: treat as the most recent evidence.
        # Years with few papers (SQP-only, 2018's single series) are down-weighted.
        return lam ** max(0, target - 1 - y) * min(1.0, st[y]["n"] / 6)
    if method == "B2_recency":
        for f in U:
            ys = [y for y in years if eligible(f, y)]
            if not ys:
                out[f] = np.zeros(3); continue
            W = np.array([w(y) for y in ys])
            out[f] = (W[:, None] * np.array([st[y]["ge"].get(f, np.zeros(3)) for y in ys])).sum(0) / W.sum()
        return out
    if method in ("B3_betabinom", "B6_constrained", "B7_adaptive"):
        # hierarchical prior: P(topic appears) x share of the band within the chapter, both decayed;
        # lets families with little history (new formats, re-scoped topics) borrow strength.
        for f in U:
            t, b = f.split("|")
            ys = [y for y in years if eligible(f, y)]
            yt = [y for y in years if in_scope(t, y) or not SCOPED]
            Wt = np.array([w(y) * st[y]["n"] for y in yt]) if yt else np.zeros(0)
            p_topic = (Wt * np.array([st[y]["topic"].get(t, 0) for y in yt])).sum() / Wt.sum() if yt and Wt.sum() > 0 else 0.05
            # band share within chapter in the most recent years having that band
            yb = [y for y in years if b in BANDS_BY_YEAR[y]]
            ch = t[:3]
            num = sum(w(y) * st[y]["band"][(ch, b)] for y in yb)
            den = sum(w(y) * sum(v for (c, _), v in st[y]["band"].items() if c == ch) for y in yb)
            share = (num + 0.5) / (den + 0.5 * len(BANDS_BY_YEAR[target])) if den > 0 else 1 / len(BANDS_BY_YEAR[target])
            prior1 = min(0.95, p_topic * min(1.0, 1.6 * share))
            prior = np.array([prior1, prior1 * 0.35, prior1 * 0.1])
            if ys:
                Wn = np.array([w(y) * st[y]["n"] for y in ys])
                obs = (Wn[:, None] * np.array([st[y]["ge"].get(f, np.zeros(3)) for y in ys])).sum(0)
                neff = Wn.sum()
                # normalise effective sample size to "years" so m is interpretable as pseudo-years
                n_years_eff = sum(w(y) for y in ys)
                out[f] = (obs / neff * n_years_eff + m * prior) / (n_years_eff + m)
            else:
                out[f] = prior
        return out
    raise ValueError(method)


# ----------------------------------------------------------------------------- bank construction
def build_bank(hist, E, scores, K, target, quota=None):
    """Top-K (family, k) items (optionally under paper constraints) + retrieved candidate wording + evidence."""
    items = apply_constraints(scores, quota, K)
    fam_q = defaultdict(list)
    for q in hist:
        fam_q[q["family_id"]].append(q)
    used = set()
    bank = []
    for rank, (p, f, k) in enumerate(items, 1):
        cands = fam_q.get(f, [])
        if not cands:   # unseen family: borrow from the same topic, any band
            t = f.split("|")[0]
            cands = [q for q in hist if q["topic_id"] == t]
        text, qid, ev = None, None, []
        if cands:
            idx = [c["_i"] for c in cands]
            V = E[idx]
            cent = V @ V.mean(0)
            rec = np.array([0.9 ** (target - 1 - c["year"]) for c in cands])
            order = np.argsort(-(cent + 0.15 * rec))
            for j in order:
                key = cands[j]["text"][:80]
                if key in used:
                    continue
                used.add(key); text, qid = cands[j]["text"], cands[j]["question_id"]; break
            ev = [cands[j]["question_id"] for j in order[:5]]
        t, b = f.split("|")
        bank.append(dict(rank=rank, family_id=f, topic_id=t, chapter_id=t[:3], band=b, instance=k + 1,
                         prob=round(float(p), 4), candidate_text=text, candidate_source=qid, evidence_ids=ev))
    return bank


def build_bank_B4(hist, E, K, target):
    """B4 retrieval/repeat baseline: rank past questions by how many distinct years a near-duplicate appeared."""
    idx = [q["_i"] for q in hist]
    V = E[idx]
    S = V @ V.T
    years = np.array([q["year"] for q in hist])
    sc = []
    for a in range(len(hist)):
        dup = S[a] >= 0.85
        ny = len(set(years[dup]))
        sc.append(ny + 0.01 * (hist[a]["year"] - 2018) + 0.001 * S[a][dup].sum())
    order = np.argsort(-np.array(sc))
    bank, seen = [], []
    for a in order:
        if any(S[a, b] >= 0.85 for b in seen):
            continue
        q = hist[a]
        if not eligible(q["family_id"], target):
            continue
        seen.append(a)
        bank.append(dict(rank=len(bank) + 1, family_id=q["family_id"], topic_id=q["topic_id"], chapter_id=q["chapter_id"],
                         band=q["band"], instance=1, prob=None, candidate_text=q["text"], candidate_source=q["question_id"],
                         evidence_ids=[hist[b]["question_id"] for b in np.where(S[a] >= 0.85)[0][:5]]))
        if len(bank) >= K:
            break
    return bank


# ----------------------------------------------------------------------------- registry (append-only)
def freeze(target, method, cfg, hist, scores, bank):
    os.makedirs(REG, exist_ok=True)
    path = os.path.join(REG, f"{target}_{method}.json")
    rec = dict(target_exam=f"CBSE {SUBJECT} {target} (main)", method=method,
               forecast_timestamp=time.strftime("%Y-%m-%dT%H:%M:%S"),
               information_cutoff=f"papers with exam year < {target} (main + compartment)",
               syllabus_version=scope_version(target), data_snapshot_hash=data_hash(hist),
               code_version=hashlib.sha256(open(__file__, "rb").read()).hexdigest()[:12],
               configuration=cfg, n_history_questions=len(hist),
               family_probabilities={f: [round(float(x), 4) for x in p] for f, p in (scores or {}).items()},
               bank=bank)
    if os.path.exists(path):
        old = json.load(open(path, encoding="utf-8"))
        if old["data_snapshot_hash"] == rec["data_snapshot_hash"] and old["configuration"] == cfg and old["code_version"] == rec["code_version"]:
            return old                        # identical re-run: keep the original frozen record
        n = 1
        while os.path.exists(path.replace(".json", f".v{n}.json")):
            n += 1
        path = path.replace(".json", f".v{n}.json")      # never overwrite; append a new version
    rec["record_sha256"] = hashlib.sha256(json.dumps(rec, sort_keys=True).encode()).hexdigest()
    json.dump(rec, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return rec


# ----------------------------------------------------------------------------- evaluation
def grade(pred, act, E, pred_vec):
    if pred["family_id"] == act["family_id"]:
        if pred_vec is not None and float(pred_vec @ E[act["_i"]]) >= 0.80:
            return 4
        return 3
    if pred["topic_id"] == act["topic_id"] or pred["topic_id"] in act.get("secondary_topics", []):
        return 2
    if pred["chapter_id"] == act["chapter_id"]:
        return 1
    return 0


def evaluate_paper(bank, paper, E, Qidx):
    K = len(bank)
    G = np.zeros((K, len(paper)), dtype=int)
    for i, p in enumerate(bank):
        pv = E[Qidx[p["candidate_source"]]] if p.get("candidate_source") in Qidx else None
        for j, a in enumerate(paper):
            G[i, j] = grade(p, a, E, pv)
    # maximum-weight one-to-one matching; prefer high grades and, among equal, higher-ranked predictions
    W = (2.0 ** G - 1) * 100 - np.arange(K)[:, None] * 0.01
    r, c = linear_sum_assignment(-W)
    match = {i: (j, G[i, j]) for i, j in zip(r, c) if G[i, j] > 0}
    gains = np.array([2 ** match[i][1] - 1 if i in match else 0 for i in range(K)], float)
    disc = 1 / np.log2(np.arange(2, K + 2))
    idcg = ((2 ** 4 - 1) * disc[:min(K, len(paper))]).sum()
    strict = [i for i in match if match[i][1] >= 3]
    broad = [i for i in match if match[i][1] >= 2]
    marks_total = sum(a["marks"] or 0 for a in paper)
    return dict(
        ndcg=float((gains * disc).sum() / idcg),
        p_strict=len(strict) / K, r_strict=len(strict) / len(paper),
        r_broad=len(broad) / len(paper), r_chapter=len(match) / len(paper),
        mw_recall=sum(paper[match[i][0]]["marks"] or 0 for i in strict) / marks_total if marks_total else 0,
        near_exact=sum(1 for i in match if match[i][1] == 4) / len(paper),
        matches=[(bank[i]["rank"], paper[match[i][0]]["question_id"], int(match[i][1])) for i in sorted(match)])


def brier(scores, paper, U):
    fams = Counter(q["family_id"] for q in paper)
    return float(np.mean([(scores.get(f, np.zeros(3))[0] - (1.0 if fams[f] else 0.0)) ** 2 for f in U]))


def chapter_marks_error(bank, paper):
    pm = Counter(); am = Counter()
    BM = {"objective": 1, "short": 2.5, "long": 5, "case": 4}
    for b in bank:
        pm[b["chapter_id"]] += BM[b["band"]]
    for a in paper:
        am[a["chapter_id"]] += a["marks"] or 0
    chs = sorted(set(pm) | set(am))
    p = np.array([pm[c] for c in chs], float); a = np.array([am[c] for c in chs], float)
    p /= p.sum(); a /= a.sum()
    mm = 0.5 * (p + a)
    js = 0.5 * np.sum(p * np.log2((p + 1e-12) / (mm + 1e-12))) + 0.5 * np.sum(a * np.log2((a + 1e-12) / (mm + 1e-12)))
    return float(js), float(np.abs(p - a).sum() / 2 * 80)   # JS divergence, marks displaced (out of 80)


def target_papers(Q, year, kind="main"):
    P = papers_of([q for q in Q if q["year"] == year and q["kind"] == kind])
    return [sorted(v, key=lambda q: q["qno"]) for _, v in sorted(P.items())]


# ----------------------------------------------------------------------------- one forecast
def make_forecast(Q, E, target, method, lam=0.7, m=2.0, K=None, frozen_before=None, seed=0, freeze_it=True,
                  use_sqp=True, use_comptt=True, constrained=None, tag=""):
    hist = history(Q, target, use_sqp=use_sqp, use_comptt=use_comptt, frozen_before=frozen_before)
    # leakage guard: nothing from the target exam (or later) except the pre-exam official SQP
    assert all(q["year"] < target or q["kind"] == "sqp" for q in hist)
    assert not any(q["kind"] in ("main", "comptt", "second") and q["year"] >= target for q in hist)
    K = K or PAPER_SIZE[target]
    if constrained is None:
        constrained = method in ("B6_constrained", "B7_adaptive")
    quota = quotas(Q, target) if constrained else None
    cfg = dict(lam=lam, m=m, K=K, frozen_before=frozen_before, seed=seed, use_sqp=use_sqp, use_comptt=use_comptt,
               constrained=constrained, scoped=SCOPED)
    if method == "B4_retrieval":
        scores, bank = None, build_bank_B4(hist, E, K, target)
    else:
        scores = score_families(hist, target, method, lam, m, rng=np.random.default_rng(seed))
        bank = build_bank(hist, E, scores, K, target, quota)
    name = method + (f"_seed{seed}" if method == "B0_random" else "") + tag
    if freeze_it:
        return freeze(target, name, cfg, hist, scores, bank)
    return dict(bank=bank, family_probabilities={f: list(p) for f, p in (scores or {}).items()}, configuration=cfg)


def eval_record(rec, Q, E, target, kind="main"):
    Qidx = {q["question_id"]: q["_i"] for q in Q}
    U = universe(target)
    scores = {f: np.array(p) for f, p in rec["family_probabilities"].items()} if rec.get("family_probabilities") else None
    rows = []
    for paper in target_papers(Q, target, kind):
        r = evaluate_paper(rec["bank"], paper, E, Qidx)
        r["brier"] = brier(scores, paper, U) if scores else None
        r["js_chapter"], r["marks_displaced"] = chapter_marks_error(rec["bank"], paper)
        r["paper_id"] = paper[0]["paper_id"]
        rows.append(r)
    return rows


def summarise(rows):
    keys = ["ndcg", "p_strict", "r_strict", "r_broad", "r_chapter", "mw_recall", "near_exact", "brier", "js_chapter", "marks_displaced"]
    out = {}
    for k in keys:
        v = [r[k] for r in rows if r.get(k) is not None]
        out[k] = float(np.mean(v)) if v else None
    return out


# ----------------------------------------------------------------------------- inner chronological tuning
LAMS = [0.4, 0.55, 0.7, 0.85, 1.0]
MS = [0.5, 1.0, 2.0, 4.0]


def tune(Q, E, target, method, cache):
    """Select (lam, m) on origins strictly before `target` (nested chronological validation)."""
    inner = [t for t in TARGETS if t < target]
    if not inner:
        return 0.7, 2.0, None
    best = None
    grid = [(l, m) for l in LAMS for m in (MS if method == "B7_adaptive" else [2.0])]
    for l, m in grid:
        vals = []
        for t in inner:
            key = (t, method, l, m)
            if key not in cache:
                rec = make_forecast(Q, E, t, method, l, m, freeze_it=False)
                cache[key] = summarise(eval_record(rec, Q, E, t))["ndcg"]
            vals.append(cache[key])
        s = float(np.mean(vals))
        if best is None or s > best[0]:
            best = (s, l, m)
    return best[1], best[2], best[0]


def backtest():
    Q, E = load()
    global SCOPED
    results = defaultdict(dict)
    cache = {}
    tuned = {}
    for target in TARGETS:
        r0 = []
        for sd in range(10):
            rec = make_forecast(Q, E, target, "B0_random", seed=sd)
            r0.append(summarise(eval_record(rec, Q, E, target)))
        results[target]["B0_random"] = {k: float(np.mean([x[k] for x in r0])) if r0[0][k] is not None else None for k in r0[0]}
        for method in ["B1_frequency", "B2_recency", "B3_betabinom", "B4_retrieval", "B6_constrained", "B7_adaptive"]:
            if method in ("B2_recency", "B7_adaptive"):
                lam, m, inner = tune(Q, E, target, method, cache)
            else:
                lam, m, inner = 0.7, 2.0, None
            if method == "B7_adaptive":
                tuned[target] = (lam, m)
            rec = make_forecast(Q, E, target, method, lam, m)
            s = summarise(eval_record(rec, Q, E, target)); s.update(lam=lam, m=m, inner_ndcg=inner)
            results[target][method] = s
        lam, m = tuned[target]
        abl = {
            "A_static_2019": dict(method="B6_constrained", lam=0.7, m=2.0, frozen_before=2020),
            "A_no_recency": dict(method="B7_adaptive", lam=1.0, m=m),
            "A_no_constraints": dict(method="B7_adaptive", lam=lam, m=m, constrained=False),
            "A_no_sqp_evidence": dict(method="B7_adaptive", lam=lam, m=m, use_sqp=False),
            "A_no_comptt": dict(method="B7_adaptive", lam=lam, m=m, use_comptt=False),
        }
        for name, kw in abl.items():
            meth = kw.pop("method")
            rec = make_forecast(Q, E, target, meth, tag="__" + name, **kw)
            results[target][name] = summarise(eval_record(rec, Q, E, target))
        SCOPED = False
        rec = make_forecast(Q, E, target, "B7_adaptive", lam, m, tag="__A_no_syllabus_scope")
        results[target]["A_no_syllabus_scope"] = summarise(eval_record(rec, Q, E, target))
        SCOPED = True
        print(target, {k: round(v["ndcg"], 3) for k, v in results[target].items()}, flush=True)
    extra = {}
    if target_papers(Q, 2026, "second"):
        for method in ["B1_frequency", "B2_recency", "B3_betabinom", "B4_retrieval", "B6_constrained", "B7_adaptive"]:
            rec = json.load(open(os.path.join(REG, f"2026_{method}.json"), encoding="utf-8"))
            extra[method] = summarise(eval_record(rec, Q, E, 2026, kind="second"))
    os.makedirs(RESULTS, exist_ok=True)
    json.dump(dict(results=results, second_board_2026=extra, tuned=tuned, subject=SUBJECT,
                   paper_size=PAPER_SIZE, bands=BANDS_BY_YEAR),
              open(os.path.join(RESULTS, "backtest.json"), "w"), indent=1)
    return results, extra


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    backtest()
