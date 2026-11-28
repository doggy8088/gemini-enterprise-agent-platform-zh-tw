#!/usr/bin/env python3
"""Build static site from zh-tw/**/*.md into _site/ for GitHub Pages.

Layout mirrors Google Cloud devsite as closely as practical:
- sticky white header: Google Cloud wordmark, product name, search box,
  links to official docs / Console
- breadcrumb row, three-column body: left nav tree (rendered client-side
  from nav-data.js, scoped to the current top-level section), article,
  right "On this page" TOC (sticky)
- devsite-like typography/colors, callout (aside) styling, gray footer

Untranslated pages appear in nav/search with their English titles and link
to the official docs URL; translated pages link locally.
"""
import html, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "zh-tw"
RAW = ROOT / "raw"
OUT = ROOT / "_site"
BASE = "https://docs.cloud.google.com/gemini-enterprise-agent-platform"

try:
    import markdown
except ImportError:
    subprocess = __import__("subprocess")
    subprocess.run([sys.executable, "-m", "pip", "install", "--break-system-packages", "markdown"], check=True)
    import markdown

SECTION_ZH = {
    "index": "首頁", "build": "建構", "models": "模型",
    "machine-learning": "機器學習", "scale": "擴展", "govern": "治理",
    "notebooks": "Notebooks", "reference": "參考文件", "agents": "代理程式",
    "agent-studio": "Agent Studio", "optimize": "最佳化",
}

