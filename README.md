# Question-Predictor: CBSE Class 10 Science pilot

An implementation of `adaptive_temporal_exam_question_forecasting.md`. Results are in **[results/REPORT.md](results/REPORT.md)**.

## How it works

```mermaid
flowchart TD
    A["1. Collect official papers<br/><small>CBSE 2018–2026, ~500 papers</small>"] --> B["2. Split into questions<br/><small>~16,000 questions with marks</small>"]
    B --> C["3. Tag each question<br/><small>syllabus topic + question type</small>"]
    C --> D["4. Forecast the next paper<br/><small>uses only earlier years, then frozen</small>"]
    D --> E["5. Compare with the real paper<br/><small>share of questions we predicted</small>"]
    E -. "repeat for each year 2020–2026" .-> D
    classDef prep fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    classDef pred fill:#EEEDFE,stroke:#534AB7,color:#26215C
    classDef check fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    class A,B,C prep
    class D pred
    class E check
```

Example: to test 2026, the model sees only papers up to 2025 (plus the official 2025-26 sample paper), writes down its prediction,
and only then is the prediction compared with the real 2026 papers.

## Setup (fresh clone)

The source PDFs (~865 MB, official CBSE files) are not stored in git. One command downloads them all
from cbse.gov.in / cbseacademic.nic.in, checks each against the SHA-256 of the exact file we used, and unzips them:

```powershell
pip install -r requirements.txt
python -P src/setup_data.py          # add --check to only verify, --only raw12 for Class 12 only
```

The list of files, URLs and checksums is in `data/sources.json`. Extracted text, question files, labels,
forecasts and results are already in the repo, so the download is needed only to re-run extraction.
For LlamaParse, put `LLAMAPARSE_API_KEY=...` in a `.env` file. It is git-ignored.

Class 12 (Physics/Chemistry/Biology): `src/extract12.py`, `src/segment12.py`, `python -P src/label.py <phy12|chem12|bio12>`,
then `python -P src/run_subject.py <sci10|phy12|chem12|bio12>`. All-subject results: `results/RESULTS_ALL_SUBJECTS.md`.

## Pipeline (run from the repo root)

```powershell
$env:PYTHONPATH="src"; $env:PYTHONIOENCODING="utf-8"
python -P src/extract.py    # PDFs -> data/text/*.md   (PyMuPDF; scanned PDFs via LlamaParse, key in .env)
python -P src/segment.py    # -> data/questions.jsonl  (question segmentation + marks)
python -P src/sqp.py        # official sample papers -> data/sqp_questions.jsonl
python -P src/label.py      # syllabus mapping + question families -> data/questions_labelled.jsonl
python -P src/forecast.py   # rolling-origin backtest; frozen forecasts -> forecasts/, metrics -> results/backtest.json
python -P src/analyze.py    # 2026 deep-dive, bootstrap CIs, calibration -> results/analysis.json, forecast_2026_bank.csv
```

Raw downloads go in `data/raw/` (official CBSE zips from cbse.gov.in and SQPs from cbseacademic.nic.in), unzipped into `data/papers/`.
The `forecasts/` registry is append-only: re-running with changed code or data writes `*.vN.json` and never overwrites.
`forecasts_devrun1/` holds the first development run, kept for the record.
