"""Assemble the e-book: shell.html + chNN.html + chNN-changes.html.

Outputs
  ../index.html     standalone page (open directly in a browser, works offline except web fonts)
  ../artifact.html  same page without the document skeleton, for publishing as a claude.ai Artifact
"""
import math
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
CHARS_PER_MIN = 850  # unhurried study reading of Thai textbook prose


def text_len(fragment: str) -> int:
    body = re.sub(r"<svg.*?</svg>", " ", fragment, flags=re.S)
    body = re.sub(r"<section class=\"refs\".*?</section>", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", "", body))


def main() -> int:
    shell = (SRC / "shell.html").read_text(encoding="utf-8")
    chapters, changes, report = [], [], []
    for n in range(1, 17):
        f = SRC / f"ch{n:02d}.html"
        if not f.exists():
            report.append(f"ch{n:02d}: MISSING")
            continue
        html = f.read_text(encoding="utf-8").strip()
        figs = len(re.findall(r"<figure\b", html))
        minutes = max(1, math.ceil(text_len(html) / CHARS_PER_MIN))
        extra = f' data-min="{minutes}" data-figs="{figs}"'
        html, k = re.subn(r"<article\b", "<article" + extra, html, count=1)
        if not k:
            report.append(f"ch{n:02d}: no <article> tag")
            continue
        html = re.sub(r"<article\b", "<article hidden", html, count=1)
        chapters.append(html)
        report.append(f"ch{n:02d}: {minutes} min, {figs} figs, {len(html)//1024} KB")
        cf = SRC / f"ch{n:02d}-changes.html"
        if cf.exists():
            changes.append(cf.read_text(encoding="utf-8").strip())
    reviews = []
    for n in range(1, 17):
        rf = SRC / f"rev{n:02d}.html"
        if rf.exists():
            rv = rf.read_text(encoding="utf-8").strip()
            reviews.append(rv)
            report.append(f"rev{n:02d}: {len(re.findall(r'data-ans=', rv))} MCQ")
    page = (shell.replace("<!--CHAPTERS-->", "\n".join(chapters))
            .replace("<!--CHANGES-->", "\n".join(changes))
            .replace("<!--REVIEWS-->", "\n".join(reviews)))
    (OUT / "artifact.html").write_text(page, encoding="utf-8")
    standalone = (
        "<!doctype html>\n<html lang=\"th\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
        "<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}[hidden]{display:none!important}</style>\n"
        + page + "\n</html>\n"
    )
    (OUT / "index.html").write_text(standalone, encoding="utf-8")
    print("\n".join(report))
    print(f"index.html {len(standalone.encode('utf-8'))//1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
