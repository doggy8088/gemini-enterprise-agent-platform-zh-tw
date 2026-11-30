#!/usr/bin/env python3
"""QA gate for zh-tw/**/*.md vs raw/**/*.md:
- frontmatter present with title/original_title/source_url/lastmod
- fenced code block count matches raw
- all link URLs identical to raw
- no simplified / mainland terms from glossary forbidden list
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SIMP = re.compile(r"[质档项内调赋视频网络数据这为与个们么时后发点开关闭问题让从对将进还过达产业务员]")
# Verbatim quotes from raw that legitimately contain simplified characters
# (sample consent script in Mandarin, copied 1:1 from the source page).
SIMP_EXEMPT_QUOTES = {
    "models/text-to-speech/voice-replication.md": [
        "我是这段声音的所有者，并已同意通过 Google Cloud 创建我的声音合成模型。",
    ],
}
FORBIDDEN = ["質量", "文档", "集群", "项目", "内存", "示例", "调用", "赋能", "接口", "權杖"]

def links(t): return sorted(re.findall(r"\]\((https?://[^)\s]+)\)", t))
def fences(t): return t.count("```")

def main():
    bad = []
    files = sorted((ROOT / "zh-tw").rglob("*.md"))
    for f in files:
        rel = f.relative_to(ROOT / "zh-tw")
        raw = ROOT / "raw" / rel
        t = f.read_text(errors="ignore")
        errs = []
        if not t.startswith("---"): errs.append("missing frontmatter")
        for k in ("title:", "original_title:", "source_url:", "lastmod:"):
            if k not in t[:800]: errs.append(f"frontmatter missing {k}")
        if raw.exists():
            r = raw.read_text(errors="ignore")
            if fences(t) != fences(r): errs.append(f"fence count {fences(t)} != raw {fences(r)}")
            if links(t) != links(r): errs.append("link URLs differ from raw")
        hits = [w for w in FORBIDDEN if w in t]
        if hits: errs.append(f"forbidden terms: {hits}")
        scan = t
        for q in SIMP_EXEMPT_QUOTES.get(str(rel), []):
            scan = scan.replace(q, "")
        simp_hits = sorted(set(SIMP.findall(scan)))
        if simp_hits: errs.append(f"simplified chars: {simp_hits}")
        if errs: bad.append((str(rel), errs))
    print(f"checked {len(files)}, failed {len(bad)}")
    for rel, errs in bad: print(rel, errs)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
