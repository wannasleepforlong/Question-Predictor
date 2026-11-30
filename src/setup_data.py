"""Download every source paper used in this project from official CBSE sites and unpack it.

Reads data/sources.json, which lists for each file:
  * path      local destination
  * url       official source
  * size, sha256   the exact bytes used in our experiments
  * unzip_to  folder for zips; omitted for SQP PDFs

Usage (from the repo root):
    python -P src/setup_data.py              # download what is missing, verify, unzip
    python -P src/setup_data.py --check      # only verify files already on disk
    python -P src/setup_data.py --only raw12 # just entries whose path contains "raw12"

Uses only the Python standard library. It is safe to re-run: verified files are skipped.
If CBSE has changed a file since we downloaded it, the checksum will not match. The new
file is still kept and unzipped, and the run ends with a warning listing these files,
because results built from it may differ slightly from ours.
"""
import argparse, hashlib, json, os, shutil, sys, time, urllib.request, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (research data setup script)"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url, dest, tries=4):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    for attempt in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
                total = int(r.headers.get("Content-Length") or 0)
                got = 0
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
                    got += len(chunk)
                    if total:
                        print(f"\r    {got / 1e6:6.1f} / {total / 1e6:.1f} MB", end="", flush=True)
            print()
            if total and got != total:
                raise IOError(f"truncated download ({got} of {total} bytes)")
            os.replace(tmp, dest)
            return
        except Exception as e:
            print(f"    attempt {attempt} failed: {e}")
            if os.path.exists(tmp):
                os.remove(tmp)
            if attempt == tries:
                raise
            time.sleep(5 * attempt)


def safe_unzip(zpath, outdir):
    """Unzip, refusing any member that would land outside outdir."""
    base = os.path.realpath(outdir)
    with zipfile.ZipFile(zpath) as z:
        for m in z.infolist():
            target = os.path.realpath(os.path.join(base, m.filename))
            if target != base and not target.startswith(base + os.sep):
                raise ValueError(f"unsafe path in {zpath}: {m.filename}")
        z.extractall(base)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify files on disk, download nothing")
    ap.add_argument("--only", default="", help="substring filter on the local path")
    ap.add_argument("--no-unzip", action="store_true")
    args = ap.parse_args()

    sources = json.load(open(os.path.join(ROOT, "data", "sources.json"), encoding="utf-8"))
    sources = [s for s in sources if args.only in s["path"]]
    print(f"{len(sources)} files, {sum(s['size'] for s in sources) / 1e6:.0f} MB in total")

    changed, failed, missing = [], [], []
    for i, s in enumerate(sources, 1):
        dest = os.path.join(ROOT, s["path"])
        tag = f"[{i}/{len(sources)}] {s['path']}"
        ok = os.path.exists(dest) and os.path.getsize(dest) == s["size"] and sha256(dest) == s["sha256"]
        if ok:
            print(f"{tag}: ok")
        elif args.check:
            print(f"{tag}: {'MISSING' if not os.path.exists(dest) else 'DIFFERENT'}")
            missing.append(s["path"])
            continue
        else:
            print(f"{tag}: downloading {s['url']}")
            try:
                download(s["url"], dest)
            except Exception as e:
                print(f"    FAILED: {e}")
                failed.append(s["path"])
                continue
            if sha256(dest) != s["sha256"]:
                print("    WARNING: checksum differs from the file used in our experiments")
                changed.append(s["path"])

        if s.get("unzip_to") and not args.check and not args.no_unzip:
            out = os.path.join(ROOT, s["unzip_to"])
            if not ok or not os.path.isdir(out) or not os.listdir(out):
                if os.path.isdir(out):
                    shutil.rmtree(out)
                os.makedirs(out)
                safe_unzip(dest, out)
                print(f"    unzipped -> {s['unzip_to']}")

    print()
    if missing:
        print(f"{len(missing)} file(s) missing or different (run without --check to fetch).")
    if changed:
        print(f"{len(changed)} file(s) changed at the source since our run:", *changed, sep="\n  ")
    if failed:
        print(f"{len(failed)} file(s) failed to download (re-run to retry):", *failed, sep="\n  ")
        sys.exit(1)
    if not (missing or changed or failed):
        print("All source files present and identical to the ones used in our experiments.")


if __name__ == "__main__":
    main()
