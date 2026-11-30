# Adaptive Temporal Forecasting of Examination Questions

## Research proposal, system design, and evaluation protocol

**Version:** 1.0  
**Prepared:** 29 November 2026  
**Target setting:** Annual examinations; forecast a ranked bank of specific candidate questions for the next examination using the syllabus and previously released papers.

---

## 1. Executive summary

The proposed system should not be treated as a conventional question-generation application. Its central task is **forecasting which assessable question concepts and question forms are likely to appear in a future examination**, then expressing those forecasts as a ranked bank of candidate questions.

The recommended method combines:

1. **Temporal forecasting:** learn from the history available before each examination year.
2. **Question and syllabus understanding:** map every historical question to a stable syllabus concept, learning outcome, skill, cognitive operation, format, and marks band.
3. **Evidence-grounded generation:** generate candidate question wordings for forecasted question families, using historical examples and the official syllabus.
4. **Sequential adaptation:** after the actual paper is released, evaluate the frozen forecast, diagnose its errors, add the new paper to the historical record, and update the next forecast.
5. **Strict chronological evaluation:** simulate this cycle over historical years so that each past paper is predicted without access to that paper or any information released after it.

The closest methodological foundations are **rolling-origin forecasting evaluation** and **prequential (predict-then-update) evaluation**. Concept-drift research is relevant because examination patterns and syllabi can change over time. Educational question-generation research is relevant to generating and judging the candidate questions, but it is not a substitute for forecasting evaluation.

### Recommended research framing

**Adaptive Temporal Forecasting of Examination Question Families: An Evidence-Grounded, Prequential Approach**

The system should forecast a stable *question family*—a syllabus concept combined with the skill being assessed, question form, cognitive demand, and expected marks band—and then generate one or more natural-language candidate questions for that family. This is more scientifically defensible than claiming to predict the exact wording of a future paper.

### Main recommendation

Build and evaluate a simple statistical baseline first. Add retrieval, an LLM, and multi-agent coordination only as separately testable components. The main research claim should be that **sequential evidence-based adaptation improves future-year forecasting over non-adaptive and simpler baselines**, not merely that a multi-agent system can generate plausible questions.

---

## 2. Problem definition

### 2.1 Inputs available at forecast time

For an examination in year `t + 1`, the system may use only information that was legitimately available before that examination:

- The official syllabus and the applicable syllabus version.
- Previous-year question papers available before the forecast cutoff.
- Official marking schemes and answer keys released for those earlier papers.
- Official sample papers, examination blueprints, or assessment guidelines published before the target examination.
- Other explicitly approved pre-examination material, provided its publication date and provenance are recorded.

The system must not use the target year's actual paper, post-exam discussions, leaked material, unofficial answer analyses published after the exam, or any artifact that contains target-year questions.

### 2.2 Output

The main output is a **ranked predicted question bank**. Each entry should include:

- Candidate question text.
- Canonical question-family identifier.
- Syllabus unit, chapter, topic, and learning outcome.
- Skill or cognitive operation being assessed.
- Question type and expected response format.
- Predicted marks band.
- Estimated probability or calibrated confidence that the question family appears.
- Rank in the predicted bank.
- Evidence from earlier papers and syllabus sources.
- Explanation of why it is forecast.
- Uncertainty and any known limitations.

The system may additionally generate a predicted paper that respects the known paper structure. That should be a secondary output, because assembling a plausible paper and forecasting which content will actually appear are different tasks.

### 2.3 What counts as a prediction?

A string of words is too fragile to be the fundamental unit of prediction. For example:

- Forecast wording: “Explain binary search and analyse its time complexity.”
- Actual wording: “Describe the binary search algorithm. State its best- and worst-case complexities.”

These are different strings but may represent the same assessed construct.

Represent each assessable item using a structured tuple:

`QuestionFamily = (syllabus_concept, learning_outcome, skill, cognitive_operation, question_format, marks_band)`

For example:

`(Binary Search, search in a sorted sequence, trace/analyse, application, algorithm + complexity, 5 marks)`

The system predicts the probability and rank of these stable families. An LLM can then produce plausible example phrasings. The exact wording is an *illustration* of the forecast, not the probabilistic event itself.

This representation also makes evaluation possible when the next year's examiner changes wording while retaining the same underlying concept or skill.

### 2.4 Formal formulation

Let:

- `S_t` be the official syllabus and assessment specification available before year `t`.
- `D_<t` be all eligible examination evidence from years before `t`.
- `F_t` be the set of candidate question families in scope for year `t`.
- `Y_(t,f) = 1` if family `f` is represented in the actual paper for year `t`, and `0` otherwise.
- `X_(t,f)` be the historical, syllabus, and assessment-pattern features for family `f` available before year `t`.

The forecasting task is:

`P(Y_(t,f) = 1 | S_t, D_<t, X_(t,f))`

The system ranks families by their predicted likelihood, selects a fixed-size or fixed-budget candidate bank, and generates candidate wording for selected families.

The future paper is a set of related questions subject to constraints such as total marks, number of questions, section structure, compulsory items, optional choices, and syllabus coverage. The family-level events are therefore not necessarily independent. The system should forecast family probabilities first and, when generating a complete paper, apply a separate constrained-selection step.

---

## 3. Research foundations and related work

The literature relevant to this problem comes from several neighbouring fields. The distinction between them is important.

### 3.1 Rolling-origin forecasting evaluation

Tashman's review of out-of-sample forecasting evaluation discusses fixed versus rolling origins, recalibration, rolling windows, and the need for multiple test periods. Its central lesson for this project is that forecasts must be evaluated at origins that precede the outcomes being predicted. [1]

