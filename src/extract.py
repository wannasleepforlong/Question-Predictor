"""Stage 1: document ingestion (no local OCR).
Text-layer PDFs -> PyMuPDF; scanned PDFs -> LlamaParse (cloud).
Output: data/text/<paper_id>.md  (raw text, English + Hindi as extracted)."""
import glob, re, os, sys, json, asyncio
import fitz
from dotenv import load_dotenv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(ROOT, ".env"))
SKIP = re.compile(r"punjabi|urdu|blind|\bVI\b|V\.I|Visually|hindi|\(B\)|_B_|31B", re.I)

def paper_id(path):
    rel = os.path.relpath(path, os.path.join(ROOT, "data", "papers"))
    folder = rel.split(os.sep)[0]                       # e.g. 2023_X_SCIENCE / 2024-COMPTT_X_SCIENCE
    year = int(folder[:4]); kind = "comptt" if "COMPTT" in folder else "main"
    if "Second_Board" in folder: kind = "second"
    m = re.search(r"31[-_ ]?([0-9CS])[-_ ]([0-9])(?:[-_ ]([0-9]))?", os.path.basename(path))
    code = "-".join(x for x in m.groups() if x) if m else re.sub(r"\W+", "", os.path.basename(path))[:12]
    if year == 2018: code = re.search(r"31-(\d)", path).group(1)
    return f"{year}_{kind}_31-{code}"

def list_pdfs():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "data/papers/**/*.pdf"), recursive=True)):
        if SKIP.search(os.path.basename(f)) or "1190" in f and False: continue
        out.append(f)
    return out

def main(only_scanned_test=False):
    pdfs = list_pdfs(); scanned = []; meta = {}
    for f in pdfs:
        pid = paper_id(f); d = fitz.open(f)
        txt = "\n\n".join(f"<<<PAGE {i+1}>>>\n" + p.get_text() for i, p in enumerate(d))
        is_scan = len(re.findall(r"[A-Za-z]", txt)) < 2000
        meta[pid] = dict(src=os.path.relpath(f, ROOT), pages=len(d), extractor="llamaparse" if is_scan else "pymupdf")
        out = os.path.join(ROOT, "data/text", pid + ".md")
        if is_scan: scanned.append((f, out))
        elif not os.path.exists(out): open(out, "w", encoding="utf-8").write(txt)
    json.dump(meta, open(os.path.join(ROOT, "data/text/_manifest.json"), "w"), indent=1)
    todo = [(f, o) for f, o in scanned if not os.path.exists(o)]
    if only_scanned_test: todo = todo[:1]
    print(len(pdfs), "pdfs;", len(scanned), "scanned;", len(todo), "to send to LlamaParse")
    if not todo: return
    from llama_cloud_services import LlamaParse
    parser = LlamaParse(api_key=os.environ["LLAMAPARSE_API_KEY"], result_type="markdown",
                        language="en", num_workers=6, verbose=False)
    for i in range(0, len(todo), 6):
        batch = todo[i:i+6]
        try:
            results = parser.parse([f for f, _ in batch])
        except Exception as e:
            print("batch failed", e); continue
        for (f, o), r in zip(batch, results if isinstance(results, list) else [results]):
            docs = r.get_markdown_documents(split_by_page=True)
            md = "\n\n".join(f"<<<PAGE {j+1}>>>\n" + d.text for j, d in enumerate(docs))
            open(o, "w", encoding="utf-8").write(md); print("ok", os.path.basename(o), len(md))

if __name__ == "__main__":
    main(only_scanned_test="--test" in sys.argv)
