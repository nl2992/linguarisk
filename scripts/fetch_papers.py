"""Download mandatory papers (legally open-access only), write papers/manifest.csv and fetch_report.csv.
PDFs are gitignored. Anything not retrieved stays status=UNVERIFIED."""
import csv, hashlib, pathlib, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
PAPERS = [
 ("semiparametric_cp", "Semiparametric Conformal Prediction", "https://proceedings.mlr.press/v258/park25c.html", "https://raw.githubusercontent.com/mlresearch/v258/main/assets/park25c/park25c.pdf"),
 ("scaling_score_cp", "Scaling-Score Conformal Prediction", "https://proceedings.mlr.press/v329/rousseau26a.html", "https://raw.githubusercontent.com/mlresearch/v329/main/assets/rousseau26a/rousseau26a.pdf"),
 ("mubench", "MuBench", "https://aclanthology.org/2026.findings-acl.794/", "https://aclanthology.org/2026.findings-acl.794.pdf"),
 ("belebele", "Belebele", "https://aclanthology.org/2024.acl-long.44/", "https://aclanthology.org/2024.acl-long.44.pdf"),
 ("multi_crosslingual_unc", "Multi- and Crosslingual Uncertainty Estimation", "https://aclanthology.org/2026.findings-emnlp.865/", "https://aclanthology.org/2026.findings-emnlp.865.pdf"),
 ("cp_for_nlp", "Conformal Prediction for NLP", "https://aclanthology.org/2024.tacl-1.82/", "https://aclanthology.org/2024.tacl-1.82.pdf"),
 ("conformal_risk_control", "Conformal Risk Control", "https://arxiv.org/abs/2208.02814", "https://arxiv.org/pdf/2208.02814"),
 ("learn_then_test", "Learn then Test", "https://arxiv.org/abs/2110.01052", "https://arxiv.org/pdf/2110.01052"),
 ("safer", "SAFER", "https://arxiv.org/abs/2510.10193", "https://arxiv.org/pdf/2510.10193"),
]
def main():
    pdf = ROOT/"papers"/"pdf"; pdf.mkdir(parents=True, exist_ok=True)
    man, rep = [], []
    for key, title, url, pdfurl in PAPERS:
        dest = pdf/f"{key}.pdf"; status, note, sha = "UNVERIFIED", "", ""
        try:
            if not dest.exists():
                req = urllib.request.Request(pdfurl, headers={"User-Agent": "research-fetch/0.1"})
                data = urllib.request.urlopen(req, timeout=60).read()
                if not data.startswith(b"%PDF"): raise ValueError("not a PDF")
                dest.write_bytes(data)
            sha = hashlib.sha256(dest.read_bytes()).hexdigest()[:16]; status = "FULLTEXT_DOWNLOADED"
        except Exception as e:
            note = f"{type(e).__name__}: {e}"
        man.append([key, title, url, pdfurl, status, sha])
        rep.append([key, status, dest.stat().st_size if dest.exists() else 0, note])
        print(key, status, note)
    for name, hdr, rows in [("manifest.csv", ["key","title","url","pdf_url","status","sha256_16"], man),
                            ("fetch_report.csv", ["key","status","bytes","note"], rep)]:
        with open(ROOT/"papers"/name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
if __name__ == "__main__": main()