Hewamalage, Ackermann, and Bergmeir provide a more recent tutorial on common forecasting-evaluation pitfalls. They discuss temporal partitioning, data leakage, unsuitable error measures, non-stationarity, and the danger of claiming superiority without suitable benchmarks and sufficient data. [2]

**Application here:** simulate a real deployment. Before predicting the 2023 examination, expose the system only to eligible data through 2022. Freeze the 2023 prediction. Reveal the actual 2023 paper only after the forecast has been stored. Then update the system and predict 2024.

This is much stronger than randomly splitting individual questions into train and test sets. Random question-level splits can place near-duplicates or questions from the same examination year in both sets, and they allow future information to influence the apparent performance.

### 3.2 Prequential evaluation and concept drift

In online learning, a common evaluation pattern is to predict an incoming observation, evaluate that prediction after the label arrives, and then use the newly observed example for future learning. This is commonly described as a predict-then-update or prequential pattern.

Gama et al.'s survey defines concept drift in terms of changes over time in the relationship between the input and target, and reviews adaptation strategies and evaluation methods. [3]

**Application here:** examination patterns can change because of syllabus revisions, new assessment blueprints, different setters, changes in the balance of question types, or shifts in cognitive demand. The system should not assume that old frequencies remain permanently valid.

The yearly sequence is:

`forecast year t → store forecast → reveal actual paper t → score forecast → diagnose errors → update → forecast year t+1`

This is the central loop of the proposed research.

### 3.3 Topic identification from historical examination papers

Dutta and Mohanty's 2024 study, *Enhancing Exam Preparation through Topic Modelling and Key Topic Identification*, proposes a pipeline involving document-layout segmentation, text extraction/OCR, and Latent Dirichlet Allocation to identify and rank important topics in historical examination papers. [4]

This is a close application-level antecedent. However, topic identification from a historical collection is not the same as a blind chronological forecast of a future paper. The proposed work should build on the topic-mapping idea but add explicit temporal cutoffs, year-by-year forecasts, item-level semantic matching, and sequential adaptation.

### 3.4 Automatic question generation (AQG)

Kurdi et al.'s systematic review surveys educational automatic question generation and identifies challenges including question quality, question forms, controlled difficulty, and evaluation. [5]

Mulla and Gharpure review question-generation methodologies, datasets, evaluation metrics, and applications. [6]

Dong et al.'s 2025 review of educational question generation highlights future needs around specialised educational datasets, controllable cognitive and difficulty levels, multimodal inputs, and automatic evaluation. [7]

Alsaadi, Alahmadi, and Jamal's October 2026 systematic review of Bloom-aligned question generation reports that recent studies frequently use prompt-based approaches; expert evaluation appears more often than automatic evaluation; and there is no unified evaluation rubric across the reviewed studies. It organises question-quality evaluation into educational, linguistic, and Bloom-alignment dimensions. [8]

**Application here:** AQG methods can help turn a predicted question family into one or more readable candidate questions. But a fluent, syllabus-relevant question is not necessarily likely to appear in the next examination. Forecast accuracy and generated-question quality must be measured separately.

### 3.5 Semantic matching and ranked retrieval

BERTScore compares contextual token representations rather than relying only on exact word overlap. It was introduced as an automatic text-generation metric and reported stronger correlation with human judgements than several surface-form metrics in its evaluated settings. [9]

Järvelin and Kekäläinen's work on graded relevance argues that retrieval evaluation should distinguish highly relevant results from only partially relevant ones, rather than reducing every match to a simple yes/no label. [10]

**Application here:** semantic similarity can identify likely candidate matches between a prediction and an actual question, but it must not be treated as definitive proof that two questions assess the same learning outcome. Use it to shortlist pairs for human or expert adjudication. Use graded relevance to distinguish topic overlap from genuine question-family matches.

### 3.6 Probabilistic forecast evaluation

Gneiting and Raftery explain strictly proper scoring rules, including the Brier score and logarithmic score, for evaluating probabilistic forecasts. Proper scoring rules reward honest probability estimates rather than only correct rankings. [11]

**Application here:** if the system reports a 70% chance that a question family appears, evaluate whether events assigned probabilities near 70% occur at roughly that rate across a sufficiently large set of comparable forecasts. Do not label an arbitrary LLM confidence statement as a calibrated probability.

### 3.7 Research gap and contribution

The closest literature establishes separate pieces of the problem:

- Topic modelling and key-topic identification from past papers.
- Automatic generation of educational questions.
- Question-quality assessment and Bloom alignment.
- Chronological forecasting evaluation and concept-drift adaptation.

The proposed contribution is to integrate these into a single **temporal examination-forecasting benchmark and adaptive forecasting pipeline**. In particular, evaluate whether feedback from earlier examination years improves forecasts of later years under strict chronological constraints.

This is a promising research gap, not yet a definitive novelty claim. Before submission, conduct a reproducible systematic search for work using terms such as *exam question prediction*, *examination forecasting*, *question paper prediction*, *temporal question prediction*, *past-paper forecasting*, *adaptive assessment forecasting*, and *educational question generation*. Record databases, dates, queries, inclusion criteria, and excluded papers. Do not claim that no prior work exists based only on this initial literature map.

---

## 4. Proposed system architecture

The system should be modular. Each module should produce structured, inspectable output rather than relying on free-form agent conversation as the only record.

