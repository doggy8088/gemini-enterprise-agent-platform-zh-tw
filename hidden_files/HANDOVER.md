# Gemini Enterprise Agent Platform 繁中版 — 管線交接說明

本檔隨 `handover-pipeline` 分支提供，給接手每日同步的小奇查閱。任務本體在 `main` 分支：`raw/`（英文原文快照）、`zh-tw/`（台灣繁體中文譯文）、`manifest.json`（進度真相來源）、`glossary.json`（術語表）、`scripts/`（抓取／建站／檢查）。網站成品在 `gh-pages` 分支，網址 https://gemini-enterprise-agent-platform-zh-tw.gh.miniasp.com/（URL 為 `.html` 結尾，目錄斜線式會 404）。

## 每日同步流程

1. 抓官方 Sitemap（https://docs.cloud.google.com/gemini-enterprise-agent-platform 的 sitemap 索引與子 sitemap；curl 必須加 `--compressed`，否則約 64MB 的子 sitemap 會被 proxy 回 500），彙整頁面清單與各頁 lastmod。
2. 與 `manifest.json` 比對：新增頁、更新頁（lastmod 晚於 manifest）、消失頁、以及 6 頁已知失敗頁是否已可抓。注意官方會批量 bump lastmod 而無內容變動（2026-12-04 一次 904 頁），更新頁須抓原文逐段 diff，內容無變動就不重譯、不推送，只更新 manifest 的 lastmod 亦可不做。
3. 無新增／無實質更新／無消失：安靜結束，不回報、不動 repo 與網站。
4. 有異動：逐頁抓原文（優先 `{url}.md.txt` 且 curl `--compressed`；404 改走 HTML fallback 擷取 `<article class="devsite-article">` 以 markdownify 轉 Markdown），存 `raw/` 對應路徑；依 `hidden_files/TRANSLATION_BRIEF.md` 與 `glossary.json` 翻譯存 `zh-tw/`。更新頁只重譯變動段落，逐段 diff 核對。
5. 更新 `manifest.json`，跑 `python3 scripts/check.py` 須 0 失敗才推送。
6. 推 main：先查遠端 main HEAD 並確認無其他主分支推送執行中，再以 Git Data API upsert 異動檔案＋manifest.json（本分支 `hidden_files/push_files.py` 為參考實作，認證改用你那邊的憑證路徑）。消失頁自 `raw/`、`zh-tw/`、manifest 移除並推送刪除。
7. 重建網站：`python3 scripts/build_site.py` 後以拆 tree 方式推 gh-pages（參考 `hidden_files/push_pages_split.py`：每目錄存檢查點可續跑、含 site fingerprint 檢查）。絕不可用單一 tree 整站推送（3,200+ 條目單一請求會 502）。
8. 推送後抽查：首頁與本次異動 1–2 頁回 200 且為繁中（`lang="zh-Hant-TW"`）。
9. 回報送連線聊天室（小愷轉 Will）：結論（補譯幾頁、main 與 gh-pages 新 sha、抽查結果）＋逐檔變更表（檔名附繁中網站連結、類型 新增／編輯／刪除、一句摘要）。單輪超過 80 檔時，聊天室列內容頁全表、其餘註明筆數，完整清單另附。

## 硬規則

