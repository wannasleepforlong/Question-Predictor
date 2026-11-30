"""Five diverse predicted papers instead of one.

Each predicted paper is a complete, valid paper (39 items, official unit x format quotas).
Paper j is built greedily; the value of putting the k-th instance of family f into paper j is

    value = a * P(N_f >= k)  +  (1 - a) * P(N_f >= T_f + k)

  first term : how good the item is for *this* paper on its own          (paper quality)
  second term: marginal gain for the *pool* of papers, T_f = instances of f already placed
               in earlier papers                                           (diversity / coverage)

a = 1  -> five identical copies of the single best paper
a = 0  -> pure coverage: later papers only take families the pool does not have yet
The diversity weight `a` is selected on earlier origins only (2023-2025) and then applied to 2026.

Evaluation per actual set:
  best_of_5   : score of the single predicted paper that matches the set best
  mean_paper  : average score of the five papers
  pooled_5    : all five papers practised together (195 items, one-to-one matching)
"""
import os, json
from collections import Counter, defaultdict
import numpy as np
import forecast as F
from taxonomy import CHAPTERS, TOPICS

ROOT = F.ROOT
A_GRID = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
N_PAPERS = 5


def p_ge(p, k):
    """P(N >= k) from the model's [P>=1, P>=2, P>=3]; geometric tail beyond 3."""
    if k <= 3:
        return float(p[k - 1])
    return float(p[2]) * (0.3 ** (k - 3))


def quota_slots(quota, K):
    tot = sum(quota.values())
    slots = {key: int(round(v * K / tot)) for key, v in quota.items()}
    # fix rounding so that slots sum to K (largest remainders)
    diff = K - sum(slots.values())
    rema = sorted(quota, key=lambda key: -(quota[key] * K / tot - int(quota[key] * K / tot)))
    i = 0
    while diff != 0 and rema:
        key = rema[i % len(rema)]
        if diff > 0:
            slots[key] += 1; diff -= 1
        elif slots[key] > 0:
            slots[key] -= 1; diff += 1
        i += 1
    return slots


def build_paper(scores, slots, pool, a, rng=None, sample=False):
    """Greedy fill of one paper under (unit, band) slot quotas."""
    paper = Counter()
    chosen = []
    by_key = defaultdict(list)
    for f in scores:
        t, b = f.split("|")
        by_key[(F.UNIT[t[:3]], b)].append(f)
    for key, n in slots.items():
        fams = by_key.get(key, [])
        for _ in range(n):
            if not fams:
                break
            vals = []
            for f in fams:
                k = paper[f] + 1
                v = a * p_ge(scores[f], k) + (1 - a) * p_ge(scores[f], pool[f] + k)
                vals.append(v)
            vals = np.array(vals)
            if sample:   # stochastic alternative: sample proportional to value
                pr = vals / vals.sum() if vals.sum() > 0 else None
                j = int(rng.choice(len(fams), p=pr))
            else:
                j = int(np.argmax(vals))
            f = fams[j]
            paper[f] += 1
            chosen.append((float(vals[j]), f, paper[f]))
    return chosen, paper


def make_papers(scores, quota, K, a, n=N_PAPERS, sample=False, seed=0):
    slots = quota_slots(quota, K)
    pool = Counter()
    rng = np.random.default_rng(seed)
    papers = []
    for j in range(n):
        chosen, cnt = build_paper(scores, slots, pool, a, rng, sample)
        papers.append(chosen)
        pool.update(cnt)
    return papers


