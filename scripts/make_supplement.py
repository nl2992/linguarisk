"""Build an anonymous supplement zip (paper/supplement_anon.zip): code, splits, cached logits, result tables, frozen protocols.
Strips Windows user paths and the project/author names from text files. Raw benchmark data and models are excluded (re-download scripts only).
Usage: python scripts/make_supplement.py"""
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
INCLUDE = ["src", "scripts", "data/splits", "artifacts/logits", "artifacts/tables", "artifacts/manifests", "docs/protocol_equalbudget_v2.md",
           "docs/protocol_equalbudget_v3.md", "docs/llm_ledger.md", "docs/decision_log.md", "docs/results.md", "figures"]
SKIP = {"__pycache__", ".venv"}
SUBS = [(re.compile(r"C:[\\/]+Users[\\/]+[^\\/\s\"']+[\\/]+Desktop[\\/]+ACL-27[\\/]+linguarisk", re.I), "<repo>"),
        (re.compile(r"C:[\\/]+Users[\\/]+[^\\/\s\"']+", re.I), "<home>"),
        (re.compile(r"nl2992|nigel\w*|columbia\.edu", re.I), "ANON"),
        (re.compile(r"LinguaRisk", re.I), "project")]
TEXT = {".py", ".md", ".csv", ".json", ".sh", ".txt", ".tex"}

out = ROOT / "paper/supplement_anon.zip"
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for item in INCLUDE:
        p = ROOT / item
        files = [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file()]
        for f in files:
            if SKIP & set(f.parts):
                continue
            rel = f.relative_to(ROOT).as_posix().replace("src/linguarisk/", "src/project/").replace("linguarisk.egg-info", "project.egg-info")
            if rel.endswith("make_supplement.py"):
                continue
            if f.suffix in TEXT:
                t = f.read_text(encoding="utf-8", errors="replace")
                for pat, rep in SUBS:
                    t = pat.sub(rep, t)
                z.writestr(rel, t)
            else:
                z.write(f, rel)
            n += 1

README = """Anonymous supplement. Layout: src/project (library), scripts (analyses), data/splits (frozen item lists), artifacts/logits (cached option logits), artifacts/tables (result CSVs), docs (frozen protocols, ledger).
Requirements: Python >= 3.11, numpy, scipy, pandas, matplotlib, pyyaml (see requirements.txt). The analyses need no GPU and no model weights: run  python scripts/reproduce.py  from this directory
(it reruns the independent-unit analyses from the cached logits and rewrites artifacts/tables/*.csv). Scoring new logits needs a GPU and local model snapshots (scripts/run_logits.py).
"""
REQ = "numpy>=1.26" + chr(10) + "scipy>=1.12" + chr(10) + "pandas>=2.2" + chr(10) + "pyyaml>=6" + chr(10) + "matplotlib>=3.8" + chr(10)
with zipfile.ZipFile(out, "a") as z:
    z.writestr("README.txt", README)
    z.writestr("requirements.txt", REQ)
print("files", n, "->", out)