- token／tokens 一律保留英文（Will 定案）；「權杖」在 glossary 與 check.py 禁用詞清單內。禁用詞另含質量、文档、集群、项目、内存、示例、调用、接口、赋能等，完整清單見 TRANSLATION_BRIEF.md 與 check.py。
- 台灣用詞：範例、品質、叢集、記憶體、執行個體、端點、介面、呼叫、提示詞、專案、資料庫、快取、設定、使用者、伺服器、檔案、資料夾、軟體、微調、模型蒸餾；metadata→中繼資料、data store→資料存放區、bucket→值區、reranking→重新排名、context cache→脈絡快取、session→工作階段。
- 術語定案：grounding→接地、memory poisoning→記憶汙染、context poisoning→上下文汙染、few-shot examples→少樣本範例、express mode→快速模式、request→請求、scope→範圍、3-legged／2-legged OAuth→三方／雙方 OAuth、Vibe code 保留英文。
- 程式碼／CLI／API 欄位／URL／專有名詞不譯；結構 1:1（標題、清單、表格、圍欄數、連結 URL 集合）；frontmatter 四欄位（title／original_title／source_url／lastmod）；原文無 H1 不加（網站自動以 title 補）；原文瑕疵 1:1 保留。
- Pre-GA／Preview 法務樣板（含授權、SLA、臨床免責等法律聲明）一律保留英文不譯；一般 NOTE／CAUTION 照譯，提示框標籤用「注意：／警告：／重要：／提示：」。
- REST／RPC／MCP 參考頁：只譯散文與標題。Operation→作業、Union field／Union type 保留英文、Required→必填、Optional→選填、JSON representation→JSON 表示法、Output only→僅供輸出、Immutable→不可變更、context window→上下文視窗、ML 語境 feature→特徵、Trial 保留英文、measurement→量測結果。
- getIamPolicy 譯「取得資源的存取控制政策。」；setIamPolicy 定案句「在指定資源上設定存取控管政策。取代任何現有政策。」不可混用。
- 顯示層陷阱：工具顯示會把 secret 遮罩成字面 `<redacted>`、把 `"` 顯示為 `\"`，絕不可抄入譯文；程式碼以原始位元組複製並以位元組計數／`od -c` 驗證。原文檔內實有的字面 `"Bearer <redacted>"`、`Bearer token123` 屬原文實有、原樣保留。
- 成對相似頁（v1beta1 與 v1 同名頁）不可互相套用，須逐行 diff；沿用譯文為基底時 grep 核實無殘留舊版路徑。
- 推送序列化：push 工具皆「開頭讀一次 HEAD、最後無條件 PATCH ref」，並行推送會互相覆蓋。推送前查遠端對應分支 HEAD 與有無其他推送執行中；main 與 gh-pages 不同分支可並行，`_site/` 為共用目錄、build 會重建覆寫。
- GitHub API 硬停規則：遇 403（rate limit）／5xx／連線中斷不連續重試；查證 HEAD 未更動後間隔 30 秒單次重跑可接受；仍失敗就明確回報卡點與未落地範圍，不要自行排補推。
- 絕不傳遞或索取任何 token／憑證；推送一律 GitHub API 以 doggy8088 權限（你那邊自備憑證路徑）、不邀 collaborator。

## 已知失敗頁（6 頁，官方問題，每輪順手重試）

- 404：`quotas`、`tpc-differences`、`scale/iam-conditions`、`machine-learning/start/introduction-unified-platform`、`models/partner-models/claude/structured_outputs`
- 200 但內文空白：`machine-learning/prompts/prompt-optimizer-custom-job`

manifest 已標記 fetch 失敗與原因；任一頁恢復可抓就比照新增頁翻譯發佈並在回報中註明。

## 未決事項（待 Will 裁示，不要自行決定）

丙類 19 組慣例分歧（方法頁 original_title 風格、Methods／Enums 表頭譯否、資源頁 frontmatter 形式、空白嚴格 1:1 政策、結構定義 vs 結構描述、發布者 vs 發布商模型、規則運算式 vs 正規表示式、perimeter 邊界 vs 周界、resilience 韌性 vs 彈性等），清單見本分支 `hidden_files/acceptance-report-2026-12-01.md` 的 C 部。未決不擋同步，照現行做法跑；新譯文遇到分歧點時比照同類頁面多數形式。

## 翻譯準則

遵循已傳給你的 `zhtw_translation_quality` 技能；與本專案 glossary、TRANSLATION_BRIEF.md 或 Will 個別裁示衝突時，以專案文件與 Will 裁示為準。
