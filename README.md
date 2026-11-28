# Gemini Enterprise Agent Platform 文件 — 台灣繁體中文版

將 Google Cloud 官方文件 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform) 專區全站翻譯為台灣繁體中文（zh-TW）。

## 內容結構

- `raw/` — 英文原文 Markdown（由官方 `{url}.md.txt` 抓取，保留原始路徑階層）
- `zh-tw/` — 台灣繁體中文譯文，路徑與原文一一對應，每檔含 YAML Frontmatter（title / original_title / source_url / lastmod）
- `manifest.json` — 全站頁面清單（由 Sitemap 去重產生），記錄每頁抓取與翻譯狀態，支援斷點續傳
- `glossary.json` — 術語表，統一全站譯法
- `scripts/` — 管線腳本：`build_manifest.py`（Sitemap 解析）、`fetch_raw.py`（原文抓取）、`check.py`（品質閘門：Frontmatter、程式碼圍欄數、連結 URL 一致、禁用詞掃描）

## 翻譯規範

- 台灣資訊工程常用術語（範例、品質、文件、叢集、軟體、專案、記憶體、執行個體、端點、介面、呼叫、提示詞），嚴禁大陸慣用語與簡體字殘留
- 程式碼、CLI 指令、API 欄位、URL 不翻譯；產品與模型專有名詞保留英文原文
- 完整保留 Markdown 標題層級、表格、清單與 Callout 語法

## 進度

試跑完成（2026-11-28）：Sitemap 去重後共 **3,209 頁**（reference 1,819、models 419、machine-learning 415、build 207、notebooks 175、scale 55、govern 44、其他 75），manifest.json 已定版。試跑 5 頁（首頁、build、build/adk、models/start、scale/memory-bank）已翻譯並通過品質閘門，全量批次待啟動。

> 本專案為非官方翻譯，原文版權屬 Google Cloud 所有。