```text
                OFFICIAL SYLLABUS + PAST PAPERS
                              |
                              v
                 1. Document Ingestion Layer
          PDF parsing / layout / OCR / question segmentation
                              |
                              v
                 2. Assessment Knowledge Base
        syllabus taxonomy + learning outcomes + question units
                              |
                              v
                 3. Historical Feature Builder
       frequency / recency / marks / format / skill / difficulty
                              |
                              v
                 4. Temporal Forecasting Engine
          statistical baselines + probabilistic model + retrieval
                              |
                              v
                 5. Candidate Question Generator
         question-family evidence -> controlled candidate wording
                              |
                              v
                 6. Ranking & Paper-Constraint Layer
            top-K bank / confidence / marks / section structure
                              |
                              v
                 7. Immutable Forecast Registry
          timestamp + data cutoff + version + full predictions
                              |
                     ACTUAL PAPER RELEASED
                              |
                              v
                 8. Evaluation & Error Diagnosis
       semantic matching / metrics / calibration / failure labels
                              |
                              v
                 9. Controlled Adaptation Layer
          add new evidence / update weights / version prompts
                              |
                              +-----------> next forecast
```

### 4.1 Ingestion and question segmentation

Parse papers into a structured representation. If papers are scanned, use OCR and layout-aware extraction, followed by validation. Preserve page number, question number, subquestion hierarchy, section, marks, and source coordinates so that every extracted item can be audited against the original paper.

Do not flatten a multipart question into one unstructured text string. Store both the parent question and its separately assessable subparts. Preserve whether an item is compulsory or an optional alternative.

### 4.2 Syllabus ontology and question taxonomy

Build a controlled syllabus hierarchy:

`Subject → Unit → Chapter → Topic → Subtopic → Learning outcome`

Map each question to one or more nodes in this hierarchy. Also annotate:

- Skill: define, explain, derive, compare, prove, calculate, implement, interpret, evaluate, design, etc.
- Cognitive operation or Bloom category, where the syllabus and question support a defensible label.
- Question form: MCQ, short answer, long answer, numerical, proof, code, case-based, diagram-based, etc.
- Marks band and expected response length.
- Difficulty, only where a defensible rubric or expert annotation exists.
- Whether the question reuses a known template, combines topics, or introduces a new context.

A question can cover multiple syllabus concepts. Use multi-label mappings rather than forcing every question into exactly one chapter.

Create an annotation guide with examples. Have at least two qualified annotators label a sample and report inter-annotator agreement. Resolve disagreements through adjudication. If the taxonomy is unstable, improve it before evaluating the forecasting model.

### 4.3 Canonical question-family representation

The family is the principal prediction unit. It should be stable across paraphrasing and moderate changes in surface form.

Recommended fields:

| Field | Example |
|---|---|
| `family_id` | `DS.SEARCH.BINARY.COMPLEXITY.5M` |
| `topic_id` | `DS.SEARCH.BINARY` |
| `learning_outcome` | Apply binary search to a sorted sequence |
| `skill` | Trace and analyse |
| `cognitive_operation` | Apply / analyse |
| `question_format` | Algorithm plus complexity analysis |
| `marks_band` | 5 marks |
| `canonical_description` | Trace binary search and reason about its complexity |

The exact taxonomy should be adapted to the subject. Avoid overly broad families such as “arrays” or “the French Revolution,” which make semantic matching inflate scores. Avoid excessively narrow families that split obvious paraphrases into different labels.

### 4.4 Historical feature construction

For every topic or question family, calculate features using only data available before the forecast year:

- Number of earlier examination years in which it appeared.
- Number of occurrences and total marks, separately.
- Recency: years since the last appearance.
- Exponentially decayed historical frequency.
- Historical marks share by year.
- Historical question-form distribution.
- Historical cognitive-level distribution.
- Whether it is explicitly emphasised in the current official syllabus or blueprint.
- Whether the syllabus changed, the topic was added, removed, or reweighted.
- Evidence of changes in the paper pattern.

One simple recency-weighted score is:

`R_(t,k) = Σ_(j < t) λ^(t-1-j) * I(topic k appeared in year j)`

where `0 < λ < 1` is selected using only earlier training/validation years. This is a feature or baseline score, not a guaranteed probability.

Do not assume a topic is “due” merely because it has not appeared recently. A rotation effect should be included only if it can be demonstrated on held-out years and is stable across the relevant examination series.

---

## 5. Forecasting methods and baselines

A publishable study needs credible baselines. Start with simple methods and add complexity one component at a time.

### 5.1 Baseline B0: syllabus-stratified random selection

Randomly select eligible question families while respecting the syllabus and approximate paper structure. This establishes a weak reference point. Use multiple random seeds and report the mean and spread.

### 5.2 Baseline B1: historical frequency

Rank families by the proportion of prior examination years in which they appeared:

`frequency(k) = appearances(k) / eligible_prior_years`

This is a transparent, non-adaptive benchmark.

### 5.3 Baseline B2: recency-weighted frequency

Rank families using the decayed score defined above. Select `λ` through inner chronological validation, not by looking at outer test years.

### 5.4 Baseline B3: simple probabilistic model

Use a Beta-Binomial model or a regularised logistic regression on carefully selected historical features. For a basic Beta-Binomial model:

`p_k | data ~ Beta(a + n_k, b + N_k - n_k)`

where `N_k` is the number of eligible prior years and `n_k` is the number in which family `k` appeared. The prior prevents an observed frequency of 0 or 1 from being treated as absolute certainty when data are sparse.

For richer feature modelling:

`logit(P(Y_(t,k)=1)) = β0 + β1*frequency + β2*recency + β3*syllabus_weight + β4*format_history + β5*change_features`

Use regularisation and keep the feature count small when there are few examination years. Do not begin with a deep neural network: annual data typically provide too few independent temporal observations to justify a high-capacity model.

### 5.5 Baseline B4: retrieval-based question prediction

Retrieve historical questions that are similar in topic, learning outcome, skill, and format. Use the retrieved items as examples for the question-family representation and candidate wording.

Retrieval similarity is supporting evidence, not a likelihood estimate. A question's similarity to a past question does not by itself mean it is likely to recur.

### 5.6 Baseline B5: single LLM with structured evidence

Give one LLM:

