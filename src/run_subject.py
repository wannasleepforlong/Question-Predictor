"""Run the full test suite for one exam series and write results/<subject>/summary.json.

Tests (all leakage-free, forecasts frozen in forecasts/<subject>/):
  1. rolling-origin backtest: baselines B0-B4, B6, B7, static system, ablations
  2. 2026 headline (forecast from <= 2025 + 2025-26 SQP) with paired bootstrap CIs over the 2026 sets
  3. predictability ceiling: oracle that knows 2026's family mix (leave-one-set-out)
  4. bank-size sensitivity (K = 0.5x, 1x, 1.5x, 2x, 3x paper size)
  5. five diverse papers (diversity weight chosen on 2023-2025 only)
  6. calibration of family probabilities (pooled origins)
Usage: python -P src/run_subject.py <sci10|phy12|chem12|bio12>
"""
import os, sys, json
from collections import Counter
import numpy as np
import forecast as F
import multi_paper as MP


def bootstrap(a, b, n=10000, seed=0):
    d = np.array(a) - np.array(b)
    bs = np.random.default_rng(seed).choice(d, (n, len(d))).mean(1)
    return dict(diff=float(d.mean()), lo=float(np.percentile(bs, 2.5)), hi=float(np.percentile(bs, 97.5)),
                share_sets_better=float((d > 0).mean()))


def ceiling(Q, E, target):
    Qidx = {q["question_id"]: q["_i"] for q in Q}
    papers = F.target_papers(Q, target)
    hist = F.history(Q, target)
    quota = F.quotas(Q, target)
    K = F.PAPER_SIZE[target]
    rows = []
    for i, p in enumerate(papers):
        others = [x for j, x in enumerate(papers) if j != i]
        sc = {}
        for f in F.universe(target):
            cnt = [sum(q["family_id"] == f for q in o) for o in others]
            sc[f] = np.array([np.mean([c >= k for c in cnt]) for k in (1, 2, 3)])
        bank = F.build_bank(hist, E, sc, K, target, quota)
        rows.append(F.evaluate_paper(bank, p, E, Qidx))
    return {k: float(np.mean([r[k] for r in rows])) for k in ("ndcg", "r_strict", "r_broad", "mw_recall")}


def calibration(Q):
    out = {}
    for mth in ("B1_frequency", "B3_betabinom"):
        ps, ys = [], []
        for t in F.TARGETS:
            fp = json.load(open(os.path.join(F.REG, f"{t}_{mth}.json"), encoding="utf-8"))["family_probabilities"]
            for paper in F.target_papers(Q, t):
                fams = {q["family_id"] for q in paper}
                for f, p in fp.items():
                    ps.append(p[0]); ys.append(1.0 if f in fams else 0.0)
        ps, ys = np.array(ps), np.array(ys)
        out[mth] = dict(brier=float(((ps - ys) ** 2).mean()), brier_climatology=float(((ys.mean() - ys) ** 2).mean()), n=int(len(ys)))
    return out


def five_papers(Q, E):
    inner = [t for t in (2023, 2024, 2025) if F.quotas(Q, t)]
    tune = {}
    for a in MP.A_GRID:
        vals = [MP.summarise(MP.evaluate_set(MP.run_config(Q, E, t, a)[0], Q, E, t)) for t in inner]
        tune[a] = {k: float(np.mean([v[k] for v in vals])) for k in vals[0] if k != "best_paper_counts"}
    a_star = max(MP.A_GRID, key=lambda a: tune[a]["best.r_strict"] + tune[a]["pooled.r_strict"])
    res = {}
    for a in (a_star, 1.0):
        banks, scores, hist = MP.run_config(Q, E, 2026, a)
        s = MP.summarise(MP.evaluate_set(banks, Q, E, 2026))
        s["best_paper_counts"] = dict(s["best_paper_counts"])
        res[f"a={a}"] = s
        if a == a_star:
            for j, bank in enumerate(banks, 1):
                F.freeze(2026, f"B6_5papers_a{a_star}_paper{j}", dict(a=a_star, paper=j, K=F.PAPER_SIZE[2026]), hist, None, bank)
    return dict(a_selected=a_star, inner=tune, results_2026=res)


def main(subject):
    F.configure(subject)
    os.makedirs(F.RESULTS, exist_ok=True)
    print("=== backtest", subject, "targets", F.TARGETS, "paper sizes", F.PAPER_SIZE, flush=True)
    results, extra = F.backtest()
    Q, E = F.load()
    out = dict(subject=subject, targets=F.TARGETS, paper_size=F.PAPER_SIZE,
               data=dict(papers=Counter(q["kind"] for q in {q["paper_id"]: q for q in Q}.values()),
                         questions=Counter(q["kind"] for q in Q),
                         years=sorted({q["year"] for q in Q if q["kind"] == "main"})))
    out["backtest"] = results
    out["second_exam_2026"] = extra
    # 2026 headline + paired bootstrap
    rows = {}
    for m in ("B1_frequency", "B4_retrieval", "B6_constrained", "B6_constrained__A_static_2019"):
        rows[m] = F.eval_record(json.load(open(os.path.join(F.REG, f"2026_{m}.json"), encoding="utf-8")), Q, E, 2026)
    r0 = [F.eval_record(json.load(open(os.path.join(F.REG, f"2026_B0_random_seed{s}.json"), encoding="utf-8")), Q, E, 2026) for s in range(10)]
    rows["B0_random"] = [{k: np.mean([r0[s][i][k] for s in range(10)]) for k in ("ndcg", "r_strict", "r_broad", "mw_recall")} for i in range(len(r0[0]))]
    out["n_sets_2026"] = len(rows["B6_constrained"])
    out["paired_2026"] = {f"B6 vs {b} [{k}]": bootstrap([r[k] for r in rows["B6_constrained"]], [r[k] for r in rows[b]])
                          for b in ("B0_random", "B1_frequency", "B4_retrieval", "B6_constrained__A_static_2019")
                          for k in ("ndcg", "r_strict", "r_broad", "mw_recall")}
    out["ceiling_2026"] = ceiling(Q, E, 2026)
    K0 = F.PAPER_SIZE[2026]
    ks = {}
    for mult in (0.5, 1, 1.5, 2, 3):
        K = int(round(K0 * mult))
        rec = F.make_forecast(Q, E, 2026, "B6_constrained", 0.7, 2.0, K=K, freeze_it=False)
        ks[K] = F.summarise(F.eval_record(rec, Q, E, 2026))
    out["k_sensitivity_2026"] = ks
    # near-repeat rate of 2026 questions
    Hi = np.array([q["_i"] for q in F.history(Q, 2026)])
    rep = {}
    for thr in (0.80, 0.85):
        hits = [float((E[Hi] @ E[a["_i"]]).max() >= thr) for p in F.target_papers(Q, 2026) for a in p]
        rep[thr] = float(np.mean(hits))
    out["near_repeat_2026"] = rep
    out["calibration"] = calibration(Q)
    out["five_papers"] = five_papers(Q, E)
    json.dump(out, open(os.path.join(F.RESULTS, "summary.json"), "w", encoding="utf-8"), indent=1, default=str)
    b = results[2026]
    print(subject, "2026 NDCG B0/B1/B6/static/ceiling:",
          [round(b[m]["ndcg"], 3) for m in ("B0_random", "B1_frequency", "B6_constrained", "A_static_2019")],
          round(out["ceiling_2026"]["ndcg"], 3), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
