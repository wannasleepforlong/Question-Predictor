# Literature search: exam question forecasting

**Date of search:** 30 November 2026
**Purpose:** novelty check before writing a paper (proposal §3.7)
**Status:** first-pass web search. Not yet a full systematic review (see §6).

---

## 1. Search log (reproducible)

| # | Query | Engine | Closest relevant hits |
|---|---|---|---|
| 1 | predicting examination questions from previous year question papers machine learning | web (standard) | Learnova PYQ analyser (Atlantis Press); RAKE maths question prediction (IJERT); UKM thesis on topic classification; Bloom classification (AGRIS 2016) |
| 2 | exam question paper prediction topic modelling past papers forecast next year | web (standard) | **Ofqual "Predicting predictability" (2020)**; Mohanty & Dutta 2024 (LDA) |
| 3 | "question paper" prediction CBSE OR university exam deep learning important questions | web (standard) | IRJET RNN/LSTM paper generator; commercial "important questions" sites |
| 4 | Baird predictability high-stakes examinations students perspectives assessment dilemma | web (standard) | **Elwood, Hopfenbeck & Baird 2015**; **Baird et al. 2016** |
| 5 | Ofqual "predicting predictability" … overlap | web (standard) | Ofqual full report and briefing paper (2020); Ofqual predictability studies (2008) |
| 6 | exam predictability teaching to the test score inflation Koretz | web (standard) | **Jennings & Bearak 2014**; Koretz on score inflation |
| 7 | ForecastBench dynamic benchmark AI forecasting … leakage-free | web (standard) | **ForecastBench (ICLR 2025)** |
| 8 | LLM data contamination exam benchmarks released after training cutoff … | web (standard) | **LiveCodeBench**; LiveBench; ACL 2026 critique of post-cutoff decay |
| 9 | large language model predict exam questions … 2025 | web (standard) | LLM item-difficulty estimation (arXiv 2508.03294; ENEM 2026; AIME-Con 2026); AI-generated exams field study. **No LLM exam-content forecasting found** |
| 10 | Gaokao exam point prediction knowledge point forecasting past exams | web (standard) | **GAOKAO-Eval** (annual, post-release evaluation); knowledge-point network of NCEE papers (arXiv 2407.13161) |
| 11 | multiple choice learning … oracle loss Guzman-Rivera | web (standard) | **Guzman-Rivera et al. NeurIPS 2012**; sMCL (Lee et al. 2016) |
| 12 | submodular coverage diversified ranking MMR guarantee | web (standard) | MMR (Carbonell & Goldstein 1998); greedy guarantees for max-coverage and ordered diversification |
| 13 | forecasting future exam content from historical exam papers chronological evaluation … | web (**extended**) | ForecastBench; Bench to the Future (pastcasting); OracleProto; "LLM evaluation is a forecasting problem". **No exam-content forecaster found** |

**Inclusion criterion:** work that forecasts, analyses or evaluates the predictability of exam content, plus the closest methods for temporal and contamination-free evaluation and for producing several diverse outputs.

**Excluded:**
* Commercial "important questions" and "predicted paper" sites (no method or evaluation).
* Gaokao admission-score prediction (forecasts cut-off marks, not exam content).
* LLM question-*answering* benchmarks, except as contamination evidence.

## 2. What exists, grouped by strand

### A. Computational analysis of past papers (closest application area)
* **Mohanty & Dutta (2024)**, *Enhancing Exam Preparation through Topic Modelling and Key Topic Identification*, J. Artificial Intelligence 6(1). DOI 10.32604/jai.2024.050706. Layout segmentation, OCR and LDA rank important topics in a historical collection. *No chronological forecast, no held-out future paper, no probabilities.*
  > ⚠ The proposal's reference [4] lists the authors as "Dutta & Mohanty". Crossref gives the order **Mohanty, S., & Dutta, R.**