- The applicable syllabus.
- Structured summaries of earlier papers.
- Historical topic/family statistics computed in code.
- Relevant retrieved examples.
- The target paper's known format and constraints.

Require structured JSON output with candidate family, evidence, rank, predicted marks, and uncertainty. The LLM must not invent historical frequencies; those values should come from the database.

If the LLM emits probabilities, calibrate them on earlier chronological validation folds or label them as uncalibrated confidence scores.

### 5.7 Proposed model: adaptive evidence-grounded forecasting

The proposed system combines:

1. Structured question-family classification.
2. Statistical probability estimates.
3. Retrieval of relevant historical questions and syllabus evidence.
4. LLM generation of candidate wording, constrained by the predicted family.
5. A ranking and paper-constraint layer.
6. Post-exam evaluation and controlled adaptation.

The statistical model should own the probability estimates unless the LLM probability output has been independently calibrated. The LLM should help interpret question content and generate candidate wording, not replace the measurable forecasting component.

---

## 6. Multi-agent design: use agents only where they add measurable value

A multi-agent system is not inherently better than a deterministic pipeline. Use agents for clearly separable tasks and compare against a single-LLM and non-agent baseline.

| Agent / module | Responsibility | Required output |
|---|---|---|
| Data auditor | Check source integrity, year, syllabus version, duplicates, and extraction | Validated paper records and warnings |
| Syllabus mapper | Map question units to syllabus concepts and learning outcomes | Multi-label topic mapping with evidence |
| Pattern analyst | Summarise historical marks, formats, skills, and recency | Feature table, not free-form guesses |
| Forecast analyst | Interpret model outputs and retrieved evidence | Candidate-family explanations |
| Question writer | Generate one or more candidate wordings for selected families | Questions with family IDs and source grounding |
| Critic / verifier | Check syllabus scope, answerability, duplication, and evidence support | Pass/fail plus specific corrections |
| Evaluator | Match frozen predictions to the actual paper after release | Adjudicated matches and metric report |

The agents should share a common schema and a versioned knowledge base. Their outputs should be logged. Do not let agents rewrite one another's hidden memories or silently modify prompts.

**Essential ablation:** compare the same forecasting model with and without multi-agent coordination. If multi-agent coordination does not improve the pre-registered metrics, remove it. A smaller, more reproducible pipeline is preferable to a complicated agent swarm with no measured gain.

---

## 7. The adaptive year-by-year learning loop

This is the core experimental protocol.

### 7.1 One chronological cycle

For each target year `t`:

1. **Create the cutoff.** Include only sources published and available before the target examination.
2. **Build the training state.** Load the syllabus version and all eligible papers through year `t - 1`.
3. **Fit or update the models.** Recalculate historical features and probabilities using only the available past.
4. **Generate the forecast.** Produce and rank the candidate question bank.
5. **Freeze the prediction.** Store the complete output, timestamps, prompt versions, model versions, data snapshot hash, random seed, and configuration.
6. **Reveal the actual paper.** This must occur only after the forecast is immutably stored.
7. **Evaluate.** Map actual questions to the canonical taxonomy and compare them with the frozen forecast.
8. **Diagnose errors.** Record whether each error came from data extraction, taxonomy mapping, topic selection, skill/format prediction, marks prediction, ranking, or generation.
9. **Update.** Add the actual paper and its verified labels to the historical database. Update model inputs and, if justified, the model or prompt version.
10. **Proceed to year `t + 1`.** Use the updated state, but never rewrite earlier forecasts.

### 7.2 Pseudocode

```python
state = initialise_from_earliest_eligible_papers()

for target_year in chronological_test_years:
    cutoff = date_before_exam(target_year)

    eligible_data = state.data.available_before(cutoff)
    assert target_year not in eligible_data.exam_years

    model = fit_or_update(eligible_data, config_selected_from_past_only=True)
    forecast = model.predict_question_families(
        syllabus=syllabus_version_for(target_year),
        target_year=target_year,
    )
    candidate_bank = generate_candidate_wordings(forecast, eligible_data)

    immutable_forecast_store.save(
        target_year=target_year,
        cutoff=cutoff,
        data_snapshot=eligible_data.hash(),
        model_version=model.version,
        prompt_version=PROMPT_VERSION,
        forecast=forecast,
        candidate_bank=candidate_bank,
    )

    actual_paper = reveal_actual_paper(target_year)
    gold_labels = annotate_and_validate(actual_paper)
    results = evaluate(
        immutable_forecast_store.load(target_year),
        gold_labels,
    )

    error_report = diagnose_errors(results)
    state = update_state(
        state=state,
        actual_paper=actual_paper,
        gold_labels=gold_labels,
        error_report=error_report,
    )
```

### 7.3 Separate knowledge updates from strategy updates

Do not treat every kind of update as “memory.” Keep the following separate:

- **Evidence update:** add the newly released paper, verified question labels, marks, and syllabus changes.
- **Statistical update:** recompute frequencies, recency features, and model parameters.
- **Prompt update:** change instructions only when a documented failure justifies the change.
- **Architecture update:** change model components only through a controlled experiment.
- **Evaluation update:** preserve the earlier forecast and append the result; never edit the prediction after seeing the answer.

This separation allows the study to determine which update actually improved forecasting.

### 7.4 Avoid prompt overfitting

It is acceptable to refine prompts during development, but in a historical backtest each target year must be predicted using only prompt or configuration changes that could have been made before that year.

A sound simulation uses nested chronological validation:

- Inner historical folds select prompt variants, `λ`, thresholds, retrieval settings, or model weights.
- The next outer year is treated as unseen.
- After evaluating that year, its paper can be added to the history for the next outer prediction.

Never inspect all test-year failures, modify the prompt to fix them, and then report the same years as if they were unseen tests.

