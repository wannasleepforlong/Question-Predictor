# Adaptive temporal forecasting of CBSE Class 10 Science questions: pilot results

**Built on:** `adaptive_temporal_exam_question_forecasting.md` (v1.0)
**Headline test:** forecast the **Feb-2026** CBSE Class X Science (086) board paper using only information available before it (all papers ≤ 2025 plus the official 2025-26 sample paper), freeze the forecast, then score it against all 15 English-medium 2026 sets.
**Backtest:** the same predict → freeze → reveal → score → update loop at every origin: 2020, 2022, 2023, 2024, 2025, 2026.

---

## 1. Data collected (all official CBSE sources)

| Source | Years | Papers (English medium) | Questions |
|---|---|---|---|
| Board main exam (cbse.gov.in) | 2018 (3), 2019 (15), 2020 (15), 2022 (12), 2023 (15), 2024 (15), 2025 (18), 2026 (15) | 108 sets | 3,572 |
| Compartment / supplementary | 2019, 2020, 2022, 2023, 2024, 2025 (3 each) | 18 sets | 567 |
| 2026 second board exam (May 2026) | 2026 | 6 sets | 234 |
| Official Sample Question Papers (cbseacademic.nic.in) | 2019-20, 2022-23, 2023-24, 2024-25, 2025-26 | 5 | 186 |
| **Total** | | **137 papers** | **4,559 questions** |

* No 2021 exam was held (COVID). The 2022 exam was the Term-2 paper (15 questions, 40 marks, half the syllabus).
* Punjabi/Urdu-medium and visually-impaired variants were excluded.
* 2016–2017 archives exist but predate the 2018 pattern, so they were not used.
* **Extraction (no local OCR layer):** 90 text-layer PDFs were read with PyMuPDF. The 42 scanned PDFs (~1,040 pages) went through **LlamaParse**. Bilingual Hindi/English layouts and the legacy Hindi fonts (2018, 2019) are filtered out at line level.
* **Segmentation quality:** every paper produced its full question count (27/30/15/39) except one question in one set (2023 31/4/2 Q36). Parsed marks total 80 (40 for 2022) on almost every paper; 2026 papers come out at 76–80 because marks are printed per question in that format.

## 2. What was built (maps to the proposal's architecture)

| Proposal module | Implementation |
|---|---|
| 1 Ingestion | `src/extract.py`: PyMuPDF or LlamaParse; manifest records the extractor for each paper |
| 2 Knowledge base | `src/segment.py`, `src/sqp.py` → `data/questions.jsonl`: question ID, paper, year, kind (main/comptt/second/sqp), number, marks, format |
| 2 Syllabus ontology | `src/taxonomy.py`: 16 NCERT chapters → **62 topics**, with versioned syllabus scope (full 2018–20, Term-2 2022, rationalised 2023+) |
| 2 Question family | `family = (topic, format band)`. Bands: objective (MCQ/A-R/1-mark), short (2–3 marks), long (5 marks), case (4-mark source-based) |
| 3 Feature builder | per-year, per-family fraction of sets where the family appears ≥ k times (k = 1..3) |
| 4 Forecasting engine | B0–B4 baselines, B6 (Beta-binomial + paper constraints), B7 (B6 + nested chronological re-tuning) |
| 5 Candidate generator | Retrieval: the most central and recent historical question of each family (no LLM; see §7) |
| 6 Paper-constraint layer | (unit × band) slot quotas from the target session's **official SQP / blueprint**, published before the exam |
| 7 Immutable registry | `forecasts/*.json`: append-only, timestamp, info cutoff, data hash, code hash, config, full bank and probabilities |
| 8 Evaluator | graded relevance 0–4, **maximum-weight one-to-one (Hungarian) matching**, NDCG@K, P/R@K, marks-weighted recall, Brier score |
| 9 Adaptation | expanding window + new SQP each origin; hyperparameters (λ, m) re-selected only on earlier origins |

