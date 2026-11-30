# Five diverse predicted papers for 2026 (instead of one)

**Setup.** The probability model (B6) and information cutoff are unchanged: papers ≤ 2025 plus the 2025-26 SQP.

**How the five papers are built.**
* Each paper is a complete, valid 39-question paper with the official section and format quotas.
* Papers are built one after another. Each slot is scored by a mix of two values:
  - **its own probability**, weight *a*, which makes each paper good on its own;
  - **its marginal value to the set of papers so far**, weight 1−*a*, which pushes later papers towards topics not yet covered.
* *a* = 1 gives five identical copies; *a* = 0 gives maximum diversity.
* *a* was **selected on 2023–2025 only**; *a* = 0 was picked. It was then applied to 2026.

All five papers are frozen in `forecasts/2026_B6_5papers_a0.0_paper{1..5}.json` and readable in `results/five_papers_2026_paper{1..5}.md`.

## Results on the 15 actual 2026 sets

| Approach | Items | Same topic and format | Same topic | Marks covered |
|---|---|---|---|---|
| One predicted paper (previous result) | 39 | 39.8% | 62.4% | 33.6% |
| 5 identical copies (*a* = 1), practised together | 195 | 45.3% | 71.8% | 36.8% |
| **5 diverse papers (*a* = 0), practised together** | 195 | **82.9%** | **100%** | **73.3%** |
| 5 diverse papers (*a* = 0.2), practised together | 195 | 82.2% | 99.1% | 72.9% |
| 5 randomly sampled papers, practised together | 195 | 74.2% | 98.8% | 63.2% |
| 5 diverse papers (*a* = 0): **best single paper** for each set | 39 | 40.5% | 61.7% | 35.5% |
| 5 diverse papers (*a* = 0): average paper | 39 | 32.0% | 57.5% | 25.5% |
| Reference: one long unstructured list | 195 | 89.6% | 100% | 78.9% |

**May-2026 second exam (6 sets), same frozen five papers:** practised together they cover 82.1% on topic and format, 98.3% on topic, and 74.1% of marks.

**How different the papers are:** the families papers 2–5 share with paper 1 are 18%, 37%, 55% and 24% of paper 1's families. The five papers contain **109 distinct families** between them.

## What it means

1. **Diversity is what matters.** Five copies of the best paper reach 45%. Five *deliberately different* papers reach **83%** on topic and format, **73% of marks**, and every question's topic is covered. The same holds on the unseen May-2026 exam.
2. **Deliberate diversity beats random variety.** Building each paper to cover what earlier papers missed scores 83%; sampling papers at random scores 74%.
3. **Diversity does not create a "lucky" single paper.** The best of the five matches a real set about as well as the single best paper (40.5% vs 39.8%), and paper 1 is the best match for 11 of 15 sets. The 2026 sets differ from each other in ways old papers cannot anticipate, so the gain comes from **coverage when practising all five**, not from one paper hitting the exam.
4. **The cost:** later papers are individually weaker (average paper 32% vs 40%), since they hold the less-likely topics. A light setting (*a* = 0.2) keeps coverage almost the same (82%) and makes each paper a bit stronger (36% average).
5. **Honest comparison:** five papers use five times the items, so higher coverage is expected. The fair benchmark is a single 195-item list (90% / 79% marks). Five realistic papers give up about 7 points against it in exchange for being five complete, exam-shaped practice papers.