---

## 8. Evaluation protocol

A robust evaluation must separate **forecast accuracy**, **ranking quality**, **question quality**, and **paper-structure accuracy**.

### 8.1 Build a gold representation of the actual paper

For every actual question and subquestion:

- Preserve the original wording and its location in the paper.
- Map it to the syllabus taxonomy and question-family schema.
- Record marks, format, section, compulsory/optional status, and cognitive operation.
- Record multiple valid topic mappings where applicable.
- Have human annotators resolve semantic equivalence when needed.

For predicted-vs-actual matching, use a graded relevance rubric. An illustrative rubric is:

| Grade | Interpretation |
|---:|---|
| 0 | No meaningful overlap |
| 1 | Same broad chapter/topic, but different assessed concept or skill |
| 2 | Same concept or learning outcome, but materially different task |
| 3 | Same question family: concept and assessed skill align; wording may differ |
| 4 | Near-equivalent question, including substantially the same task and expected response |

Pre-register which grades count as a positive match for each metric. For the strict question-level metric, use grade 3 or 4. For a broader topic/concept metric, report grade 2 or higher separately.

Use embedding similarity or an LLM judge to propose candidate pairs, not as the final ground truth. Human reviewers should be blind to the model identity where possible. Use at least two annotators for a subset or all of the test matches, report agreement, and adjudicate disagreements.

### 8.2 One-to-one matching

A single predicted item must not receive credit for matching several different actual questions, and several nearly identical predictions must not all receive credit for one actual question.

Construct a bipartite graph between predicted items and actual paper items. Give each edge its expert-assigned relevance grade and find a maximum-weight one-to-one matching. This prevents repeated or overly broad predictions from inflating precision or recall.

Keep parent questions and subquestions consistent. Decide before evaluation whether the atomic unit is the complete parent item or each independently marked subquestion, and apply that decision to every year.

### 8.3 Core metrics

#### A. Precision@K, Recall@K, and F1@K

For a predicted bank containing the top `K` families/questions:

`Precision@K = matched predicted items / K`

`Recall@K = matched actual items / total actual items`

`F1@K = 2 * Precision@K * Recall@K / (Precision@K + Recall@K)`

Report strict question-family matching and broad concept matching separately. Fix `K` before evaluating each outer test year. Do not choose `K` after seeing which value produces the best test result.

#### B. NDCG@K

Use Normalised Discounted Cumulative Gain to measure whether relevant questions are placed near the top of the ranking. Use graded relevance labels rather than treating a broad topic overlap as equal to a near-equivalent question. This is important because a useful predicted bank is ranked, not just an unstructured set. [10]

#### C. Marks-weighted recall

A paper's questions do not all contribute equally to the examination. Compute:

`Marks-weighted Recall = marks on matched actual items / total marks in the actual paper`

Use one-to-one matched pairs and actual marks in the numerator. Report this alongside ordinary recall; it shows whether the system covers high-value assessed content.

A complementary marks-weighted precision can be reported using the marks assigned to matched predictions divided by the total predicted marks, provided the predicted marks budget is defined before the target paper is revealed.

#### D. Brier score for family-level probability forecasts

For stable question families with probability estimates:

`Brier = (1/N) * Σ_i (p_i - y_i)^2`

where `p_i` is the forecast probability and `y_i` indicates whether the family appeared. Lower is better. The Brier score is a proper scoring rule for binary events. [11]

Use a consistent family universe across compared methods. If a model can invent arbitrarily many new candidate families at test time, first map them to the stable ontology or mark them as novel/unmapped; do not score only the convenient predictions.

Report calibration plots only where there are enough forecast events. With very few years, calibration estimates will be noisy. Do not claim precise calibration from a handful of examples.

#### E. Marks and paper-structure error

Compare the predicted and actual distributions of:

- Total marks and number of questions.
- Marks by syllabus unit/topic.
- Marks bands.
- Question formats.
- Cognitive operations or Bloom categories.
- Difficulty bands, if annotated reliably.

Use MAE for numeric quantities and a distribution distance such as Jensen-Shannon divergence or Wasserstein distance for distributions. State exactly how optional alternatives are counted.

### 8.4 Question-quality metrics (separate from forecast accuracy)

A candidate question can be a good practice question but a poor forecast. Have expert raters assess generated-question quality separately:

- Syllabus relevance.
- Factual correctness.
- Clarity and unambiguity.
- Answerability from the expected curriculum.
- Alignment with the target learning outcome.
- Alignment with the intended cognitive level.
- Appropriate difficulty and marks.
- Linguistic quality.
- Diversity and non-duplication.

The 2026 Bloom-aligned review provides a useful educational, linguistic, and cognitive evaluation structure. [8]

For automatic text matching, BERTScore can be one candidate signal, but semantic similarity alone is insufficient. Similar wording can conceal a different task, and valid paraphrases can use different vocabulary. [9]

### 8.5 Primary and secondary metrics

Recommended pre-registration:

**Primary:** NDCG@K using graded question-family relevance, and marks-weighted Recall@K.

**Secondary:** strict Precision@K, strict Recall@K, F1@K, broad concept Recall@K, Brier score, marks-distribution error, question-format distribution error, and expert-rated candidate-question quality.

Choose `K` based on the intended product use (for example, a fixed candidate-bank size or a fixed multiple of the typical paper size), and lock it before outer evaluation. Also report results for several K values as a sensitivity analysis.

---

## 9. Experimental design

### 9.1 Data split

Use an expanding-window rolling-origin evaluation:

| Forecast | Available history | Held-out actual paper |
|---|---|---|
| Year 1 | Earliest eligible years through `t-1` | `t` |
| Year 2 | Earliest eligible years through `t` | `t+1` |
| Year 3 | Earliest eligible years through `t+1` | `t+2` |
| Year 4 | Earliest eligible years through `t+2` | `t+3` |