* **Learnova (Atlantis Press)**, RAKE-based maths "question prediction" (IJERT), and similar student/project systems. They use frequency or keyword ranking of past-paper topics, with no leakage-free evaluation or validated accuracy.
* **Topic and Bloom classification** of exam questions (UKM thesis 2024; AGRIS 2016; SPIE knowledge-point tagging). Useful for our labelling step, not forecasting.
* **Knowledge-point network of Gaokao papers** (arXiv 2407.13161). Structural analysis of past exams, explicitly not a forecaster.

### B. Exam predictability in educational assessment research (closest *conceptual* area)
* **Ofqual (2020)**, *Predicting predictability*. Teachers predicted GCSE History, AS Politics and A-level Psychology papers; experts rated the overlap with live papers. It distinguishes "good" from "bad" predictability. *Human prediction, 3 subjects, one cycle, no computational model.* The report is the main human-expert benchmark to compare against.
* **Elwood, Hopfenbeck & Baird (2015)**, *Predictability in high-stakes examinations: students' perspectives on a perennial assessment dilemma*, Research Papers in Education. DOI 10.1080/02671522.2015.1086015. Qualitative study, Irish Leaving Certificate.
* **Baird, Caro, Hopfenbeck et al. (2016)**, *Student perceptions of predictability of examination requirements and relationship with outcomes…*, Irish Educational Studies. DOI 10.1080/03323315.2016.1227719. Survey of 1,002 students: believing that narrowing study is a good tactic was negatively related to exam scores.
* **Jennings & Bearak (2014)**, *"Teaching to the Test" in the NCLB Era: How Test Predictability Affects Our Understanding of Student Performance*, Educational Researcher. DOI 10.3102/0013189X14554449. Measures item-content predictability in US state tests and its link to score gains.
* **Koretz** (score inflation). Predictability is a necessary condition for inflated scores.

### C. Leakage-free and prospective forecasting evaluation (closest *methodological* area)
* **Karger et al. (2025)**, *ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities*, ICLR 2025, arXiv 2409.19839. Only questions unresolved at submission, so leakage is impossible by construction. Superforecasters beat LLMs.
* **Bench to the Future** (FutureSearch, 2025), arXiv 2506.21558. "Pastcasting": forecasting resolved questions from a past viewpoint. It also warns that models may already know outcomes.
* **Jain et al. (2024)**, *LiveCodeBench*, arXiv 2403.07974. Evaluates only on problems released after the model's cutoff; sharp post-cutoff drops are evidence of contamination. An ACL 2026 paper questions whether that decay is purely memorisation.
* **Lei et al. (2024)**, *GAOKAO-Eval*, arXiv 2412.10056. Annual exam-based LLM evaluation using models released before each exam. *Answering exams, not predicting them.*
* Classical foundations already in the proposal: Tashman (2000); Hewamalage et al. (2023); Gama et al. (2014); Gneiting & Raftery (2007).

### D. Producing a diverse set of outputs (for the 5-paper method)
* **Guzman-Rivera, Batra & Kohli (2012)**, *Multiple Choice Learning: Learning to Produce Multiple Structured Outputs*, NeurIPS 2012. "Oracle loss": the score of the best of M outputs, which is exactly our *best-of-5* metric.
* **Lee et al. (2016)**, *Stochastic Multiple Choice Learning for Training Diverse Deep Ensembles*, arXiv 1606.07839.
* **Carbonell & Goldstein (1998)**, MMR, plus the submodular max-coverage literature: greedy selection has a (1−1/e) guarantee for weighted coverage. This is the theory behind our "practise all 5" coverage objective.

### E. LLMs and exam items (adjacent, not forecasting)
* LLM estimation of item difficulty (arXiv 2508.03294; ENEM study arXiv 2602.06631; AIME-Con 2026 papers); LLM-generated exams (arXiv 2508.08314). Useful for the question-generation part, and they confirm that no one is benchmarking *content forecasting*.

