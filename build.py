"""Build a public index of retired HTB writeups.

1. Put your HTML writeups in  writeups/   (e.g. writeups/nexus.html)
2. Add each RETIRED box to retired.txt, one file name per line, without .html
3. Run:  python build.py
4. Upload only the  docs/  folder.
"""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SRC, OUT = ROOT / "writeups", ROOT / "docs"


def first(pattern, text, default):
    m = re.search(pattern, text, re.I)
    return m.group(1) if m else default


def info(path):
    raw = path.read_text(encoding="utf-8", errors="ignore")
    body = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    title = first(r"<title[^>]*>(.*?)</title>", raw, path.stem)
    return {
        "file": path.name,
        "title": html.unescape(title).strip(),
        "os": first(r"\b(Linux|Windows)\b", text, "Other").title(),
        "level": first(r"\b(Easy|Medium|Hard|Insane)\b", text, "Unrated").title(),
    }


def main():
    listing = ROOT / "retired.txt"
    retired = set()
    if listing.exists():
        retired = {
            line.strip().lower()
            for line in listing.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        }
    SRC.mkdir(exist_ok=True)
    if OUT.exists():
        shutil.rmtree(OUT)  # so an unlisted box never stays online
    (OUT / "w").mkdir(parents=True)

    shutil.copytree(ROOT / "assets", OUT / "assets")
    items = []
    for path in sorted(SRC.glob("*.html")):
        if path.stem.lower() not in retired:
            print("skipped (not in retired.txt):", path.name)
            continue
        shutil.copy(path, OUT / "w" / path.name)
        if (SRC / path.stem).is_dir():  # images: writeups/<name>/
            shutil.copytree(SRC / path.stem, OUT / "w" / path.stem)
        items.append(info(path))

    data = json.dumps(items).replace("<", "\\u003c")
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    (OUT / "index.html").write_text(page.replace("__DATA__", data), encoding="utf-8")

    domain_file = ROOT / "domain.txt"
    domain = domain_file.read_text(encoding="utf-8").strip() if domain_file.exists() else ""
    if domain:
        (OUT / "CNAME").write_text(domain + "\n", encoding="utf-8")
        base = f"https://{domain}"
        (OUT / "robots.txt").write_text(
            f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8"
        )
        urls = [base + "/"] + [f"{base}/w/{i['file']}" for i in items]
        body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
        (OUT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{body}</urlset>\n",
            encoding="utf-8",
        )

    print(f"built {len(items)} writeup(s) into {OUT}")
    for f in ROOT.glob("google*.html"):
        shutil.copy(f, OUT / f.name)


if __name__ == "__main__":
    main()

import shutil
shutil.copytree(ROOT / 'static', OUT, dirs_exist_ok=True)