CSS = """
:root{--text:#202124;--muted:#5f6368;--link:#1a73e8;--border:#dadce0;--codebg:#f8f9fa;--hover:#f1f3f4}
*{box-sizing:border-box}
body{margin:0;font-family:Roboto,system-ui,-apple-system,"Segoe UI","Noto Sans TC",sans-serif;color:var(--text);font-size:16px;line-height:1.6}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
header.site{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--border);height:64px;display:flex;align-items:center;gap:16px;padding:0 24px}
header.site .brand{display:flex;align-items:center;gap:10px;white-space:nowrap;color:var(--text)}
header.site .brand:hover{text-decoration:none}
header.site .brand img{height:24px}
header.site .brand .cloud{font-family:"Google Sans",Roboto,sans-serif;font-size:22px;color:#5f6368}
header.site .brand .cloud b{font-weight:500;color:#202124}
header.site .divider{width:1px;height:32px;background:var(--border)}
header.site .product{font-size:16px;color:var(--text);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
header.site .product small{display:block;font-size:12px;color:var(--muted);line-height:1.2}
.searchbox{flex:1;max-width:560px;margin:0 auto;position:relative}
.searchbox input{width:100%;height:40px;border:0;border-radius:24px;background:#f1f3f4;padding:0 16px 0 44px;font-size:15px;outline:none}
.searchbox input:focus{background:#fff;box-shadow:0 1px 6px rgba(32,33,36,.28)}
.searchbox .icon{position:absolute;left:14px;top:9px;color:#5f6368;font-size:20px}
.search-results{position:absolute;top:46px;left:0;right:0;background:#fff;border:1px solid var(--border);border-radius:8px;box-shadow:0 4px 16px rgba(0,0,0,.18);max-height:60vh;overflow:auto;display:none}
.search-results a{display:block;padding:10px 16px;color:var(--text)}
.search-results a:hover{background:var(--hover);text-decoration:none}
.search-results .en{color:var(--muted);font-size:12px;border:1px solid var(--border);border-radius:4px;padding:0 4px;margin-left:6px}
header.site .actions{display:flex;gap:12px;align-items:center;white-space:nowrap}
.btn{display:inline-block;padding:8px 16px;border-radius:4px;font-size:14px;font-weight:500}
.btn-outline{border:1px solid var(--border);color:var(--link)}
.btn-outline:hover{background:#f6fafe;text-decoration:none}
.btn-solid{background:var(--link);color:#fff}
.btn-solid:hover{background:#1765cc;text-decoration:none}
.layout{display:flex;align-items:flex-start;max-width:1720px;margin:0 auto}
nav.side{width:280px;flex:0 0 280px;position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;padding:16px 8px 32px 16px;border-right:1px solid var(--border);font-size:14px}
nav.side .sec-title{font-weight:500;padding:8px 8px 4px;color:var(--text)}
nav.side a{display:block;color:#3c4043;padding:5px 8px;border-radius:0 16px 16px 0;line-height:1.35}
nav.side a:hover{background:var(--hover);text-decoration:none}
nav.side a.active{background:#e8f0fe;color:var(--link);font-weight:500}
nav.side a .en{color:#80868b;font-size:11px;border:1px solid var(--border);border-radius:4px;padding:0 3px;margin-left:4px}
nav.side details{margin-left:0}
nav.side details>summary{cursor:pointer;padding:5px 8px;color:#3c4043;border-radius:0 16px 16px 0;list-style:none}
nav.side details>summary:hover{background:var(--hover)}
nav.side .lvl{margin-left:14px;border-left:1px solid #e8eaed;padding-left:2px}
nav.side .top-links a{font-weight:500;color:var(--text)}
main{flex:1;min-width:0;padding:0 40px 64px;max-width:1064px}
.crumbs{font-size:13px;color:var(--muted);padding:14px 0 4px}
.crumbs a{color:var(--muted)}
.crumbs .sep{margin:0 6px;color:#9aa0a6}
article h1{font-family:"Google Sans",Roboto,"Noto Sans TC",sans-serif;font-size:32px;font-weight:400;line-height:1.25;margin:8px 0 16px}
article h2{font-family:"Google Sans",Roboto,"Noto Sans TC",sans-serif;font-size:24px;font-weight:400;margin:40px 0 12px;line-height:1.3}
article h3{font-size:20px;font-weight:500;margin:32px 0 8px}
article h4{font-size:16px;font-weight:500;margin:24px 0 8px}
article p{margin:12px 0}
article ul,article ol{margin:12px 0;padding-left:28px}
article li{margin:6px 0}
code{font-family:"Roboto Mono",ui-monospace,monospace;font-size:.875em;background:var(--codebg);padding:.1em .35em;border-radius:4px}
pre{background:var(--codebg);border:1px solid #e8eaed;border-radius:8px;padding:16px;overflow:auto}
pre code{background:none;padding:0;font-size:13px;line-height:1.55}
table{border-collapse:collapse;width:100%;margin:16px 0;font-size:14px;display:block;overflow-x:auto}
th,td{border:1px solid var(--border);padding:8px 12px;text-align:left;vertical-align:top}
th{background:var(--codebg);font-weight:500}
blockquote{border-left:4px solid #f9ab00;background:#fef7e0;margin:16px 0;padding:8px 16px}
aside{margin:16px 0;padding:12px 16px;border-radius:8px;font-size:15px}
aside.note,aside.success{background:#e8f0fe}
aside.warning{background:#fef7e0}
aside.caution,aside.important,aside.key{background:#fce8e6}
.meta{color:var(--muted);font-size:13px;margin:24px 0 0;border-top:1px solid var(--border);padding-top:12px}
aside.toc{width:232px;flex:0 0 232px;position:sticky;top:88px;margin:24px 24px 0 0;padding:0;font-size:13px;background:none}
aside.toc .toc-title{font-weight:500;font-size:13px;margin-bottom:8px;color:var(--text)}
aside.toc ul{list-style:none;margin:0;padding:0}
aside.toc li{margin:0}
aside.toc a{display:block;color:var(--muted);padding:3px 0 3px 12px;border-left:2px solid var(--border);line-height:1.4}
aside.toc a:hover{color:var(--link);text-decoration:none}
aside.toc li.l3 a{padding-left:24px}
footer.site{background:#f8f9fa;border-top:1px solid var(--border);padding:32px 24px;color:var(--muted);font-size:13px}
footer.site .cols{display:flex;gap:48px;flex-wrap:wrap;max-width:1720px;margin:0 auto}
footer.site h5{margin:0 0 8px;font-size:13px;color:var(--text)}
footer.site ul{list-style:none;margin:0;padding:0}
footer.site li{margin:4px 0}
footer.site a{color:var(--muted)}
footer.site .fineprint{max-width:1720px;margin:24px auto 0;border-top:1px solid var(--border);padding-top:16px}
.badge-unoff{background:#fef7e0;border:1px solid #f9ab00;border-radius:8px;padding:10px 16px;font-size:14px;margin:16px 0}
@media(max-width:1200px){aside.toc{display:none}}
@media(max-width:840px){nav.side{display:none}main{padding:0 20px 48px}header.site .product small{display:none}.searchbox{display:none}}
"""

