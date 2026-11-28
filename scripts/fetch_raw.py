#!/usr/bin/env python3
"""Fetch raw Markdown per manifest entry via curl --compressed
({url}.md.txt first). Concurrency 6, retries with backoff on failure.
Updates manifest fetch_status. (curl required: plain urllib through the
egress proxy returns HTTP 500 on large responses, verified 2026-11-28.)"""
import json, pathlib, subprocess, sys, time, concurrent.futures
ROOT = pathlib.Path(__file__).resolve().parent.parent

def fetch_one(e):
    url = e["url"] + ".md.txt"
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "--compressed", "--fail", "--max-time", "120",
                            "-H", "Accept: text/markdown", url],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout, None
        time.sleep(2 ** attempt)
    return None, f"md.txt fetch failed after retries: {url}"

def main(limit=None):
    mf = ROOT / "manifest.json"
    entries = json.loads(mf.read_text())
    todo = [e for e in entries if e["fetch_status"] != "done"]
    if limit: todo = todo[:limit]
    done = fail = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for e, (body, err) in zip(todo, ex.map(fetch_one, todo)):
            if body:
                dest = ROOT / "raw" / (e["relative_path"] + ".md")
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(body)
                e["fetch_status"] = "done"; e["error"] = ""; done += 1
            else:
                e["fetch_status"] = "failed"; e["error"] = err or ""; fail += 1
    mf.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
    print(f"processed {len(todo)}: done={done} failed={fail}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
