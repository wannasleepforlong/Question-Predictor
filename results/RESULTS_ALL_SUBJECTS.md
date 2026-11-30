# Interim results: 4 CBSE exam series, 2026 forecast from ≤ 2025

**Status: interim.**
* **Extraction:** mixed. LlamaParse read the 135 scanned plus 30 re-parsed papers; PyMuPDF read the rest. The data will be rebuilt with LlamaParse throughout.
* **Labels:** automatic. Audited topic accuracy is about 87% for Class 10 Science, 90% Physics, 85% Chemistry and 77% Biology. Chemistry and Biology were labelled before the last keyword fixes.

**Setup.** Each forecast uses only main and compartment papers from earlier years plus that session's official sample paper. It is frozen in `forecasts/<subject>/` and then scored against every 2026 set (15 per subject).

**Metrics:**
* **"Strict"** = share of real questions matched one-to-one by a prediction with the same topic *and* format.
* **"Topic"** = matched on the same topic.
* **"Marks"** = share of the paper's marks covered by strict matches.

## Data

| Series | Papers (main / compartment / SQP) | Questions | Exam years |
|---|---|---|---|
| Class 10 Science | 108 / 18 / 5 (+6 May-2026) | 4,558 | 2018–2026 (no 2021) |
| Class 12 Physics | 112 / 18 / 5 | 4,064 | 2018–2026 |
| Class 12 Chemistry | 112 / 18 / 5 | 4,031 | 2018–2026 |
| Class 12 Biology | 98 / 18 / 5 | 3,417 | 2019–2026 |
| **Total** | **~495 papers** | **16,070** | |

## 2026 headline: best model per series vs baselines and ceiling

| Series | Random | Past frequency (B1) | **Beta-binomial (B3)** | B6 (B3 + paper constraints) | Ceiling* |
|---|---|---|---|---|---|
| Class 10 Science | 17 / 50 / 19 | 35 / 61 / 35 | **43 / 64 / 31** | 40 / 62 / 34 | 51 / 67 / 41 |
| Class 12 Physics | 31 / 61 / 30 | 55 / 76 / 50 | **57 / 77 / 47** | 41 / 71 / 42 | 60 / 76 / 48 |
| Class 12 Chemistry | 31 / 64 / 34 | 62 / 79 / 57 | **64 / 79 / 59** | 49 / 77 / 38 | 67 / 81 / 61 |
| Class 12 Biology | 34 / 67 / 36 | 58 / 80 / 56 | **61 / 81 / 52** | 47 / 75 / 42 | 60 / 79 / 53 |

Cells are **strict % / topic % / marks %**, means over 15 sets.
\*Ceiling = a forecaster that knows the real 2026 family mix (taken from the other 14 sets) and fills the paper without constraints, an upper bound for any single paper.

**Readings:**
1. **Real signal everywhere.** The best model beats random by 26–33 points on strict match in every series. All paired 95% CIs exclude zero.
2. **Class 12 is close to its ceiling.** B3 is within 3–4 points of the best possible in Physics and Chemistry, and *at* the ceiling in Biology. Class 12 papers are more predictable than Class 10: strict match is 57–64% vs 43%.
3. **The paper-constraint layer helped Class 10 but hurts Class 12** (−8 to −15 points strict). Class 12 quotas come from a single sample paper at chapter level, which is too specific; a coarser unit-level or multi-year quota should fix it. *For Class 12, B3 is the model to use.*
4. **Plain frequency is a strong baseline.** B3 beats B1 by only 1–8 points on strict match, and is equal or slightly worse on marks in some series.

## Learning year by year (adaptive vs frozen at 2019)

The same model (B6), expanding history vs history frozen after 2019, compared by NDCG in 2026:

| Series | Adaptive | Frozen | Difference (95% CI) |
|---|---|---|---|
| Class 10 Science | 0.272 | 0.233 | +0.039 [+0.027, +0.050] |
| Class 12 Physics | 0.293 | 0.256 | +0.038 [+0.026, +0.050] |
| Class 12 Chemistry | 0.347 | 0.290 | +0.057 [+0.044, +0.071] |
| Class 12 Biology | 0.296 | 0.279 | +0.017 [+0.001, +0.034] |

Adding each released paper helps in all four series. Brier score also improves sharply: frozen 0.21–0.23 vs adaptive 0.14–0.17 in Class 12.

## Bigger list / five diverse papers (2026)

| Series | 2× paper-size list: strict / topic | 5 diverse papers practised together: strict / topic / marks | Best single paper of the 5 (strict) |
|---|---|---|---|
| Class 10 Science | 60 / 87 | **83 / 100 / 73** | 41 |
| Class 12 Physics | 63 / 95 | **59 / 100 / 55** | 42 |
| Class 12 Chemistry | 68 / 98 | **73 / 100 / 57** | 49 |
| Class 12 Biology | 77 / 97 | **88 / 100 / 77** | 51 |

The 5 papers in Class 12 were built with the constraint layer, which hurts there. Rebuilt on B3, their coverage should rise.

## Other numbers

* **Near-repeat questions** (cosine ≥ 0.80 to any earlier question): 22% Class 10, 32% Physics, 34% Chemistry, 21% Biology.
* **Calibration:** B3's Brier score beats a constant base-rate forecast in every series. The improvement is 7% for Class 10 and 15–24% for Class 12.
* **May-2026 Class 10 second exam** (unseen, same frozen forecast): 41% strict, 63% topic, 38% marks.

## Caveats

* The labels are automatic, and a manual check of one Class 10 set found that about 2 in 13 counted matches came from labelling errors. True strict rates are therefore probably a few points lower for every model, random included.
* These are interim results on mixed extraction. Re-run after the LlamaParse rebuild with `python -P src/run_subject.py <sci10|phy12|chem12|bio12>`.