## 3. Gap analysis

| Capability | Strand A (past-paper analysis) | Ofqual / Baird (human predictability) | ForecastBench / LiveCodeBench | **This work** |
|---|---|---|---|---|
| Exam *content* as the forecast target | partly (topics) | ✓ (human) | ✗ | ✓ |
| Strict chronological / leakage-free protocol | ✗ | ✓ (live papers) | ✓ | ✓ |
| Computational, reproducible forecaster | ✓ (no evaluation) | ✗ | ✓ | ✓ |
| Calibrated probabilities, proper scoring | ✗ | ✗ | ✓ | ✓ (Brier) |
| One-to-one graded matching against the real paper | ✗ | expert overlap ratings | n/a | ✓ |
| Multi-year rolling origins | ✗ | ✗ (one cycle) | ✓ | ✓ (6 origins) |
| Quantified *ceiling* of predictability | ✗ | ✗ | ✗ | ✓ (oracle, 2026) |
| Diverse multi-paper forecasting | ✗ | ✗ | ✗ | ✓ |
| Contamination-aware LLM forecasting | ✗ | ✗ | partly (general events) | planned |
| Prospective pre-registered exam forecast | ✗ | ✗ | ✓ (general events) | planned (2027) |

## 4. Novelty verdict (honest)

**Not novel, so do not claim:**
* "First to predict exam questions" (student systems and Mohanty & Dutta exist).
* "First to study exam predictability" (Ofqual, Baird, Jennings & Bearak).
* "First leakage-free forecasting benchmark" (ForecastBench).
* "First diverse multi-output method" (MCL, MMR, submodular coverage).

**Appears novel**, since nothing found does it. Verify with a full systematic search before claiming:
1. A **computational, chronologically validated forecaster of national exam content** with proper scoring and one-to-one graded matching.
2. **Measuring a predictability ceiling** for exams: how much of a paper is forecastable even with perfect knowledge of the year's topic mix, and how this varies by board, subject and year. This links the forecasting literature to Ofqual and Baird's "good vs bad predictability" debate with numbers rather than opinions.
3. **A prospective, pre-registered exam-content forecast** (2027), the ForecastBench principle applied to exams. Exams are a natural testbed because they resolve on a known date with an official public answer.
4. **Diverse multi-paper forecasting as coverage optimisation**: a new application of MCL and submodular coverage, with the trade-off between best-of-M and coverage measured empirically (83% vs 45% coverage).
5. **Contamination-aware LLM forecasting of exams**: LLMs with cutoffs before and after the exam, separating forecasting from memory. This builds on LiveCodeBench and GAOKAO-Eval but applied to *prediction*, not answering.

**Positioning sentence for the paper:**
> Prior work has either analysed past exam papers without forecast evaluation, studied exam predictability through human judgement, or built leakage-free benchmarks for general-event forecasting. We bring these together: a leakage-free, prospectively validated benchmark for forecasting national exam content, which measures how predictable high-stakes exams actually are.

## 5. Implications for the study design

* Use **Ofqual's teacher-prediction protocol** as a human baseline. Even a small study with 3–5 CBSE teachers predicting the 2027 paper would be very persuasive.
* Report **"good vs bad predictability"** explicitly: format/structure predictability (high, intended) vs content predictability (our measured ceiling).
* Cite **MCL oracle loss** for best-of-5 and **submodular max-coverage** for practise-all-5; state the (1−1/e) greedy guarantee only after checking the exact theorem conditions.
* Follow **ForecastBench**: publish frozen forecasts with timestamps before the exam.
* Address the **ACL 2026 critique**: post-cutoff performance drops are not purely memorisation, so design the contamination analysis carefully.

## 6. Limitations of this search and what remains for a systematic review