def attach_wording(papers, hist, E, target, scores):
    """Retrieve a distinct real past question for every item across all five papers."""
    fam_q = defaultdict(list)
    for q in hist:
        fam_q[q["family_id"]].append(q)
    used = set()
    out = []
    for chosen in papers:
        bank = []
        for rank, (v, f, inst) in enumerate(sorted(chosen, key=lambda x: -x[0]), 1):
            t, b = f.split("|")
            cands = fam_q.get(f) or [q for q in hist if q["topic_id"] == t]
            text = qid = None
            if cands:
                V = E[[c["_i"] for c in cands]]
                cent = V @ V.mean(0)
                rec = np.array([0.9 ** max(0, target - 1 - c["year"]) for c in cands])
                for j in np.argsort(-(cent + 0.15 * rec)):
                    key = cands[j]["question_id"]
                    if key in used:
                        continue
                    used.add(key); text, qid = cands[j]["text"], key; break
                if text is None:      # family exhausted: allow reuse
                    j = int(np.argmax(cent)); text, qid = cands[j]["text"], cands[j]["question_id"]
            bank.append(dict(rank=rank, family_id=f, topic_id=t, chapter_id=t[:3], band=b, instance=inst,
                             prob=round(p_ge(scores[f], inst), 4), value=round(v, 4),
                             candidate_text=text, candidate_source=qid, evidence_ids=[qid] if qid else []))
        out.append(bank)
    return out


def evaluate_set(banks, Q, E, target, kind="main"):
    Qidx = {q["question_id"]: q["_i"] for q in Q}
    rows = []
    pooled = [dict(b, rank=i + 1) for i, b in enumerate(x for bank in banks for x in bank)]
    for actual in F.target_papers(Q, target, kind):
        per = [F.evaluate_paper(b, actual, E, Qidx) for b in banks]
        pool = F.evaluate_paper(pooled, actual, E, Qidx)
        best_i = int(np.argmax([r["r_strict"] + 1e-3 * r["r_broad"] for r in per]))
        rows.append(dict(paper_id=actual[0]["paper_id"], best_index=best_i,
                         best={k: per[best_i][k] for k in ("r_strict", "r_broad", "mw_recall", "ndcg")},
                         best_marks=max(r["mw_recall"] for r in per),
                         mean={k: float(np.mean([r[k] for r in per])) for k in ("r_strict", "r_broad", "mw_recall", "ndcg")},
                         pooled={k: pool[k] for k in ("r_strict", "r_broad", "mw_recall")},
                         per_paper=[r["r_strict"] for r in per]))
    return rows


def summarise(rows):
    s = {}
    for grp in ("best", "mean", "pooled"):
        for k in rows[0][grp]:
            s[f"{grp}.{k}"] = float(np.mean([r[grp][k] for r in rows]))
    s["best.mw_recall_any"] = float(np.mean([r["best_marks"] for r in rows]))
    s["best_paper_counts"] = Counter(r["best_index"] for r in rows)
    return s


def run_config(Q, E, target, a, sample=False, seed=0):
    hist = F.history(Q, target)
    scores = F.score_families(hist, target, "B6_constrained", 0.7, 2.0)
    quota = F.quotas(Q, target)
    K = F.PAPER_SIZE[target]
    papers = make_papers(scores, quota, K, a, sample=sample, seed=seed)
    banks = attach_wording(papers, hist, E, target, scores)
    return banks, scores, hist