JS = """
(function(){
  var path = location.pathname.replace(/^\\//,'').replace(/\\.html$/,'') || 'index';
  var section = path.split('/')[0];
  function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
  function renderNav(){
    var nav = document.getElementById('sidenav'); if(!nav || !window.__NAV__) return;
    var html = '<div class="top-links">';
    var misc = '';
    window.__NAV_TOP__.forEach(function(s){
      var link = '<a href="'+s.u+'"'+(s.k===section?' class="active"':'')+'>'+esc(s.t)+'</a>';
      if(s.m) misc += link; else html += link;
    });
    if(misc) html += '<details><summary>其他頁面</summary><div class="lvl">'+misc+'</div></details>';
    html += '</div>';
    var tree = window.__NAV__[section];
    if(tree){
      html += '<div class="sec-title">'+esc(window.__NAV_LABEL__[section]||section)+'</div>';
      html += renderNodes(tree, path);
    }
    nav.innerHTML = html;
  }
  function renderNodes(nodes, cur){
    var h = '';
    nodes.forEach(function(n){
      if(n.c){
        var open = cur === n.p || cur.indexOf(n.p + '/') === 0;
        h += '<details'+(open?' open':'')+'><summary>'+esc(n.t)+'</summary><div class="lvl">';
        if(n.u) h += pageLink(n, cur);
        h += renderNodes(n.c, cur) + '</div></details>';
      } else { h += pageLink(n, cur); }
    });
    return h;
  }
  function pageLink(n, cur){
    return '<a href="'+n.u+'"'+(n.p===cur?' class="active"':'')+'>'+esc(n.t)+(n.en?'<span class="en">EN</span>':'')+'</a>';
  }
  renderNav();
  var input = document.getElementById('q'), box = document.getElementById('qres'), idx = null;
  if(input){
    input.addEventListener('input', function(){
      var q = input.value.trim().toLowerCase(); if(!q){box.style.display='none';return}
      function run(){
        var hits = idx.filter(function(e){return e.t.toLowerCase().indexOf(q)>=0}).slice(0,10);
        box.innerHTML = hits.map(function(e){return '<a href="'+e.u+'">'+esc(e.t)+(e.en?'<span class="en">EN</span>':'')+'</a>'}).join('') || '<a>找不到結果</a>';
        box.style.display = 'block';
      }
      if(idx) run(); else fetch('/search-index.json').then(function(r){return r.json()}).then(function(d){idx=d;run()});
    });
    document.addEventListener('click', function(e){ if(!box.contains(e.target) && e.target!==input) box.style.display='none'; });
  }
})();
"""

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

def raw_title(rel):
    p = RAW / (rel + ".md")
    if not p.exists():
        return None
    head = p.read_text(errors="ignore")[:3000]
    m = re.search(r"^#\s+(.+)$", head, re.M)
    if m:
        return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1)).strip()
    return None

def humanize(seg):
    return seg.replace("-", " ").replace("_", " ").strip().title()

def header_html():
    return f"""<header class="site">
<a class="brand" href="/index.html"><img src="https://www.gstatic.com/images/branding/googlelogo/svg/googlelogo_clr_74x24px.svg" alt="Google"><span class="cloud"><b>Google</b> Cloud</span></a>
<div class="divider"></div>
<a class="product" href="/index.html" style="color:inherit">Gemini Enterprise Agent Platform<small>繁體中文文件（非官方翻譯）</small></a>
<div class="searchbox"><span class="icon">⌕</span><input id="q" type="search" placeholder="搜尋文件" autocomplete="off"><div class="search-results" id="qres"></div></div>
<div class="actions"><a class="btn btn-outline" href="{BASE}" target="_blank" rel="noopener">官方文件</a><a class="btn btn-solid" href="https://console.cloud.google.com/" target="_blank" rel="noopener">主控台</a></div>
</header>"""