* Web search only (13 queries), mostly read at snippet or abstract level. Full texts not yet read: the Ofqual report (its overlap figures were not retrieved), Elwood et al., Baird et al., and Jennings & Bearak.
* Still to search: **Google Scholar, Scopus/Web of Science, ERIC, ACL Anthology, the EDM/AIED proceedings, IEEE Xplore**; **Chinese-language** literature (e.g. 高考 考点预测, 命题规律); **Indian** journals and theses (Shodhganga) on question-paper analysis; Cambridge Assessment and AQA research reports on predictability.
* Reference verification: DOIs checked on Crossref and arXiv IDs on the arXiv API (30 Nov 2026). The NeurIPS 2012 MCL paper has no DOI; cite the proceedings entry.

## 7. Sources

* Ofqual (2020) Predicting predictability: https://www.gov.uk/government/publications/predicting-predictability · full report: https://dera.ioe.ac.uk/37132/1/6714_1_predicting_predictability_fullreport.pdf · briefing: https://dera.ioe.ac.uk/37132/2/Predictability_briefingpaper.pdf
* Ofqual (2008) Predictability studies: https://assets.publishing.service.gov.uk/media/5a7584d4e5274a1242c9ef00/0808_Ofqual-Predictability_Studies_final_report.pdf
* Elwood, Hopfenbeck & Baird (2015): https://doi.org/10.1080/02671522.2015.1086015 · https://ora.ox.ac.uk/objects/uuid:d29bd123-ddb3-4c9d-9434-c0bc86895a61
* Baird et al. (2016): https://doi.org/10.1080/03323315.2016.1227719
* Jennings & Bearak (2014): https://doi.org/10.3102/0013189X14554449
* Koretz: https://www.law.berkeley.edu/files/Koretz_CRP_NCLB_10.10.06.pdf
* Mohanty & Dutta (2024): https://doi.org/10.32604/jai.2024.050706 · https://techscience.com/jai/v6n1/57295
* Learnova: https://www.atlantis-press.com/article/126025320.pdf · Maths question prediction (IJERT): https://www.ijert.org/mathematics-question-prediction-using-natural-language-processing-nlp-k-e-g-o · UKM thesis: https://ftsm.ukm.my/ethesis/file/article/MOUNZIR%20MOHAMED.pdf · Question paper analysis with NLP: https://agris.fao.org/search/en/records/6748d21a7625988a372103af · IRJET: https://issuu.com/irjet/docs/irjet-v11i5153
* ForecastBench: https://arxiv.org/abs/2409.19839 · https://proceedings.iclr.cc/paper_files/paper/2025/hash/ea74e45a229dac70b5b63b28d8934db6-Abstract-Conference.html
* Bench to the Future: https://arxiv.org/abs/2506.21558 · OracleProto: https://arxiv.org/pdf/2605.03762 · LLM Evaluation is a Forecasting Problem: https://arxiv.org/abs/2610.17018
* LiveCodeBench: https://arxiv.org/abs/2403.07974 · LiveBench: https://www.arxiv.org/pdf/2406.19314 · ACL 2026 post-cutoff critique: https://aclanthology.org/2026.acl-long.1693.pdf
* GAOKAO-Eval: https://arxiv.org/abs/2412.10056 · Gaokao knowledge-point network: https://arxiv.org/pdf/2407.13161v1.pdf
* MCL (Guzman-Rivera et al. 2012): https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/gbk_nips2012.pdf · sMCL: https://arxiv.org/abs/1606.07839 · Confident MCL: https://arxiv.org/abs/1706.03475
* Diversification and submodularity: https://arxiv.org/pdf/1203.6397 · https://arxiv.org/pdf/1307.4518v2 · https://arxiv.org/pdf/2412.10944
* LLM item difficulty: https://arxiv.org/abs/2508.03294 · https://arxiv.org/html/2602.06631v1 · https://aclanthology.org/2026.aimecon-wip.55.pdf · AI-generated exams: https://arxiv.org/html/2508.08314v1
