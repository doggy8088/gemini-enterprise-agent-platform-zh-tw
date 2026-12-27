# 翻譯 Brief（全量批次共用）

工作區：`~/workspace/gemini-enterprise-agent-platform-zhtw/`
原文：`raw/<relative_path>.md` → 譯文：`zh-tw/<relative_path>.md`

## 硬規則
1. 先讀 `glossary.json`（術語對照、保留英文清單、禁用詞）。
2. **token 不翻譯**：token / tokens 一律保留英文；禁止出現「權杖」。
3. 不譯：程式碼（fenced code 與 inline code 內容）、CLI 指令、API 欄位名、URL、檔案路徑、產品與專有名詞（見 glossary keep_original）。
4. 台灣用詞：範例、品質、叢集、記憶體、執行個體、端點、介面、呼叫、提示詞、專案、資料庫、快取、設定、使用者、伺服器、檔案、資料夾、軟體、微調、模型蒸餾。
5. 嚴禁簡體字與大陸用語（質量、文档、集群、项目、内存、示例、调用、接口、赋能、視頻、網絡等）。
6. 暫譯定案（Will 2026-11-29 核准）：grounding→接地、memory poisoning→記憶汙染、few-shot examples→少樣本範例、express mode→快速模式、request→請求、scope→範圍、3-legged/2-legged OAuth→三方／雙方 OAuth、Vibe code 保留英文。
7. 結構必須與原文 1:1：標題層級與數量、清單、表格、程式碼圍欄數量、連結 URL 全部原樣保留（連結文字可譯、URL 不動）。原文沒有 H1 就不要加（網站建置時會自動補）。
7b. HTML fallback 來源的 raw 開頭若有麵包屑連結區塊（首頁／文件／AI and ML／…／API 參考）與「提供意見回饋」行，一律原樣保留（批次 7 教訓：省略會被連結閘門判失敗）。連結文字可譯、URL 不動。
8. Frontmatter（每檔開頭，格式照試跑頁）：
   ```
   ---
   title: "<譯後標題>"
   original_title: "<原文標題>"
   source_url: "<manifest 中該頁 url>"
   lastmod: "<manifest 中該頁 lastmod>"
   ---
   ```
   原文標題 = raw 檔第一個 `#` 標題；若 raw 無 `#` 標題，用 manifest 頁面路徑末段英文化標題為 original_title，title 用其適當中譯。lastmod/url 從 `manifest.json` 查該 relative_path 的紀錄。
9. 譯文品質：信、達、雅。技術文件語氣，句子通順，不逐字硬譯；專有名詞首次出現可保留英文原名不加括號對照。
10. 完成後自我驗證：對自己負責的每檔，比對 raw 與譯文的 ``` 圍欄數相同、連結 URL 集合相同；有問題先修好再回報。

## 回報格式
逐檔列出：relative_path、譯文字數、圍欄數（raw=譯文）、連結數（raw=譯文）、任何疑難（缺標題、特殊格式、術語疑問）。
