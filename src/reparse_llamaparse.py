"""Re-extract every paper that was read with PyMuPDF using LlamaParse, for one consistent extractor.

* PyMuPDF versions are moved to data/text_pymupdf/<set>/ as backups (never deleted).
* Manifests are updated after every batch, so the run can be stopped and resumed.
* Stops cleanly on credit / quota errors and reports how far it got.
"""
import os, sys, json, shutil, time
from dotenv import load_dotenv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(ROOT, ".env"))
SETS = {"sci10": "data/text", "phy12": "data/text12/phy12", "chem12": "data/text12/chem12", "bio12": "data/text12/bio12"}
BATCH = 10


def pending(name):
    d = os.path.join(ROOT, SETS[name])
    man = json.load(open(os.path.join(d, "_manifest.json")))
    return d, man, [(pid, m) for pid, m in sorted(man.items()) if m.get("extractor") != "llamaparse"]


def run(names):
    from llama_cloud_services import LlamaParse
    parser = LlamaParse(api_key=os.environ["LLAMAPARSE_API_KEY"], result_type="markdown", language="en",
                        num_workers=BATCH, verbose=False)
    total = sum(len(pending(n)[2]) for n in names)
    done = 0
    print(f"{total} papers to re-extract with LlamaParse", flush=True)
    for name in names:
        d, man, todo = pending(name)
        bdir = os.path.join(ROOT, "data", "text_pymupdf", name); os.makedirs(bdir, exist_ok=True)
        for i in range(0, len(todo), BATCH):
            batch = todo[i:i + BATCH]
            files = [os.path.join(ROOT, m["src"]) for _, m in batch]
            try:
                results = parser.parse(files)
            except Exception as e:
                msg = str(e)
                print("batch failed:", msg[:200], flush=True)
                if any(k in msg.lower() for k in ("credit", "quota", "limit", "payment", "402", "403")):
                    print("STOPPING: LlamaParse credit/quota problem", flush=True); return
                time.sleep(5); continue
            results = results if isinstance(results, list) else [results]
            for (pid, m), r in zip(batch, results):
                try:
                    docs = r.get_markdown_documents(split_by_page=True)
                    md = "\n\n".join(f"<<<PAGE {j+1}>>>\n" + x.text for j, x in enumerate(docs))
                except Exception as e:
                    print("doc failed", pid, str(e)[:120], flush=True); continue
                if len(md) < 2000:
                    print("too short, keeping PyMuPDF:", pid, len(md), flush=True); continue
                out = os.path.join(d, pid + ".md")
                if os.path.exists(out):
                    shutil.copy2(out, os.path.join(bdir, pid + ".md"))
                open(out, "w", encoding="utf-8").write(md)
                man[pid]["extractor"] = "llamaparse"; man[pid]["reparsed"] = time.strftime("%Y-%m-%d")
                done += 1
            json.dump(man, open(os.path.join(d, "_manifest.json"), "w"), indent=1)
            print(f"{name}: {done}/{total} done", flush=True)
    print("FINISHED", done, "of", total, flush=True)


if __name__ == "__main__":
    run(sys.argv[1:] or list(SETS))