def footer_html():
    return """<footer class="site"><div class="cols">
<div><h5>關於</h5><ul><li><a href="https://about.google/" target="_blank" rel="noopener">關於 Google</a></li><li><a href="https://cloud.google.com/" target="_blank" rel="noopener">Google Cloud</a></li></ul></div>
<div><h5>文件</h5><ul><li><a href="https://docs.cloud.google.com/gemini-enterprise-agent-platform" target="_blank" rel="noopener">官方文件（英文）</a></li><li><a href="/catalog.html">已翻譯頁面目錄</a></li></ul></div>
<div><h5>條款</h5><ul><li><a href="https://policies.google.com/privacy" target="_blank" rel="noopener">隱私權</a></li><li><a href="https://policies.google.com/terms" target="_blank" rel="noopener">條款</a></li></ul></div>
</div><div class="fineprint">本網站為非官方翻譯作品，內容以 <a href="https://docs.cloud.google.com/gemini-enterprise-agent-platform" target="_blank" rel="noopener">Google Cloud 官方文件</a> 為準。Google Cloud 與 Gemini 為 Google 的商標。</div></footer>"""

def page_shell(title, body_html, toc_html, crumbs, meta_html, rel):
    return f"""<!doctype html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Gemini Enterprise Agent Platform 文件</title>
<link rel="icon" href="https://www.gstatic.com/images/branding/productlogos/gemini_2025/v1/192px.svg">
<style>{CSS}</style></head><body data-rel="{html.escape(rel)}">
{header_html()}
<div class="layout">
<nav class="side" id="sidenav"><div class="top-links"><a href="/index.html">首頁</a><a href="/catalog.html">已翻譯頁面目錄</a></div></nav>
<main><div class="crumbs">{crumbs}</div>
<article>{body_html}</article>
{meta_html}
</main>
{('<aside class="toc"><div class="toc-title">本頁內容</div>' + toc_html + '</aside>') if toc_html else ''}
</div>
{footer_html()}
<script src="/nav-data.js"></script>
<script>{JS}</script>
</body></html>"""

