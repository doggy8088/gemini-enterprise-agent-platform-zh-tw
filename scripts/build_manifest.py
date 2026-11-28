#!/usr/bin/env python3
"""Parse docs.cloud.google.com sitemap index + 80 sub-sitemaps,
filter gemini-enterprise-agent-platform, strip query/trailing slash, dedupe,
write manifest.json with fetch/translate status fields. Resumable: preserves
existing status when lastmod unchanged."""
import json, re, sys, urllib.parse, urllib.request, concurrent.futures, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://docs.cloud.google.com/gemini-enterprise-agent-platform"
INDEX = "https://docs.cloud.google.com/sitemap.xml"

def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (geap-zhtw-sync)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="ignore")

def main():
    subs = re.findall(r"<loc>(https://[^<]+)</loc>", get(INDEX))
    print(f"sub-sitemaps: {len(subs)}", flush=True)
    urls = {}
    def work(u):
        txt = get(u)
        out = []
        for m in re.finditer(r"<url>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+)</lastmod>)?", txt):
            out.append((m.group(1).strip(), (m.group(2) or "").strip()))
        return out
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for out in ex.map(work, subs):
            for loc, lastmod in out:
                if not loc.startswith(BASE):
                    continue
                p = urllib.parse.urlparse(loc)
                clean = urllib.parse.urlunparse((p.scheme, p.netloc, p.path.rstrip("/") or "/", "", "", ""))
                if clean not in urls or lastmod > urls[clean]:
                    urls[clean] = lastmod
    old = {}
    mf = ROOT / "manifest.json"
    if mf.exists():
        for e in json.loads(mf.read_text()):
            old[e["url"]] = e
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    entries = []
    for url in sorted(urls):
        rel = url[len(BASE):].strip("/") or "index"
        prev = old.get(url, {})
        keep = prev if prev.get("lastmod") == urls[url] else {}
        entries.append({
            "url": url, "relative_path": rel, "lastmod": urls[url],
            "fetch_status": keep.get("fetch_status", "pending"),
            "translate_status": keep.get("translate_status", "pending"),
            "error": keep.get("error", ""), "updated_at": keep.get("updated_at", now),
        })
    mf.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
    print(f"deduped: {len(entries)} -> {mf}")

if __name__ == "__main__":
    main()
