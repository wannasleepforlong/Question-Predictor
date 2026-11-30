# Question-Predictor: CBSE Class 10 Science pilot

An implementation of `adaptive_temporal_exam_question_forecasting.md`. Results are in **[results/REPORT.md](results/REPORT.md)**.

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
