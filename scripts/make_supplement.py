"""Build an anonymous supplement zip (paper/supplement_anon.zip): code, splits, cached logits, result tables, frozen protocols.
Strips Windows user paths and the project/author names from text files. Raw benchmark data and models are excluded (re-download scripts only).
Usage: python scripts/make_supplement.py"""
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
INCLUDE = ["src", "scripts", "data/splits", "artifacts/logits", "artifacts/tables", "artifacts/manifests", "docs/protocol_equalbudget_v2.md",
           "docs/protocol_equalbudget_v3.md", "docs/llm_ledger.md", "figures"]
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
            rel = f.relative_to(ROOT).as_posix()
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
print("files", n, "->", out)