**Leakage guards:**
* History for target year *t* is restricted to main and compartment papers of years < t, plus the SQP released for session *t*.
* An assertion in `make_forecast` blocks any main/compartment/second-exam paper from year ≥ t.
* The May-2026 second exam is never used as history.

**Syllabus mapper accuracy.** This is an audit by the assistant acting as single annotator, not an expert panel. On a held-out random sample of 60 questions not used for tuning:
* topic correct: **≈ 87%**
* chapter correct: **≈ 95%**

Errors are mostly multi-part questions spanning two topics and a few extraction-garbled items.

## 3. Headline result: the 2026 paper, forecast from ≤ 2025

Bank size K = 39 (the paper's question count). Values are means over the 15 actual 2026 sets.

| System | NDCG@39 | Strict recall (same family) | Topic recall (grade ≥ 2) | Marks-weighted recall | Brier |
|---|---|---|---|---|---|
| B0 syllabus-stratified random (10 seeds) | 0.164 | 17.1% | 49.8% | 18.7% | 0.192 |
| B1 historical frequency | 0.234 | 35.4% | 60.5% | 34.8% | 0.125 |
| B2 recency-weighted frequency | 0.250 | 38.8% | 60.7% | 28.3% | 0.122 |
| B3 Beta-binomial (hierarchical prior) | **0.276** | **43.1%** | **63.6%** | 31.3% | **0.118** |
| B4 retrieval / repeat-question baseline | 0.218 | 35.2% | 54.0% | 29.8% | – |
| **B6 Beta-binomial + paper constraints** | 0.271 | 39.8% | 62.4% | 33.6% | **0.118** |
| B7 B6 + per-origin re-tuning | 0.267 | 39.0% | 61.2% | 32.0% | 0.118 |
| Static system frozen at 2019 (no new papers) | 0.228 | 35.7% | 58.1% | 27.9% | 0.156 |

**Paired bootstrap over the 15 sets (B6 minus comparator, 95% CI):**
* NDCG vs random: **+0.108** [0.098, 0.117]
* NDCG vs frequency: **+0.038** [0.029, 0.045]
* NDCG vs repeat-retrieval: **+0.054** [0.044, 0.064]
* NDCG vs static (non-adaptive): **+0.043** [0.031, 0.057]
* Strict recall vs static: +4.1 pts [2.4, 5.6]
* Marks-weighted recall vs static: +5.7 pts [2.9, 8.5]
* Marks-weighted recall vs frequency: −1.2 pts [−4.6, +2.3], **not significant**

**In plain terms:** with a 39-item bank, roughly **4 in 10 of the actual 2026 questions** are matched one-to-one by a forecast item of the same topic *and* format. About **6 in 10** are matched at topic level. Random selection achieves 17% and 50%.

**Bank-size sensitivity (B6, 2026):**

| K | 20 | 39 | 59 | 78 | 117 |
|---|---|---|---|---|---|
| Strict recall | 24% | 40% | 52% | **60%** | 76% |
| Topic-level recall | 37% | 62% | 78% | **87%** | 98% |
| Marks-weighted recall | 20% | 34% | 44% | 49% | 66% |
| Precision (strict) | 47% | 40% | 35% | 30% | 25% |

A 2× bank (78 items) covers 60% of the paper at family level and 87% at topic level.

**May-2026 second board exam (6 sets), using the same frozen forecast:** B6 NDCG 0.280, strict recall 41%, topic recall 63%, marks recall 37.5%. Performance carries over to an unseen paper from the same session.

**Exact-wording ceiling:**
* Only **21.7%** of 2026 questions have a close wording match (cosine ≥ 0.80) anywhere in 2018–2025 + SQP; **9.4%** at ≥ 0.85.
* The retrieved candidate wording is near-identical (grade 4) for only ~1.5% of questions.

This supports the proposal's central design choice: **forecast question families, not strings.** CBSE rewrites most items even when the concept and format recur.

## 4. Rolling-origin backtest (all origins)

NDCG@K (K = paper size: 30 / 15 / 39 / 39 / 39 / 39):

| System | 2020 | 2022 | 2023 | 2024 | 2025 | 2026 | mean 2023–26 |
|---|---|---|---|---|---|---|---|
| B0 random | 0.139 | 0.170 | 0.155 | 0.160 | 0.160 | 0.164 | 0.160 |
| B1 frequency | 0.166 | 0.264 | 0.216 | 0.237 | 0.230 | 0.234 | 0.229 |
| B2 recency | 0.183 | 0.284 | 0.214 | 0.264 | 0.254 | 0.250 | 0.245 |
| B3 Beta-binomial | 0.176 | 0.206 | 0.211 | 0.292 | 0.263 | 0.276 | **0.261** |
| B4 retrieval | 0.199 | 0.170 | 0.219 | 0.221 | 0.188 | 0.218 | 0.212 |
| B6 + constraints | 0.194 | **0.304** | 0.215 | 0.292 | 0.254 | 0.271 | 0.258 |
| B7 adaptive (re-tuned) | 0.194 | 0.305 | 0.210 | 0.276 | 0.253 | 0.267 | 0.251 |
| Static (frozen 2019) | 0.174 | 0.246 | 0.223 | 0.221 | 0.227 | 0.228 | 0.225 |

Strict recall per year for B6: 29%, 58%, 37%, 43%, 39%, 40%. Brier score for B3/B6: 0.145, 0.208, 0.135, 0.120, 0.123, 0.118. Brier improves steadily as history grows.

**Ablations (B7 with one component removed; mean NDCG 2023–26, full model = 0.251):**

| Ablation | NDCG | Reading |
|---|---|---|
| Static: no new papers after 2019 | 0.225 | **Largest drop. Adding each released paper is what helps (H3 supported)** |
| No syllabus-version scope mask | 0.244 | Scope matters most at syllabus changes (2022: 0.305 → 0.180; 2023: 0.210 → 0.166) |
| No SQP evidence | 0.251 | No average gain; helps only at the 2023 format change (0.210 vs 0.197) |
| No compartment papers | 0.252 | Negligible |
| No recency decay (λ = 1) | 0.256 | Recency is **not** reliably helpful beyond the Beta-binomial prior (H1 only partly supported) |
| No paper-constraint layer | 0.256 | Essential at a **format change** (2022: 0.305 vs 0.195), neutral in stable years |

**Calibration (family-level probabilities, pooled over 6 origins, ~16k family–paper events):**
* B3: Brier **0.130** vs climatology 0.140 (≈ 7% skill)
* B1 frequency: Brier 0.142, *worse* than climatology
* B3 is well calibrated below 0.4 and **over-confident at 0.4–0.8**: forecasts of ~0.55 occur ~42% of the time. The pooled origins include the 2022/2023 format shocks, so the probabilities are useful for ranking but should be presented as approximate (proposal §3.6).

## 5. Where the 2026 forecast went wrong

**Chapter marks share** (bank vs actual 2026):

| Chapter | Bank | Actual |
|---|---|---|
| Electricity | 15.7% | 9.8% |
| Heredity | 9.4% | 4.8% |
| Metals and Non-metals | 2.5% | 8.1% |
| Light | 6.3% | 9.1% |

So Electricity and Heredity were over-weighted, and Metals and Light under-weighted.

**Most-missed families** (frequent in 2026, absent from the 39-item bank):

| Family | Appeared in | Forecast p |
|---|---|---|
| Salts, short | 80% of sets | 0.35 |
| Magnetic field lines, objective | 80% of sets | 0.41 |
| Photosynthesis, objective | 67% of sets | 0.35 |
| Soaps, long | 60% of sets | 0.05 |

Most of these had moderate probability and were just outside the bank cutoff (ranking errors, proposal §12). "Soaps, long" was a genuine surprise.

**Failure types seen:**
* ranking (correct family just below the cutoff);
* format error (right topic, wrong band);
* a few taxonomy and extraction errors (e.g. Hindi-only blocks in a handful of 2026 items).

## 6. Answers to the proposal's research questions (pilot-scale)

* **RQ1 (structured features beat frequency):** **Mostly.** B3 beats B1 on NDCG at 3 of 4 origins in 2023–26 (+0.03 to +0.06; 2023 is a tie, −0.005) and on Brier at 5 of 6 origins (not 2022). Recency alone (B2) is between the two.
* **RQ3 (sequential adaptation helps):** **Yes.** The expanding-window system (B6) beats the frozen 2019 system at 5 of 6 origins (2023 is the exception), by +0.03 to +0.07 NDCG from 2024 on. Per-origin hyperparameter re-tuning (B7) adds **no** gain over fixed defaults: with ≤ 5 inner origins, tuning is noise. The paper-constraint layer and syllabus versioning are the adaptation mechanisms that pay off at structural changes.
* **RQ4 (probabilistic model is calibrated):** Partly. It beats climatology and frequency but is over-confident in the upper range.
* **RQ2 / RQ5 (LLM generation, multi-agent):** **Not tested.** See §7.

## 7. Limitations and honest caveats

1. **Pilot scale.** One subject, 6 forecast origins, and two structural breaks (2022 Term-2, 2023 rationalisation and new format). Per the proposal §9.2, this is a controlled pilot, not a general claim.
2. **Labels are automatic.** The mapper (keyword evidence + MiniLM embeddings + syllabus scope) is ~87% topic-accurate on an internal audit. The proposal's two-annotator human gold standard and agreement statistics have **not** been done; this is the most important next step.
3. **Matching is automatic.** Grades 1–3 come from the family/topic/chapter labels, grade 4 from embedding similarity ≥ 0.80. Human adjudication of matches (proposal §8.1) is pending.
4. **No LLM components yet (B5, B8).** No LLM API key was configured. More importantly, any LLM trained on data up to 2026 has likely **seen the 2023–2026 papers**, so an honest backtest needs a model with a training cutoff before each origin, or a prospective test on the 2027 paper.
5. **Candidate wording is retrieved, not generated.** It is a real past CBSE question for the forecast family, so it is answerable and in-syllabus by construction, but it is not novel.
6. **2026 marks parsing** depends on printed marks per question; a few questions fall back to a length heuristic.
7. Different sets in the same year are not independent draws (shared blueprint, overlapping items). Bootstrap CIs over sets are therefore optimistic about year-to-year generalisation.

## 8. Recommended next steps

1. Human-annotate ~400 questions (2 annotators, κ), and adjudicate the 2026 matches. Then re-run `forecast.py`; the registry keeps the old versions.
2. Add a second subject (Class 10 Maths, same CBSE archive) and Class 12 Physics, Chemistry and Biology for more independent series.
3. Freeze a **prospective 2027 forecast** in the registry before the Feb-2027 exam. This is the only fully contamination-free test, especially for any LLM component.
4. Add an LLM wording generator (constrained by family + retrieved evidence) and test it against retrieval on expert-rated quality, keeping probabilities with the statistical model.
5. Improve calibration (e.g. isotonic on earlier origins) and the within-unit chapter allocation, which caused the Metals and Electricity errors.

## 9. Files

* `results/forecast_2026_bank.md` / `.csv`: the frozen 39-item 2026 forecast (probability, family, retrieved candidate question, evidence IDs, hit rate in the actual sets)
* `results/2026_set_31-1-1_side_by_side.md`: one actual 2026 paper, question by question, against its matched forecast item
* `results/2026_actual_vs_predicted_all_sets.csv`: the same for all 15 sets (585 rows)
* `results/backtest.json`, `results/analysis.json`: all metrics, ablations, calibration tables, bootstrap CIs
* `forecasts/`: immutable forecast registry (132 records)
* `data/questions_labelled.jsonl`: 4,559 segmented and labelled questions