A rolling window that drops older years can be added as an ablation, but the expanding window should be the main protocol unless there is evidence that older papers become uninformative.

The first year or years should be used as a minimum history/warm-up period. There is no universal minimum because the number of topics, subjects, paper variants, and exam years differ. State the number of eligible forecast origins explicitly.

### 9.2 Small-data warning

Annual examination data are sparse in the time dimension. If the dataset contains only five or six years, a single subject may provide only a few independent forecast origins. It is not enough to train a high-capacity model or make strong claims about generalisation from a handful of yearly folds.

To strengthen the study:

- Collect multiple subjects, classes, exam boards, or comparable examination series where permitted.
- Keep each series chronologically ordered.
- Report per-series results as well as macro-averaged results.
- Avoid treating different sets from the same exam session as independent years.
- Use uncertainty intervals that respect grouping by exam series/year where feasible.
- Be explicit that a small number of forecast origins limits statistical power.

If only one subject and a few years are available, describe the work as a carefully controlled pilot study rather than claiming broad superiority.

### 9.3 Baseline comparison table

Compare at minimum:

| ID | System | What it tests |
|---|---|---|
| B0 | Syllabus-stratified random | Chance-level reference |
| B1 | Historical frequency | Value of simple recurrence |
| B2 | Recency-weighted frequency | Value of recency |
| B3 | Beta-Binomial / regularised statistical model | Value of explicit probability modelling |
| B4 | Retrieval-based system | Value of historical question retrieval |
| B5 | Single LLM + structured evidence | Value of LLM reasoning/generation |
| B6 | Statistical + retrieval + LLM pipeline | Value of combining components |
| B7 | Adaptive pipeline | Value of year-by-year feedback and updates |
| B8 | Adaptive multi-agent pipeline | Additional value, if any, of agent coordination |

All systems must receive the same eligible input data at each forecast origin. The output budget, candidate-bank size, paper constraints, and evaluation protocol must be identical.

### 9.4 Ablation studies

Conduct ablations that answer specific research questions:

1. Remove recency features: does recency improve over plain frequency?
2. Remove syllabus/blueprint features: does official curriculum information improve forecasts?
3. Remove retrieval: does evidence retrieval improve family mapping or candidate quality?
4. Replace LLM generation with templates: does an LLM improve question quality or matching?
5. Disable adaptation: does feedback improve later-year forecasts?
6. Freeze prompts: is improvement driven by new data/model learning or by prompt changes?
7. Remove agent coordination: does the multi-agent architecture add value over a single orchestrator?
8. Remove paper-constraint optimisation: does it materially affect marks and section distribution?

### 9.5 Research questions and hypotheses

**RQ1.** Do structured historical and syllabus features outperform frequency-only baselines in forecasting future examination question families?

**RQ2.** Does retrieval-grounded LLM generation improve candidate-question quality and semantic coverage without increasing unsupported predictions?

**RQ3.** Does sequential adaptation after each newly released paper improve later-year forecasting over a frozen model?

**RQ4.** Does probability-based ranking provide better calibrated forecasts than an uncalibrated LLM-generated ranking?

**RQ5.** Do multiple agents improve forecasting or evaluation beyond a simpler modular pipeline?

Expected hypotheses:

- **H1:** Recency and syllabus-alignment features improve ranking over frequency-only baselines when validated chronologically.
- **H2:** Retrieval-grounded generation improves expert-rated question quality and semantic matchability compared with unconstrained generation.
- **H3:** The adaptive system improves later-year scores over the corresponding static system, particularly when a syllabus or examination-pattern change occurs.
- **H4:** Explicit probability modelling improves calibration compared with raw LLM confidence scores.
- **H5:** Multi-agent coordination improves results only if it provides a measurable gain beyond the same underlying evidence and models.

These are hypotheses to test, not conclusions to assume.

---

## 10. Handling syllabus and examination-pattern changes

Concept drift is not merely a model issue. Some changes are explicit and observable; others are implicit.

### 10.1 Syllabus versioning

Every forecast must reference the exact syllabus version and its effective year. When a topic is added, removed, renamed, merged, or reweighted:

- Preserve the original taxonomy and create a versioned mapping to the new syllabus.
- Mark removed topics as out of scope for the new examination.
- Treat new topics as having limited historical evidence.
- Avoid carrying historical counts across genuinely changed learning outcomes without adjustment.

### 10.2 Separate known structural change from drift

If an official blueprint explicitly changes marks or sections, treat it as known information rather than asking a drift detector to discover it. Reserve concept-drift analysis for unexplained changes in observed topic, format, marks, or cognitive-level distributions.

### 10.3 Adaptive windows and decay

Compare an expanding historical window with a recency-weighted model and, if sufficient data exist, a sliding-window model. Choose parameters using earlier chronological validation folds. Do not automatically discard old papers: some exam boards preserve long-term patterns, while others change sharply.

---

## 11. Data schema and reproducibility

### 11.1 Minimum entities

**Exam**

- `exam_id`
- `board_or_institution`
- `subject`
- `grade_or_course`
- `exam_year`
- `session`
- `paper_code_or_set`
- `syllabus_version`
- `source_uri`
- `source_publication_date`
- `source_hash`

**Question item**

- `question_id`
- `exam_id`
- `parent_question_id`
- `question_number`
- `subquestion_number`
- `section`
- `question_text`
- `marks`
- `question_format`
- `compulsory_or_optional`
- `page_number`
- `source_span_or_coordinates`

**Question annotation**

- `question_id`
- `topic_ids[]`
- `learning_outcome_ids[]`
- `skill`
- `cognitive_operation`
- `difficulty_label`
- `family_id`
- `annotator_id`
- `annotation_version`
- `adjudication_status`

