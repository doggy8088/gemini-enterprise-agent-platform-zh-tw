#!/usr/bin/env python3
"""HTML fallback for manifest entries whose .md.txt returns 404:
fetch page HTML (curl --compressed), extract <article class="devsite-article">,
convert to Markdown with markdownify, save to raw/. Entries whose HTML is
also 404 are marked error='gone (HTTP 404 in sitemap but page missing)'."""
import json, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, "/usr/local/lib/python3.12/dist-packages")
from bs4 import BeautifulSoup
from markdownify import markdownify

def main():
    mf = ROOT / "manifest.json"
    entries = json.loads(mf.read_text())
    todo = [e for e in entries if e["fetch_status"] != "done"]
    print(f"fallback candidates: {len(todo)}")
    done = gone = fail = 0
    for e in todo:
        r = subprocess.run(["curl", "-s", "--compressed", "--max-time", "120",
                            "-w", "\n%{http_code}", e["url"]], capture_output=True, text=True)
        body, _, code = r.stdout.rpartition("\n")
        if code.strip() == "404":
            e["fetch_status"] = "failed"; e["error"] = "gone: HTTP 404 (listed in sitemap, page missing)"
            gone += 1; print("GONE", e["relative_path"]); continue
        if r.returncode != 0 or code.strip() != "200":
            e["error"] = f"html fallback http {code.strip()}"; fail += 1; continue
        mf.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
        soup = BeautifulSoup(body, "html.parser")
        art = soup.find("article", class_="devsite-article")
        if art is None:
            e["error"] = "html fallback: no devsite-article found"; fail += 1; continue
        for tag in art.find_all(["devsite-nav", "nav"]):
            tag.decompose()
        md = markdownify(str(art), heading_style="ATX", strip=["script", "style"])
        dest = ROOT / "raw" / (e["relative_path"] + ".md")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(md.strip() + "\n")
        e["fetch_status"] = "done"; e["error"] = "via HTML fallback (.md.txt 404)"
        done += 1; print("OK", e["relative_path"], len(md))
    mf.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
    print(f"fallback done={done} gone={gone} fail={fail}")

if __name__ == "__main__":
    main()
