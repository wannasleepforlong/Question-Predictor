"""Stage 1 for Class 12 Physics (55), Chemistry (56), Biology (57).
Text-layer PDFs -> PyMuPDF; scanned PDFs -> LlamaParse.  Output: data/text12/<subject>/<paper_id>.md"""
import glob, re, os, sys, json
import fitz
from dotenv import load_dotenv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(ROOT, ".env"))
SKIP = re.compile(r"punjabi|urdu|blind|\bVI\b|V\.I|Visually|hindi|\(B\)|_B_|for VI", re.I)
CODES = {"phy12": "55", "chem12": "56", "bio12": "57"}
FOLDER = {"phy12": "Physics", "chem12": "Chemistry", "bio12": "Biology"}


def paper_id(path, code):
    rel = os.path.relpath(path, os.path.join(ROOT, "data", "papers12"))
    folder = rel.split(os.sep)[0]
    year = int(folder[:4])
    kind = "comptt" if "COMPTT" in folder else "main"
    name = os.path.basename(path)
    m = re.search(code + r"[-_ ]?([0-9CS])[-_ ]([0-9])(?![0-9])", name) or re.search(code + r"[-_ ]([0-9CS])(?![0-9])", name)
    if not m:
        return None
    return f"{year}_{kind}_{code}-" + "-".join(g for g in m.groups() if g)


def list_pdfs(subj):
    code = CODES[subj]
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "data/papers12", f"*_XII_{FOLDER[subj]}", "**", "*.pdf"), recursive=True)):
        b = os.path.basename(f)
        if SKIP.search(b) or not re.search(r"(^|[^0-9])" + code + r"[-_ (]", b):
            continue
        out.append(f)
    return out


def main(subjects, test=False):
    todo_all = []
    for subj in subjects:
        od = os.path.join(ROOT, "data", "text12", subj); os.makedirs(od, exist_ok=True)
        meta = {}
        for f in list_pdfs(subj):
            pid = paper_id(f, CODES[subj])
            if pid is None:
                print("no id", f); continue
            if pid in meta:          # duplicate file for the same set
                continue
            d = fitz.open(f)
            txt = "\n\n".join(f"<<<PAGE {i+1}>>>\n" + p.get_text() for i, p in enumerate(d))
            scan = len(re.findall(r"[A-Za-z]", txt)) < 2000
            meta[pid] = dict(src=os.path.relpath(f, ROOT), pages=len(d), extractor="llamaparse" if scan else "pymupdf")
            out = os.path.join(od, pid + ".md")
            if scan:
                if not os.path.exists(out):
                    todo_all.append((f, out))
            elif not os.path.exists(out):
                open(out, "w", encoding="utf-8").write(txt)
        json.dump(meta, open(os.path.join(od, "_manifest.json"), "w"), indent=1)
        print(subj, len(meta), "papers;", sum(v["extractor"] == "llamaparse" for v in meta.values()), "scanned")
    if test:
        todo_all = todo_all[:1]
    print(len(todo_all), "to send to LlamaParse", flush=True)
    if not todo_all:
        return
    from llama_cloud_services import LlamaParse
    parser = LlamaParse(api_key=os.environ["LLAMAPARSE_API_KEY"], result_type="markdown", language="en", num_workers=6, verbose=False)
    for i in range(0, len(todo_all), 6):
        batch = todo_all[i:i + 6]
        try:
            results = parser.parse([f for f, _ in batch])
        except Exception as e:
            print("batch failed", e, flush=True); continue
        for (f, o), r in zip(batch, results if isinstance(results, list) else [results]):
            try:
                docs = r.get_markdown_documents(split_by_page=True)
            except Exception as e:
                print("doc failed", f, e, flush=True); continue
            md = "\n\n".join(f"<<<PAGE {j+1}>>>\n" + d.text for j, d in enumerate(docs))
            open(o, "w", encoding="utf-8").write(md); print("ok", os.path.basename(o), len(md), flush=True)


if __name__ == "__main__":
    main(["phy12", "chem12", "bio12"], test="--test" in sys.argv)