**Forecast record**

- `forecast_id`
- `target_exam_id`
- `forecast_timestamp`
- `information_cutoff_timestamp`
- `data_snapshot_hash`
- `code_version`
- `model_version`
- `prompt_version`
- `configuration`
- `candidate_family_id`
- `predicted_probability`
- `rank`
- `predicted_marks_band`
- `generated_question_text`
- `evidence_ids[]`

**Evaluation record**

- `forecast_id`
- `actual_question_id`
- `predicted_family_id`
- `actual_family_id`
- `relevance_grade`
- `matching_method`
- `reviewer_ids[]`
- `adjudication_notes`

### 11.2 Immutable forecast registry

The forecast must be append-only. Never overwrite an earlier prediction after seeing the examination. Store:

- Exact model/provider/version where available.
- Prompt and agent configuration versions.
- Random seeds and generation parameters.
- Database snapshot or hash.
- All retrieved evidence IDs.
- The full candidate list, not only the final top-K list.
- The final published ranking and timestamp.

This is essential for credible backtesting and reproducibility.

---

## 12. Failure analysis and controlled adaptation

After each paper, classify every miss and false positive. A useful taxonomy is:

| Error type | Example | Possible correction |
|---|---|---|
| Extraction error | A question was not segmented correctly | Improve parsing/OCR and validation |
| Taxonomy error | Question mapped to the wrong topic | Refine syllabus ontology and annotation guide |
| Coverage error | A topic was never considered | Improve syllabus coverage checks |
| Ranking error | Correct family was generated but ranked too low | Revisit ranking features/weights |
| Format error | Topic predicted, but wrong question type predicted | Model format conditional on topic/family |
| Marks error | Topic predicted, but marks band was wrong | Improve marks-distribution model |
| Drift error | New blueprint or pattern change | Version the syllabus/blueprint and adapt |
| Generation error | Candidate wording is inaccurate or unanswerable | Improve constrained question generation and validation |
| Overprediction | Too many generic questions match the same broad topic | Refine family granularity and one-to-one matching |
| Evaluation error | Semantic matcher calls unrelated tasks equivalent | Improve gold labels and adjudication |

Only make a model or prompt change when the failure analysis identifies a repeated or consequential problem. Keep a change log and run the same change through historical chronological folds where possible.

A one-year miss does not automatically justify a prompt rewrite. It may be ordinary examination variability. The goal is to improve expected performance over unseen future years, not to fit every past paper perfectly.

---

## 13. Recommended implementation roadmap

### Phase 1 — Dataset and taxonomy

1. Collect the official syllabus and all available past papers.
2. Record source dates and syllabus versions.
3. Parse each paper into question and subquestion units.
4. Build the syllabus ontology and question-family annotation guide.
5. Manually validate a representative sample and report annotation agreement.

**Deliverable:** clean, versioned examination dataset with auditable question-to-syllabus mappings.

### Phase 2 — Baselines

1. Implement frequency and recency baselines.
2. Implement a simple probabilistic model.
3. Establish fixed K and paper-structure constraints.
4. Build the rolling-origin evaluator and immutable forecast storage.

**Deliverable:** year-wise baseline results and a reproducible backtesting harness.

### Phase 3 — Retrieval and generation

1. Retrieve relevant historical questions by topic, learning outcome, skill, and format.
2. Generate candidate wording for forecasted families.
3. Validate generated items for syllabus alignment, correctness, clarity, answerability, and duplication.
4. Keep probability scores separate from LLM-generated text.

**Deliverable:** evidence-grounded candidate question bank.

### Phase 4 — Adaptation

1. Reveal each held-out historical paper only after its forecast is frozen.
2. Evaluate topic, question, marks, ranking, and calibration performance.
3. Categorise errors.
4. Update the evidence database and model state.
5. Compare adaptive and static systems on subsequent years.

**Deliverable:** measured evidence for or against the value of sequential adaptation.

### Phase 5 — Agentic orchestration and research reporting

1. Add agents only for modules where independent reasoning or validation is useful.
2. Run ablations against a single-LLM and non-agent pipeline.
3. Report full yearly results, uncertainty, failure cases, data limitations, and reproducibility artifacts.

**Deliverable:** complete experimental study, code, taxonomy, and data documentation where licensing permits.

---

## 14. Publication framing and expected contribution

A stronger paper will not claim novelty merely because it uses an LLM, RAG, agents, or prompt memory. Those are implementation techniques. The paper should establish a measurable research contribution.

### Proposed contributions

1. **A temporal benchmark protocol** for annual examination question forecasting, with strict information cutoffs and rolling-origin evaluation.
2. **A canonical question-family representation** linking syllabus concepts, learning outcomes, skills, question forms, and marks bands.
3. **An adaptive forecasting framework** that evaluates each forecast before incorporating the newly released paper.
4. **A multi-dimensional evaluation suite** covering ranked semantic matches, marks-weighted coverage, probabilistic calibration, paper structure, and generated-question quality.
5. **An empirical study** comparing frequency, recency, probabilistic, retrieval, single-LLM, adaptive, and multi-agent systems.

### What would make the work convincing to a selective venue

- A clearly differentiated task: forecasting future examination content, not merely generating questions.
- Multiple chronological test origins and, ideally, multiple subjects or examination series.
- Strong simple baselines and carefully controlled ablations.
- A blind, leakage-free backtest.
- Human-validated semantic matching and generated-question quality.
- Calibrated probabilities rather than arbitrary confidence labels.
- Complete reporting of per-year results and failures, not only an aggregate score.
- Reproducible data processing, prompt/model versions, evaluation code, and permitted dataset access.
- A careful discussion of the limits of forecasting in small, changing examination systems.

