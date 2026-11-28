#!/usr/bin/env python3
"""Build static site from zh-tw/**/*.md into _site/ for GitHub Pages.
- Parses YAML frontmatter (title/original_title/source_url/lastmod)
- Renders Markdown (tables, fenced code, toc) with python-markdown
- Rewrites internal docs.cloud.google.com .md.txt links to local .html when
  a translated page exists; otherwise leaves the official URL untouched
- Emits index listing grouped by top-level section, plus per-page HTML with
  nav, source link and lastmod. lang=zh-Hant-TW."""
import html, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "zh-tw"
OUT = ROOT / "_site"

try:
    import markdown
except ImportError:
    subprocess = __import__("subprocess")
    subprocess.run([sys.executable, "-m", "pip", "install", "--break-system-packages", "markdown"], check=True)
    import markdown

def parse_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fm = {}
    for line in text[3:end].splitlines():
        m = re.match(r'(\w+):\s*"(.*)"\s*$', line.strip())
        if m: fm[m.group(1)] = m.group(2)
    return fm, text[end + 4:].lstrip("\n")

def main():
    pages = sorted(SRC.rglob("*.md"))
    rels = {str(p.relative_to(SRC).with_suffix("")) for p in pages}
    OUT.mkdir(exist_ok=True)
    (OUT / "CNAME").write_text("gemini-enterprise-agent-platform-zh-tw.gh.miniasp.com\n")
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    items = []
    for p in pages:
        rel = p.relative_to(SRC)
        fm, body = parse_frontmatter(p.read_text(errors="ignore"))
        def fix_link(m):
            label, url = m.group(1), m.group(2)
            mm = re.match(r"https://docs\.cloud\.google\.com/gemini-enterprise-agent-platform(.*?)\.md\.txt(#.*)?$", url)
            if mm:
                target = mm.group(1).strip("/") or "index"
                if target in rels:
                    return f"[{label}]({target}.html{mm.group(2) or ''})"
            return m.group(0)
        body = re.sub(r"\[([^\]]*)\]\((https://[^)\s]+)\)", fix_link, body)
        md.reset()
        content = md.convert(body)
        title = fm.get("title") or rel.stem
        out_path = OUT / rel.with_suffix(".html")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Gemini Enterprise Agent Platform 繁體中文文件</title>
<style>body{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans TC",sans-serif;max-width:880px;margin:2rem auto;padding:0 1rem;line-height:1.7;color:#202124}}pre{{background:#f6f8fa;padding:1rem;overflow:auto;border-radius:8px}}code{{background:#f1f3f4;padding:.1em .3em;border-radius:4px}}pre code{{background:none;padding:0}}table{{border-collapse:collapse}}td,th{{border:1px solid #dadce0;padding:.4rem .6rem}}a{{color:#1a73e8}}blockquote{{border-left:4px solid #f9ab00;background:#fef7e0;margin:1rem 0;padding:.5rem 1rem}}.meta{{color:#5f6368;font-size:.9em;border-bottom:1px solid #dadce0;padding-bottom:.5rem;margin-bottom:1rem}}</style>
</head><body>
<p><a href="/index.html">← 文件首頁</a></p>
<div class="meta">原文：<a href="{html.escape(fm.get('source_url',''))}">{html.escape(fm.get('original_title',''))}</a>{('｜最後更新：' + html.escape(fm['lastmod'][:10])) if fm.get('lastmod') else ''}</div>
{content}
</body></html>""")
        items.append((str(rel.with_suffix("")), title))
    groups = {}
    for rel, title in items:
        groups.setdefault(rel.split("/")[0] if "/" in rel else "(首頁)", []).append((rel, title))
    lis = "\n".join(
        f"<h2>{html.escape(g)}</h2><ul>" + "".join(
            f'<li><a href="{r}.html">{html.escape(t)}</a></li>' for r, t in sorted(v)) + "</ul>"
        for g, v in sorted(groups.items()))
    total = 0
    mf = ROOT / "manifest.json"
    if mf.exists():
        total = len(json.loads(mf.read_text()))
    listing = f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gemini Enterprise Agent Platform 繁體中文文件</title>
<style>body{{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans TC",sans-serif;max-width:880px;margin:2rem auto;padding:0 1rem;line-height:1.7;color:#202124}}a{{color:#1a73e8}}</style>
</head><body>
<h1>Gemini Enterprise Agent Platform — 台灣繁體中文文件</h1>
<p>Google Cloud 官方文件的非官方繁體中文翻譯。已翻譯 {len(items)} 頁 / 全部 {total} 頁（翻譯進行中）。</p>
{lis}
</body></html>"""
    (OUT / "catalog.html").write_text(listing)
    idx = OUT / "index.html"
    if not (SRC / "index.md").exists():
        idx.write_text(listing)
    else:
        # zh-tw/index.md already rendered to index.html; add catalog link
        idx.write_text(idx.read_text().replace("</body>",
            '<p><a href="/catalog.html">全部已翻譯頁面目錄</a></p></body>'))
    print(f"built {len(items)} pages -> {OUT}")

if __name__ == "__main__":
    main()
