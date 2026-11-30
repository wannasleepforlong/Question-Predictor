"""Stage 9: analysis + report tables for the 2026 forecast and the rolling-origin backtest."""
import os, json, csv
from collections import Counter, defaultdict
import numpy as np
import forecast as F
from taxonomy import CHAPTERS, TOPICS

ROOT = F.ROOT
OUT = os.path.join(ROOT, "results")
REG = F.REG


def reg(target, name):
    return json.load(open(os.path.join(REG, f"{target}_{name}.json"), encoding="utf-8"))


def paired_bootstrap(a, b, n=10000, seed=0):
    a, b = np.array(a), np.array(b)
    d = a - b
    r = np.random.default_rng(seed)
    bs = r.choice(d, (n, len(d)), replace=True).mean(1)
    return float(d.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), float((d > 0).mean())


def main():
    Q, E = F.load()
    QI = {q["question_id"]: q for q in Q}
    bt = json.load(open(os.path.join(OUT, "backtest.json")))
    R = bt["results"]
    out = {}

    # ---------- 1. per-paper 2026 results + paired bootstrap
    methods = ["B1_frequency", "B2_recency", "B3_betabinom", "B4_retrieval", "B6_constrained", "B7_adaptive",
               "B6_constrained__A_static_2019"]
    rows = {}
    for mth in methods:
        name = mth if "__" not in mth else mth
        path = os.path.join(REG, f"2026_{name}.json")
        if not os.path.exists(path):
            path = os.path.join(REG, f"2026_{mth}.json")
        rows[mth] = F.eval_record(json.load(open(path, encoding="utf-8")), Q, E, 2026)
    r0 = [F.eval_record(reg(2026, f"B0_random_seed{s}"), Q, E, 2026) for s in range(10)]
    rows["B0_random"] = [{k: np.mean([r0[s][i][k] for s in range(10)]) for k in ("ndcg", "r_strict", "mw_recall", "r_broad")}
                         for i in range(len(r0[0]))]
    comp = {}
    for metric in ("ndcg", "r_strict", "mw_recall", "r_broad"):
        for base in ("B0_random", "B1_frequency", "B4_retrieval", "B6_constrained__A_static_2019"):
            comp[f"B6_vs_{base}:{metric}"] = paired_bootstrap([r[metric] for r in rows["B6_constrained"]],
                                                             [r[metric] for r in rows[base]])
    out["paired_2026"] = comp

    # ---------- 2. K sensitivity (2026, B6, fixed params)
    ks = {}
    for K in (20, 39, 59, 78, 117):
        rec = F.make_forecast(Q, E, 2026, "B6_constrained", 0.7, 2.0, K=K, freeze_it=False)
        ks[K] = F.summarise(F.eval_record(rec, Q, E, 2026))
    out["k_sensitivity_2026"] = ks

    # ---------- 3. calibration of family probabilities (B3 & B1, all origins pooled)
    cal = {}
    for mth in ("B1_frequency", "B3_betabinom", "B6_constrained"):
        ps, ys = [], []
        for t in F.TARGETS:
            fp = reg(t, mth)["family_probabilities"]
            for paper in F.target_papers(Q, t):
                fams = {q["family_id"] for q in paper}
                for f, p in fp.items():
                    ps.append(p[0]); ys.append(1.0 if f in fams else 0.0)
        ps, ys = np.array(ps), np.array(ys)
        bins = np.linspace(0, 1, 11)
        tab = []
        for lo, hi in zip(bins[:-1], bins[1:]):
            mk = (ps >= lo) & (ps < hi if hi < 1 else ps <= hi)
            if mk.sum() >= 20:
                tab.append((round(lo, 1), round(hi, 1), int(mk.sum()), round(float(ps[mk].mean()), 3), round(float(ys[mk].mean()), 3)))
        clim = ys.mean()
        cal[mth] = dict(brier=float(((ps - ys) ** 2).mean()), brier_climatology=float(((clim - ys) ** 2).mean()),
                        n_events=int(len(ys)), base_rate=float(clim), reliability=tab)
    out["calibration_pooled"] = cal

    # ---------- 4. near-repeat analysis: how many 2026 questions have a close match before 2026?
    hist = F.history(Q, 2026)
    Hi = np.array([q["_i"] for q in hist])
    rep = {}
    for thr in (0.75, 0.80, 0.85, 0.90):
        hits = tot = 0
        for paper in F.target_papers(Q, 2026):
            for a in paper:
                s = E[Hi] @ E[a["_i"]]
                hits += s.max() >= thr; tot += 1
        rep[thr] = hits / tot
    out["near_repeat_rate_2026"] = rep

    # ---------- 5. 2026 bank (B6) as CSV + chapter-level forecast vs actual
    rec = reg(2026, "B6_constrained")
    with open(os.path.join(OUT, "forecast_2026_bank.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["rank", "family_id", "chapter", "topic", "band", "instance", "P(appears)", "candidate_question", "source", "evidence"])
        for b in rec["bank"]:
            w.writerow([b["rank"], b["family_id"], CHAPTERS[b["chapter_id"]], TOPICS[b["topic_id"]][0], b["band"], b["instance"],
                        b["prob"], b["candidate_text"], b["candidate_source"], ";".join(b["evidence_ids"])])
    BM = {"objective": 1, "short": 2.5, "long": 5, "case": 4}
    pm = Counter()
    for b in rec["bank"]:
        pm[b["chapter_id"]] += BM[b["band"]]
    am = Counter(); npap = 0
    for paper in F.target_papers(Q, 2026):
        npap += 1
        for a in paper:
            am[a["chapter_id"]] += (a["marks"] or 0)
    tp, ta = sum(pm.values()), sum(am.values())
    out["chapter_share_2026"] = {c: (round(100 * pm[c] / tp, 1), round(100 * am[c] / ta, 1)) for c in sorted(set(pm) | set(am))}

    # topic-level: which forecast families appeared in how many of the 15 sets
    fam_hit = []
    papers26 = F.target_papers(Q, 2026)
    for b in rec["bank"]:
        n = sum(1 for p in papers26 if sum(q["family_id"] == b["family_id"] for q in p) >= b["instance"])
        fam_hit.append((b["rank"], b["family_id"], b["instance"], b["prob"], n / len(papers26)))
    out["bank_2026_hit_rates"] = fam_hit
    # missed: actual families frequent in 2026 but absent from the bank
    bank_f = {b["family_id"] for b in rec["bank"]}
    act = Counter()
    for p in papers26:
        for f in {q["family_id"] for q in p}:
            act[f] += 1
    out["missed_2026"] = [(f, n / len(papers26), round(rec["family_probabilities"].get(f, [0])[0], 3))
                          for f, n in act.most_common() if f not in bank_f][:15]

    # ---------- 6. question-by-question view of one 2026 paper
    target = next(p for p in papers26 if p[0]["paper_id"] == "2026_main_31-1-1") if any(p[0]["paper_id"] == "2026_main_31-1-1" for p in papers26) else papers26[0]
    ev = F.evaluate_paper(rec["bank"], target, E, {q["question_id"]: q["_i"] for q in Q})
    bank_by_rank = {b["rank"]: b for b in rec["bank"]}
    m_by_q = {qid: (rk, g) for rk, qid, g in ev["matches"]}
    view = []
    for a in target:
        rk, g = m_by_q.get(a["question_id"], (None, 0))
        b = bank_by_rank.get(rk)
        view.append(dict(q=a["qno"], marks=a["marks"], actual=a["text"][:220], family=a["family_id"], grade=int(g),
                         pred_rank=rk, pred_family=b["family_id"] if b else None,
                         pred_text=(b["candidate_text"] or "")[:220] if b else None,
                         pred_source=b["candidate_source"] if b else None))
    out["paper_view"] = dict(paper=target[0]["paper_id"], metrics={k: ev[k] for k in ("ndcg", "r_strict", "r_broad", "mw_recall", "near_exact")}, rows=view)

    # ---------- 7. backtest summary table (mean over origins 2023-2026: same syllabus & format era)
    era = ["2023", "2024", "2025", "2026"]
    summ = {}
    for mth in R["2026"]:
        summ[mth] = {k: (float(np.mean([R[t][mth][k] for t in era])) if R["2026"][mth].get(k) is not None else None)
                     for k in ("ndcg", "p_strict", "r_strict", "r_broad", "mw_recall", "near_exact", "brier", "marks_displaced")}
    out["era_2023_2026_mean"] = summ
    json.dump(out, open(os.path.join(OUT, "analysis.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("near_repeat_rate_2026", "k_sensitivity_2026")}, indent=1)[:3000])
    for k, v in comp.items():
        print(k, [round(x, 3) for x in v])
    for m, c in cal.items():
        print(m, round(c["brier"], 4), "clim", round(c["brier_climatology"], 4), c["reliability"])


if __name__ == "__main__":
    main()
