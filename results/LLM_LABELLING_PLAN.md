# Plan: LLM labelling of exam questions (no human annotators)

**Goal:** replace the keyword + MiniLM labeller with LLM labels that are more accurate and checkable *without people*, then re-run the forecasts. This is done once, on the LlamaParse rebuild.

**Data:** ~15,900 questions (Class 10 4,372 · Physics 4,064 · Chemistry 4,031 · Biology 3,417). Median question ~250 characters.

**The core idea:** with no human gold set, we never trust one labeller. We use:
- **several independent LLM labellers;**
- **objective checks that come from CBSE itself;**
- **a robustness test** showing that the paper's conclusions do not depend on which labeller is used.

---

## Step 0: Wait for clean data
Start after the LlamaParse rebuild and re-segmentation.

## Step 1: Freeze the label schema
* Use one topic list per subject from the existing ontologies, keeping the same ids so the forecasting code is unchanged. Each topic gets a short description written from the official CBSE syllabus.
* Each prompt sees only topics in scope for that year (`in_scope`).

## Step 2: Three independent LLM labellers
Each model labels every unique question with the same structured-output schema:
* fields: `primary_topic`, `secondary_topic`, `format_check`, `confidence`, `is_valid_question`;
* prompt layout: the topic list is cached, and questions are sent in blocks of 20;
* submission: the Batch API.

| Labeller | Model | Role |
|---|---|---|
| A | Claude Opus 5.5 (`claude-opus-5-5`) | main labeller |
| B | Claude Sonnet 5.5 (`claude-sonnet-5-5`), different prompt wording and shuffled topic order | independent second opinion |
| C | Claude Fable 5.2 (`claude-fable-5-2`), high effort, sees A's and B's answers | **adjudicator, only where A and B disagree** |

* **Duplicates are removed first.** The same question repeats across sets, so we label each unique text once and copy the label back.
* **Final label:**
  * if A and B agree, keep that label;
  * if they disagree, use C's decision.
  * Every row stores all three answers and an `agreement` flag, so we can always see which labels were contested.

## Step 3: "Silver" test set (replaces the human gold set)
* **Sampling:** 500 questions per subject, stratified by year and format.
* **Labelling:** each one is labelled by Fable 5.2 at max effort, three times with different prompts and topic orders. Majority vote is the silver label; questions where the three runs don't agree are marked "ambiguous".
* **Use:** report every labeller's accuracy against this silver set, *including the old keyword labeller*.
* **Honest limit:** silver is not gold. It measures agreement with the strongest model, not truth. The paper says this plainly.

## Step 4: Objective checks that need no annotator
These come from CBSE's own rules, so they are independent of any LLM.

1. **Unit-weightage check (the strongest one).** CBSE builds every paper set to the official unit-wise marks, for example Physics Unit I = 16 marks.
   - Method: for each set, sum the marks by the predicted unit and compare with the official weightage for that year.
   - Reading: with perfect labels the error is about 0. We report the mean absolute deviation for each labeller, and a lower deviation means better labels.
   - Source: the official weightage, taken from the curriculum document or SQP for each year.
2. **Internal-choice check.** The two alternatives of an "OR" question almost always come from the same unit or chapter. We report the share of OR pairs that get the same chapter.
3. **Repeat consistency.** Questions with near-identical wording (cosine ≥ 0.9) across years should get the same topic. We report the agreement rate.
4. **Scope check.** No label falls outside that year's syllabus. This is guaranteed by the prompt, and we verify it.

## Step 5: Agreement statistics
* Cohen's κ for A vs B, A vs old labeller, and B vs old labeller, overall and per chapter.
* Chapters with low agreement are flagged as "hard to label", and their topic descriptions are improved before the final run. We change only the descriptions, never the test set.

## Step 6: Robustness: do our conclusions depend on labels?
This is the part that replaces human validation in the paper.
* **Re-run the full forecasting suite under four labelling schemes:**
  1. the old keyword labeller;
  2. labeller A alone;
  3. labeller B alone;
  4. the final adjudicated labels.

  If the model ranking holds under all four (B3 > B1 > random, adaptive > frozen) with similar gaps, the findings are not label artefacts.
* **Noise injection:** randomly corrupt 5 / 10 / 20% of the labels and show how the metrics and gaps shrink. This gives a "how wrong could labels be before our conclusions flip" number.
* **Contested-label exclusion:** re-score using only questions where A and B agreed.

## Step 7: Measurement table for the paper

| Labeller | Acc. vs silver | Unit-weightage error | OR-pair consistency | Repeat consistency | κ vs A |
|---|---|---|---|---|---|
| Keyword + MiniLM (current) | … | … | … | … | … |
| Sonnet 5.5 (B) | … | … | … | … | … |
| Opus 5.5 (A) | … | … | … | … | — |
| Final (A+B, C adjudicates) | … | … | … | … | … |

---

## Cost estimate (Batch API, after deduplication to ~7–10k unique questions)

| Item | Estimate |
|---|---|
| Labeller A: Opus 5.5 | ≈ $25–50 |
| Labeller B: Sonnet 5.5 | ≈ $12–25 |
| Adjudicator C: Fable 5.2, disagreements only (~10–20%) | ≈ $10–25 |
| Silver set: 2,000 questions × 3 runs, Fable 5.2 | ≈ $15–30 |
| **Total** | **≈ $60–130** |

These are estimates. I measure the real cost on a 300-question pilot first and ask for approval before the full run.

## What you need to provide
1. `ANTHROPIC_API_KEY` in `.env`, kept out of git.
2. Approval of the spend after the pilot.
3. The official unit-weightage tables per year. I can collect them from the CBSE curriculum PDFs and SQPs we already have.

## Files to add
* `src/llm_label.py`: dedupe, prompts, batch submit and collect, adjudication; writes `questions_labelled_llm.jsonl` with all three answers.
* `src/silver.py`: sample the silver set, run the triple max-effort labelling, score any labeller against it.
* `src/label_checks.py`: unit weightage, OR pairs, repeat consistency, scope.
* `src/label_robustness.py`: re-run the suite under each labeller, plus noise injection.
* `forecast.py`: a flag to choose the label file.

## Limitation to state in the paper
There is no human-annotated gold set. Label quality rests on agreement between independent models, adjudication by a stronger model, and objective checks against CBSE's own unit weightage. The main findings are shown to hold across all labelling schemes and under injected noise.