An A*/top-tier outcome cannot be guaranteed by the architecture. Venue fit and acceptance depend on the strength of the empirical contribution, novelty relative to a systematic literature review, generalisation, and evaluation quality. A single-subject, five-year demonstration with an agent framework is unlikely to support broad claims. A multi-exam benchmark with reproducible chronological experiments would be substantially stronger.

---

## 15. Final recommended design

The recommended research system is:

**A question-family forecaster with chronological feedback, not an LLM that guesses question text.**

Use the following division of responsibility:

- **Database and code:** own source truth, historical counts, syllabus versions, marks statistics, timestamps, model outputs, and evaluation calculations.
- **Statistical forecasting model:** estimate the probability that stable question families appear.
- **Retrieval:** provide historical examples and evidence for each family.
- **LLM:** map complex wording to the syllabus, explain evidence, and generate candidate phrasings for forecast families.
- **Agents:** perform bounded tasks such as extraction audit, syllabus mapping, and candidate validation; retain them only if ablations show a benefit.
- **Evaluator:** compare frozen forecasts with actual papers using one-to-one expert-validated semantic matching and pre-registered metrics.
- **Adaptation layer:** add new verified evidence and update only those model components justified by historical validation.

The full cycle is:

`Syllabus + papers through year t-1 → predict year t → freeze → reveal year t → evaluate → diagnose → update → predict year t+1`

This is the core idea to implement and test. The research contribution is not that the system remembers previous mistakes; it is that **each forecast is made under a realistic information cutoff, measured against the examination that follows, and used to improve subsequent forecasts without leaking future information**.

---

## 16. References

1. **Tashman, L. J. (2000).** Out-of-sample tests of forecasting accuracy: an analysis and review. *International Journal of Forecasting*, 16(4), 437–450. https://doi.org/10.1016/S0169-2070(00)00065-0
2. **Hewamalage, H., Ackermann, K., & Bergmeir, C. (2023).** Forecast evaluation for data scientists: common pitfalls and best practices. *Data Mining and Knowledge Discovery*, 37, 788–832. https://doi.org/10.1007/s10618-022-00894-5
3. **Gama, J., Žliobaitė, I., Bifet, A., Pechenizkiy, M., & Bouchachia, A. (2014).** A survey on concept drift adaptation. *ACM Computing Surveys*, 46(4), Article 44. https://doi.org/10.1145/2523813
4. **Dutta, R., & Mohanty, S. (2024).** Enhancing Exam Preparation through Topic Modelling and Key Topic Identification. *Journal on Artificial Intelligence*, 6(1), 177–192. https://doi.org/10.32604/jai.2024.050706
5. **Kurdi, G., Leo, J., Parsia, B., Sattler, U., & Al-Emari, S. (2020).** A Systematic Review of Automatic Question Generation for Educational Purposes. *International Journal of Artificial Intelligence in Education*, 30, 121–204. https://doi.org/10.1007/s40593-019-00186-y
6. **Mulla, N., & Gharpure, P. (2023).** Automatic question generation: a review of methodologies, datasets, evaluation metrics, and applications. *Progress in Artificial Intelligence*, 12, 1–32. https://doi.org/10.1007/s13748-023-00295-9
7. **Dong, X., Zhang, X., Li, Z., Hou, Q., Xue, J., & Li, X. (2025).** A literature review of research on question generation in education. *PeerJ Computer Science*, 11, e3203. https://doi.org/10.7717/peerj-cs.3203
8. **Alsaadi, B., Alahmadi, D., & Jamal, A. (2026).** Bloom-Aligned Question Generation and Evaluation: A Systematic Literature Review. *Applied Sciences*, 16(21), 10742. https://doi.org/10.3390/app162110742
9. **Zhang, T., Kishore, V., Wu, F., Weinberger, K. Q., & Artzi, Y. (2020).** BERTScore: Evaluating Text Generation with BERT. *International Conference on Learning Representations (ICLR)*. https://openreview.net/forum?id=SkeHuCVFDr
10. **Järvelin, K., & Kekäläinen, J. (2002).** Using graded relevance assessments in IR evaluation. *Journal of the American Society for Information Science and Technology*, 53(13), 1120–1129. https://doi.org/10.1002/asi.10137
11. **Gneiting, T., & Raftery, A. E. (2007).** Strictly Proper Scoring Rules, Prediction, and Estimation. *Journal of the American Statistical Association*, 102(477), 359–378. https://doi.org/10.1198/016214506000001437
12. **Bergmeir, C., Hyndman, R. J., & Koo, B. (2018).** A note on the validity of cross-validation for evaluating autoregressive time series prediction. *Computational Statistics & Data Analysis*, 120, 70–83. https://doi.org/10.1016/j.csda.2017.11.003

---

## 17. Practical checklist before running the first experiment

- [ ] The exact target examination and syllabus version are defined.
- [ ] Every source has a publication date and provenance record.
- [ ] Future papers and post-exam material are inaccessible to the forecasting pipeline.
- [ ] Questions and subquestions are segmented consistently.
- [ ] A stable topic taxonomy and question-family annotation guide exist.
- [ ] Historical labels have been checked by humans.
- [ ] At least one frequency baseline and one recency baseline are implemented.
- [ ] Forecast probabilities are not confused with LLM confidence statements.
- [ ] The top-K bank size and primary metrics are fixed before outer testing.
- [ ] Predicted and actual questions are matched one-to-one.
- [ ] The forecast is stored immutably before the actual paper is revealed.
- [ ] Every year is evaluated chronologically.
- [ ] Adaptation changes are versioned and justified by error analysis.
- [ ] Static and adaptive systems are compared on the same years and inputs.
- [ ] Per-year results, uncertainty, and failure cases are reported.

**End of proposal.**