def main():
    entries = json.loads((ROOT / "manifest.json").read_text())
    translated = {}
    pages = sorted(SRC.rglob("*.md"))
    for p in pages:
        rel = str(p.relative_to(SRC).with_suffix(""))
        fm, _ = parse_frontmatter(p.read_text(errors="ignore"))
        translated[rel] = fm
    # Build nav tree from manifest
    tree = {}
    flat = []
    for e in entries:
        rel = e["relative_path"]
        is_tr = rel in translated
        title = (translated[rel].get("title") if is_tr else None) or raw_title(rel) or humanize(rel.split("/")[-1])
        node = {"p": rel, "t": title,
                "u": f"/{rel}.html" if is_tr else e["url"],
                "en": not is_tr}
        flat.append(node)
        parts = rel.split("/")
        cur = tree
        for i, seg in enumerate(parts[:-1]):
            key = "/".join(parts[:i + 1])
            cur = cur.setdefault(key, {"p": key,
                                       "t": SECTION_ZH.get(seg) if i == 0 else humanize(seg),
                                       "c": {}, "page": None})["c"]
        parent = cur.setdefault(rel, {"p": rel, "t": node["t"], "c": {}, "page": None})
        parent["page"] = node
        parent["t"] = node["t"] if len(parts) > 1 else parent["t"]
    def to_list(d):
        out = []
        for k in sorted(d.keys()):
            n = d[k]
            kids = to_list(n["c"])
            pg = n["page"]
            if kids:
                out.append({"p": n["p"], "t": pg["t"] if pg else n["t"],
                            "u": pg["u"] if pg else None,
                            "en": pg["en"] if pg else None, "c": kids})
            elif pg:
                out.append({"p": pg["p"], "t": pg["t"], "u": pg["u"], "en": pg["en"]})
        return out
    nav_by_section = {}
    labels = {}
    top = []
    for key in sorted(tree.keys()):
        seg = key.split("/")[0]
        if key == "index":
            top.append({"k": "index", "t": "首頁", "u": "/index.html"})
            continue
        conv = to_list({key: tree[key]})[0]
        if "c" in conv:
            items = ([{"p": conv["p"], "t": conv["t"], "u": conv["u"], "en": conv["en"]}] if conv.get("u") else []) + conv["c"]
            nav_by_section[seg] = items
            labels[seg] = SECTION_ZH.get(seg, humanize(seg))
            top.append({"k": seg, "t": labels[seg],
                        "u": conv.get("u") or f"/catalog.html#{seg}"})
        else:
            top.append({"k": seg, "t": conv["t"], "u": conv["u"], "m": 1})
    OUT.mkdir(exist_ok=True)
    (OUT / "CNAME").write_text("gemini-enterprise-agent-platform-zh-tw.gh.miniasp.com\n")
    (OUT / "nav-data.js").write_text(
        "window.__NAV__=" + json.dumps(nav_by_section, ensure_ascii=False) + ";\n"
        "window.__NAV_TOP__=" + json.dumps(top, ensure_ascii=False) + ";\n"
        "window.__NAV_LABEL__=" + json.dumps(labels, ensure_ascii=False) + ";\n")
    (OUT / "search-index.json").write_text(json.dumps(
        [{"t": n["t"], "u": n["u"], "en": n["en"]} for n in flat], ensure_ascii=False))
    # Render translated pages
    rels = set(translated)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    for p in pages:
        rel = str(p.relative_to(SRC).with_suffix(""))
        fm, body = parse_frontmatter(p.read_text(errors="ignore"))
        def fix_link(m):
            label, url = m.group(1), m.group(2)
            mm = re.match(r"https://docs\.cloud\.google\.com/gemini-enterprise-agent-platform(.*?)\.md\.txt(#.*)?$", url)
            if mm:
                target = mm.group(1).strip("/") or "index"
                if target in rels:
                    depth = rel.count("/")
                    prefix = "../" * depth
                    return f"[{label}]({prefix}{target}.html{mm.group(2) or ''})"
            return m.group(0)
        body = re.sub(r"\[([^\]]*)\]\((https://[^)\s]+)\)", fix_link, body)
        md.reset()
        content = md.convert(body)
        if "<h1" not in content:
            # devsite renders the page title as H1 even when the source
            # markdown has none; mirror that with the frontmatter title.
            content = f"<h1>{html.escape(fm.get('title') or rel)}</h1>\n" + content
        toc_items = []
        for tok in getattr(md, "toc_tokens", []):
            toc_items.append((2, tok["id"], tok["name"]))
            for ch in tok.get("children", []):
                toc_items.append((3, ch["id"], ch["name"]))
        toc_html = ""
        if toc_items:
            toc_html = "<ul>" + "".join(
                f'<li class="l{lvl}"><a href="#{i}">{html.escape(n)}</a></li>'
                for lvl, i, n in toc_items) + "</ul>"
        title = fm.get("title") or rel
        segs = rel.split("/")
        crumb_parts = ['<a href="/index.html">首頁</a>']
        for i, s in enumerate(segs[:-1]):
            crumb_parts.append(f'<span class="sep">›</span><a href="/catalog.html#{segs[0]}">{html.escape(SECTION_ZH.get(s, humanize(s)) if i == 0 else humanize(s))}</a>')
        crumb_parts.append(f'<span class="sep">›</span>{html.escape(title)}')
        meta = (f'<div class="meta">原文：<a href="{html.escape(fm.get("source_url", ""))}" target="_blank" rel="noopener">'
                f'{html.escape(fm.get("original_title", ""))}</a>'
                + (f'｜最後更新：{html.escape(fm["lastmod"][:10])}' if fm.get("lastmod") else "") + "</div>")
        out_path = OUT / (rel + ".html")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(page_shell(title, content, toc_html, "".join(crumb_parts), meta, rel))
    # Catalog page (same shell)
    groups = {}
    for n in flat:
        if not n["en"]:
            groups.setdefault(n["p"].split("/")[0], []).append(n)
    lis = ""
    for g in sorted(groups):
        lis += f'<h2 id="{html.escape(g)}">{html.escape(SECTION_ZH.get(g, g))}</h2><ul>'
        lis += "".join(f'<li><a href="{n["u"]}">{html.escape(n["t"])}</a></li>' for n in sorted(groups[g], key=lambda x: x["p"]))
        lis += "</ul>"
    done = sum(len(v) for v in groups.values())
    cat_body = (f"<h1>已翻譯頁面目錄</h1><p>已翻譯 {done} 頁 / 全部 {len(entries)} 頁（翻譯進行中）。"
                f"未翻譯頁面可在左側導覽或搜尋中找到，連往官方英文文件。</p>" + lis)
    (OUT / "catalog.html").write_text(page_shell(
        "已翻譯頁面目錄", cat_body, "", '<a href="/index.html">首頁</a><span class="sep">›</span>已翻譯頁面目錄', "", "catalog"))
    print(f"built {len(pages)} translated pages, nav sections={len(nav_by_section)}, search entries={len(flat)}")

if __name__ == "__main__":
    main()
