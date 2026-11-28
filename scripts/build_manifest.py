#!/usr/bin/env python3
"""Parse docs.cloud.google.com sitemap index + 80 sub-sitemaps,
filter gemini-enterprise-agent-platform, strip query/trailing slash, dedupe,
write manifest.json. Resumable: preserves status when lastmod unchanged.

IMPORTANT: sub-sitemaps are ~64MB uncompressed; fetching without
Accept-Encoding gzip makes the egress proxy return HTTP 500. Always
download with `curl --compressed` (verified 2026-11-28)."""
import json, re, subprocess, sys, urllib.parse, concurrent.futures, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://docs.cloud.google.com/gemini-enterprise-agent-platform"
INDEX = "https://docs.cloud.google.com/sitemap.xml"
TMP = pathlib.Path("/tmp/geap-sitemaps"); TMP.mkdir(exist_ok=True)

def curl(url, dest=None, tries=3):
    for i in range(tries):
        cmd = ["curl", "-s", "--compressed", "--fail", "--max-time", "300", url]
        if dest: cmd += ["-o", str(dest)]
        r = subprocess.run(cmd, capture_output=True, text=(dest is None))
        if r.returncode == 0:
            return pathlib.Path(dest).read_text(errors="ignore") if dest else r.stdout
    raise RuntimeError(f"curl failed: {url}")

def work(i, u):
    dest = TMP / f"sub_{i}.xml"
    txt = curl(u, dest)
    out = []
    for m in re.finditer(r"<url>\s*<loc>([^<]+)</loc>(?:\s*<lastmod>([^<]+)</lastmod>)?", txt):
        out.append((m.group(1).strip(), (m.group(2) or "").strip()))
    dest.unlink(missing_ok=True)
    print(f"sub {i}: {len(out)} urls", flush=True)
    return out

def main():
    subs = re.findall(r"<loc>(https://[^<]+)</loc>", curl(INDEX))
    print(f"sub-sitemaps: {len(subs)}", flush=True)
    urls = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(work, i, u): u for i, u in enumerate(subs)}
        for fut in concurrent.futures.as_completed(futs):
            for loc, lastmod in fut.result():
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
    print(f"deduped: {len(entries)} -> {mf}", flush=True)

if __name__ == "__main__":
    main()
