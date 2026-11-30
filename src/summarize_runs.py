"""Print a compact table from results/<subject>/summary.json for the subjects that have finished."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {"sci10": "Class 10 Science", "phy12": "Class 12 Physics", "chem12": "Class 12 Chemistry", "bio12": "Class 12 Biology"}


def pct(x):
    return "  -  " if x is None else f"{100 * x:5.1f}"


for s in sys.argv[1:] or NAMES:
    p = os.path.join(ROOT, "results", s, "summary.json")
    if not os.path.exists(p):
        print(f"\n### {NAMES[s]}: not finished"); continue
    S = json.load(open(p, encoding="utf-8"))
    bt = S["backtest"]; b = bt["2026"]
    print(f"\n### {NAMES[s]}  (2026 sets: {S['n_sets_2026']}, paper size {S['paper_size']['2026']})")
    print("system                      NDCG  strict  topic  marks  Brier")
    for m, lab in [("B0_random", "random"), ("B1_frequency", "frequency"), ("B2_recency", "recency"), ("B3_betabinom", "beta-binomial"),
                   ("B4_retrieval", "repeat-question"), ("B6_constrained", "B6 main model"), ("B7_adaptive", "B7 re-tuned"),
                   ("A_static_2019", "static (frozen 2019)")]:
        r = b[m]
        print(f"{lab:24s} {r['ndcg']:6.3f} {pct(r['r_strict'])} {pct(r['r_broad'])} {pct(r['mw_recall'])}  {('%.3f' % r['brier']) if r['brier'] is not None else '  -  '}")
    c = S["ceiling_2026"]
    print(f"{'ceiling (knows 2026 mix)':24s} {c['ndcg']:6.3f} {pct(c['r_strict'])} {pct(c['r_broad'])} {pct(c['mw_recall'])}")
    print("NDCG by year (B0 / B1 / B6 / static):")
    for t in S["targets"]:
        r = bt[str(t)]
        print(f"  {t}: {r['B0_random']['ndcg']:.3f} / {r['B1_frequency']['ndcg']:.3f} / {r['B6_constrained']['ndcg']:.3f} / {r['A_static_2019']['ndcg']:.3f}")
    pr = S["paired_2026"]
    for k in ("B6 vs B0_random [ndcg]", "B6 vs B1_frequency [ndcg]", "B6 vs B6_constrained__A_static_2019 [ndcg]", "B6 vs B1_frequency [mw_recall]"):
        v = pr[k]; print(f"  {k:45s} {v['diff']:+.3f} [{v['lo']:+.3f}, {v['hi']:+.3f}]")
    fp = S["five_papers"]; a = fp["a_selected"]; r5 = fp["results_2026"][f"a={a}"]; r1 = fp["results_2026"]["a=1.0"]
    print(f"5 papers (a={a}): practise-all strict {pct(r5['pooled.r_strict'])}  topic {pct(r5['pooled.r_broad'])}  marks {pct(r5['pooled.mw_recall'])}"
          f" | best-of-5 strict {pct(r5['best.r_strict'])} | 5 identical copies strict {pct(r1['pooled.r_strict'])}")
    print("K sensitivity strict / topic:", {k: (round(100 * v['r_strict']), round(100 * v['r_broad'])) for k, v in S["k_sensitivity_2026"].items()})
    print("near-repeat (cos>=0.80):", pct(S["near_repeat_2026"]["0.8"]), "| calibration B3 Brier", round(S["calibration"]["B3_betabinom"]["brier"], 3),
          "vs climatology", round(S["calibration"]["B3_betabinom"]["brier_climatology"], 3))
    if S.get("second_exam_2026"):
        e = S["second_exam_2026"]["B6_constrained"]
        print(f"May-2026 second exam (B6): strict {pct(e['r_strict'])} topic {pct(e['r_broad'])} marks {pct(e['mw_recall'])}")
