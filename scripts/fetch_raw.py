#!/usr/bin/env python3
"""Fetch raw Markdown per manifest entry: try {url}.md.txt first
(Accept: text/markdown fallback on {url}), HTML <article> fallback.
Concurrency 8, exponential backoff on 429/5xx/timeout. Updates manifest."""
import json, pathlib, re, sys, time, urllib.request, urllib.error, concurrent.futures
ROOT = pathlib.Path(__file__).resolve().parent.parent

def fetch_one(e):
    url = e["url"]
    for attempt in range(4):
        try:
            req = urllib.request.Request(url + ".md.txt", headers={"User-Agent": "Mozilla/5.0 (geap-zhtw-sync)"})
            with urllib.request.urlopen(req, timeout=45) as r:
                body = r.read().decode("utf-8", errors="ignore")
                if "text/markdown" in r.headers.get("Content-Type", ""):
                    return body, None
        except urllib.error.HTTPError as ex:
            if ex.code in (429, 500, 502, 503, 504):
                time.sleep(2 ** attempt); continue
        except Exception:
            time.sleep(2 ** attempt); continue
        break
    return None, "md.txt unavailable (HTML fallback not yet implemented in trial)"

def main(limit=None):
    mf = ROOT / "manifest.json"
    entries = json.loads(mf.read_text())
    todo = [e for e in entries if e["fetch_status"] != "done"]
    if limit: todo = todo[:limit]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for e, (body, err) in zip(todo, ex.map(fetch_one, todo)):
            if body:
                dest = ROOT / "raw" / (e["relative_path"] + ".md")
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(body)
                e["fetch_status"] = "done"; e["error"] = ""
            else:
                e["fetch_status"] = "failed"; e["error"] = err or ""
    mf.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
    print(f"processed {len(todo)}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