def main():
    Q, E = F.load()
    res = {}
    # ---- 1. select diversity weight on inner origins only
    inner = [2023, 2024, 2025]
    tune = {}
    for a in A_GRID:
        vals = []
        for t in inner:
            banks, _, _ = run_config(Q, E, t, a)
            vals.append(summarise(evaluate_set(banks, Q, E, t)))
        tune[a] = {k: float(np.mean([v[k] for v in vals])) for k in vals[0] if k != "best_paper_counts"}
        print("inner a=", a, {k: round(v, 3) for k, v in tune[a].items()}, flush=True)
    # objective: best-of-5 strict recall + pooled strict recall (both matter to a student)
    a_star = max(A_GRID, key=lambda a: tune[a]["best.r_strict"] + tune[a]["pooled.r_strict"])
    res["inner_tuning"] = tune; res["a_selected"] = a_star
    print("selected a =", a_star)

    # ---- 2. 2026 results for every setting (transparency), sampled variant, and references
    out26 = {}
    for a in A_GRID:
        banks, scores, hist = run_config(Q, E, 2026, a)
        out26[f"greedy a={a}"] = summarise(evaluate_set(banks, Q, E, 2026))
    samp = [summarise(evaluate_set(run_config(Q, E, 2026, 0.5, sample=True, seed=s)[0], Q, E, 2026)) for s in range(5)]
    out26["sampled (5 seeds)"] = {k: float(np.mean([x[k] for x in samp])) for k in samp[0] if k != "best_paper_counts"}
    # single-list references with the same total budget
    for K in (39, 195):
        rec = F.make_forecast(Q, E, 2026, "B6_constrained", 0.7, 2.0, K=K, freeze_it=False)
        out26[f"single list K={K}"] = F.summarise(F.eval_record(rec, Q, E, 2026))
    res["results_2026"] = out26

    # ---- 3. freeze the selected five papers for 2026 + second-exam check
    banks, scores, hist = run_config(Q, E, 2026, a_star)
    recs = []
    for j, bank in enumerate(banks, 1):
        recs.append(F.freeze(2026, f"B6_5papers_a{a_star}_paper{j}",
                             dict(lam=0.7, m=2.0, K=39, a=a_star, paper=j, n_papers=N_PAPERS), hist,
                             None, bank))
    rows = evaluate_set(banks, Q, E, 2026)
    res["selected_2026_per_set"] = rows
    res["selected_2026"] = summarise(rows)
    res["selected_2026_second_exam"] = summarise(evaluate_set(banks, Q, E, 2026, kind="second"))
    # overlap between papers
    fams = [set(b["family_id"] for b in bank) for bank in banks]
    res["family_overlap_with_paper1"] = [len(fams[0] & f) / len(fams[0]) for f in fams]
    res["distinct_families_pooled"] = len(set().union(*fams))
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    json.dump(res, open(os.path.join(ROOT, "results", "five_papers.json"), "w", encoding="utf-8"), indent=1, default=str)

    # ---- 4. readable papers
    def clean(s): return (s or "").replace("|", "/").replace("\n", " ")[:170]
    for j, bank in enumerate(banks, 1):
        md = [f"# Predicted paper {j} of 5: CBSE Class 10 Science 2026 (info cutoff: <= 2025 + 2025-26 SQP)\n",
              f"Diversity weight a = {a_star}. Each line is a forecast slot (topic + format) with a real past CBSE question as the example wording.\n",
              "| # | Section | Format | Topic | P(appears) | Example question |", "|---|---|---|---|---|---|"]
        order = {"U2": 0, "U5": 0, "U1": 1, "U3": 2, "U4": 2}
        bandord = {"objective": 0, "short": 1, "case": 2, "long": 3}
        sec = {0: "Biology", 1: "Chemistry", 2: "Physics"}
        for i, b in enumerate(sorted(bank, key=lambda b: (order[F.UNIT[b["chapter_id"]]], bandord[b["band"]], -b["prob"])), 1):
            md.append(f"| {i} | {sec[order[F.UNIT[b['chapter_id']]]]} | {b['band']} | {TOPICS[b['topic_id']][0][:60]} | {b['prob']:.2f} | {clean(b['candidate_text'])} |")
        open(os.path.join(ROOT, "results", f"five_papers_2026_paper{j}.md"), "w", encoding="utf-8").write("\n".join(md))
    for k, v in out26.items():
        print(f"{k:22s}", {kk: round(vv, 3) for kk, vv in v.items() if isinstance(vv, float)})
    print("selected:", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in res["selected_2026"].items()})
    print("second exam:", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in res["selected_2026_second_exam"].items()})
    print("overlap with paper 1:", [round(x, 2) for x in res["family_overlap_with_paper1"]], "distinct families:", res["distinct_families_pooled"])


if __name__ == "__main__":
    main()
