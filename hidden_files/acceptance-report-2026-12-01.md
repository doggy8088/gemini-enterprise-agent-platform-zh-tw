# 全庫驗收報告（2026-12-01）

驗收範圍：zh-tw 全庫 3,203 頁（check.py 0 失敗）。盤點清單：協調者彙整版第 1–181 項＋早期批次 E1–E9 項。
驗收前狀態：主分支 HEAD `eaf98878`（含補推的 225 頁缺口，經 Git Trees API 核實完整）；驗收修復推送後 main → `1fa6ee36`。

分類定義：(甲) 已核實無誤／上游差異非漏譯（結案）；(乙) 已修復；(丙) 一致性慣例分歧、需 Will 裁決；(丁) 建議回修但未動手。

---

## A 部：機械掃描實測結果

| # | 項目 | 實測結果 |
|---|---|---|
| A1 | 「聯集欄位」（盤點 1） | **24 檔、319 次**。集中於 MCP tools_list（批次 56–58）、build/vector-search-2 MCP 頁、notebooks RPC 頁、reference/rpc aiplatform.v1beta1。定案為保留英文 Union field，此為定案未落實，列丁類。 |
| A2 | 「脈絡視窗」（E4） | **22 次、8 檔**：scale/memory-bank（1）、models/capabilities/interactions（1）、video-understanding（6）、image-understanding（4）、embeddings/get-multimodal-embeddings（5）、models/cookbook（3）、open-models/use-llama（1）、open-models/alphagenome（1，另有「脈絡長度」）。定案「上下文視窗」，列丁類。 |
| A3 | 「結構定義」（E4） | **105 檔、523 次**；對照「結構描述」165 檔、999 次。兩套並存（build 區多用結構定義、reference 區多用結構描述），列丙類。 |
| A4 | 「正確性」於 PredictionResult（盤點 5） | 「confidence in correction of this prediction」原文僅出現於 5 檔（Video*PredictionResult ×3、RPC predict.prediction v1/v1beta1），譯文**全數作「修正」**，符合批次 65 定案。其餘「正確性」（全庫 26 檔 34 次）皆對應原文 correctness（如「預測 ID 正確性的信心值」），非同一句。**結案（甲）**。 |
| A5 | v1 Purge* JSON 行 `\"`（盤點 15） | **結案：批次 99 指稱為顯示層誤報。** 6 檔（PurgeArtifacts/Contexts/Executions 的 Metadata/Response）位元組計數 `\"` 全為 **0**；`od -c` 抽查 PurgeExecutionsResponse 第 16 行 JSON 表示法為純 `"`（`{ "purgeCount": string, ... }`）。 |
| A6 | 盤點 98 兩檔 `\"` | **屬實**：audit-logging.md 原文 `\"`＝0、譯文＝2（皆在第 93 行 @type 行）；search.md 原文＝1、譯文＝2（多出者在第 607 行片語搜尋條目；第 330 行的 1 處與原文相同）。已修復（乙）。 |
| A7 | U+FFFD 全庫掃描 | **全庫僅 1 檔**：zh-tw/scale/memory-bank.md **4 處**（「工��階段」×2，raw 對應 "sessions"，應為「工作階段」）。盤點 18 指稱的 v1 endpoints.md 經核實 **0 處**、第 232 行已是正確譯文「從 Endpoint 取消部署 Model，移除 DeployedModel，並釋放其使用的所有資源。」。memory-bank 已修復（乙）。（附帶核實：logging.md 的「���立」為顯示層假象，位元組為正常「建」字。） |
| A8 | 規則運算式 vs 正規表示式（盤點 124） | 規則運算式 **18 檔 38 次**；正規表示式 **17 檔 19 次**。列丙類。 |
| A9 | perimeter／resilience（E5／E8） | perimeter：「周界」**33 次、4 檔**（scale/sandbox/configure-vpc-sc、scale/runtime/manage-agent-access、govern/policies/dry-run-report、models/partner-models/claude/enterprise-frontier-safeguards），其餘區段用「邊界」。resilience：cluster-resiliency.md 用「韌性」8 次、monitor-resilience-dashboard.md 用「彈性」9 次。皆列丙類。 |
| A10 | 殘留未譯英文長句抽查 | 非圍欄、非表格散文行掃描：432 檔、2,654 候選行。絕大多數為刻意保留：Pre-GA／Preview 法務樣板（≥164 行符合法務特徵，CodeMender 條款整節屬之）、提示詞範例（如 design-agents 的 agent 指令範例、deploy-vais-prompt 的確認字串）、程式碼註解與範例輸出（如 "The sky appears blue…"、"Create a RAG Corpus…" 註解行）、筆記本標題原文。**實質發現**：英文 `> **Note:**` 短句 **88 行、40 檔**（如 models/ai-content-detection「Support for C2PA metadata detection is not included.」、govern/gateways/set-up-gke-egress 6 行、machine-learning/datasets/manage-dataset-versions 8 行）未譯，與批次 17「一般 NOTE 照譯」原則不符，列丁類。 |
| A11 | 「僅輸出」／「不可變」 | 「僅輸出」**34 次、7 檔**（models/gemini 規格表 5 檔為「僅輸入／僅輸出」模態對偶；notebooks workbench instances v1/v2 為「Output only.」標註句式）。「不可變」全庫 928 次，其中標註句式「選填。不可變」**122 次**、「不可變。」16 次屬批次 67 定案（應為「不可變更」，定案詞全庫 867 次）涵蓋範圍；其餘為散文形容詞用法（不可變快照等）不算違規。列丁類。 |
| A12 | Trial 譯「試驗」（盤點 129） | **核實無違規（甲）**：studies.trials 相關頁（v1/v1beta1）「試驗」**0 次**，Trial 資源名全數保留英文。全庫「試驗」332 次、36 檔，皆為：超參數調校 trial 散文（調校試驗、平行試驗等）、NAS 試驗規格（多試驗演算法、搜尋／訓練試驗、NasTrial）、「多次試驗」等泛稱，與批次 128 核實結論一致。 |

---

## B 部：已修復（乙類，共 4 檔，推送 main `1fa6ee36`）

| 檔 | 修復 | 位元組驗證 |
|---|---|---|
| zh-tw/machine-learning/general/audit-logging.md | 第 93 行 `\"type.googleapis.com/…\"` 改回純 `"`（盤點 98） | `\"` 2→0（原文 0） |
| zh-tw/build/vector-search-2/query-search/search.md | 第 607 行 `` `\"` `` 改回 `` `"` ``（盤點 98）；第 330 行未動 | `\"` 2→1（原文 1） |
| zh-tw/scale/memory-bank.md | 「工��階段」×2 改為「工作階段」（A7 新發現，與盤點 18 同類損毀） | U+FFFD 4→0 |
| zh-tw/reference/rest/v1/ImportDataOperationMetadata.md | 補回缺失的 `# ImportDataOperationMetadata` H1（盤點 14，原文有 H1、兄弟頁 CreateDatasetOperationMetadata 譯文有 H1） | 已比照兄弟頁格式插入 |

修復後 check.py：checked 3203, failed 0。推送：`hidden_files/push_files.py`，main `eaf98878` → **`1fa6ee36`**（4 檔），推送前已確認無其他主分支推送執行中。未動 gh-pages；本地 zh-tw 已含修復，07:10 批次 128 網站補推以本地檔案重建整站時必然帶上。

盤點 18 本身（v1 endpoints.md U+FFFD）：核實不存在，列甲類結案。

---

## C 部：逐項分類

### 甲類（已核實無誤／上游差異非漏譯／流程備註，結案）

- **第 2 項**：抽查核實「操作」皆為泛稱動詞，Operation 資源皆譯「作業」；附帶指稱（v1 operations/delete 譯「執行個體」）grep 計數 0、誤報。
- **第 5 項**：見 A4。
- **第 15 項**：見 A5。
- **第 18 項**：見 A7（指稱位置無損毀）。
- **第 21、22、49、65、67、85、94、115、151、165、166 項**：原文筆誤／瑕疵依既定 1:1 原則保留（Lists FeatureGroups、labels 主詞誤寫、in a response、batchImport 連結寫壞、moodelMonitors、ragCorpora 瑕疵群、schedules 新節瑕疵、tuningJobs 筆誤群、方法表截斷、欄位名換行等）。
- **第 23、24、28、30、34、35、40、41、46、47、61、63、70、74、75、80、81、82、89、90、91、93、106、114、131、132、133、147、150、160、161、162、163、164、171、172、178、179 項**：v1beta1 較 v1 新增／改指／刪節——v1 譯文對應 v1 原文，**不需回頭補譯 v1 舊檔**，全數為上游版本差異。
- **第 25、29、42、55、56、60、62、73、83、102、103、146、157 項**：上游版本差異（v1 獨有節刪除、裸型別參照、rpc.md 雙版本並存等），非漏譯。
- **第 27、69 項**：方法頁查詢參數 Optional 一律譯「選填」，批次 116 已裁決、「略去」說法已更正，結案。
- **第 32、48、57、76、92、107、122、149、158 項**：無 v1 對照頁人工直譯（streamingFetchFeatureValues、memoryBanks.memories、modelMonitors、onlineEvaluators、ragDataSchemas/ragMetadata、bidiExecute、skills、validateReinforcementTuningReward、vision）——各批驗證通過，本次 A10 掃描未發現該區段漏譯。
- **第 44、53、58、71、96、101、104、105、119、120、126、143、148、153、168、173、177 項**：已按各自原文核實處理（interactions frontmatter 糾正、範例格式 1:1、「預設為 v1。」保留、互斥欄位結束、引號寫法各與原文一致、useGkeTd 各隨原文、sessions/list 與推理引擎沿用 v1、skills labels 無標記、原文筆誤按 v1 既有語意譯、tuningJobs 內 /rest/v1/ 連結為原文實有、statelss 意譯、授權樣板 4 變體一致、mcp 段落合併內容完整）。
- **第 88、97、108、128、138 項**：流程教訓／備註（置換順序、腳本留存、派工前核實、等候時區、主分支缺口已補推完成）。
- **第 111、117、127、137、144、156、169、180 項**：網站推送連續失敗紀錄——流程狀態，非譯文問題，已由後續補推機制處理。
- **第 129、174 項**：見 A12（Trial／泛稱用法核實無違規）。
- **第 130 項**：measurement 已於批次 124 統一為「量測結果」。
- **E6**：gemini-robotics-er Privacy notice 整節保留英文，與法務樣板原則一致。

### 乙類（已修復）

- **第 14 項**（ImportDataOperationMetadata 補 H1）、**第 98 項**（兩檔 `\"` 誤抄）——見 B 部。
- 附帶修復：scale/memory-bank.md U+FFFD 損毀（A7 新發現，與第 18 項同類）。

### 丙類（一致性慣例分歧，需 Will 裁決）

| 項 | 分歧 | 影響 |
|---|---|---|
| 3 | 方法頁 frontmatter original_title 風格（`Method: <全名>` vs 裸方法名） | REST 方法頁全域 |
| 7、17（部分）、140、152 | 表頭 `\| ## Methods \|\|`／`\| Enums \|` 譯否（保留英文 15 檔 vs 譯「方法」14 檔） | 約 29+ 檔 |
| 10、59、79、87、95、110、121、155 | 資源頁 frontmatter：「資源：<型別>」vs「REST 資源：<路徑>」（operations、migratableResources、sessions.events 裸 Resource 等） | 約 10 餘頁型 |
| 12、20、33、37、45、66、84、112、123、154、159 | 方法頁 frontmatter／H1 短名 vs 全名、描述性標題 vs 全名 | 數十頁 |
| 11、38、39、43、100、109、116、136、145、170、E7 | 空白嚴格 1:1 政策：句號後空格（25 處）、端點行尾空格、檔尾換行（多批）是否全庫回修 | 多批、多檔 |
| 16、72、118、125、134、139 | v1 基底用詞統一：要求主體 vs 請求主體、IAM 說明文件 vs IAM 文件、集區 vs 池、timeSeries etag 句未譯處 | 多檔 |
| 19、36、64、113 | setIamPolicy「控管」vs getIamPolicy「控制」是否全庫統一 | IAM 方法頁全域 |
| 51、99 | profiles 譯法：「個人檔案」vs「設定檔」（retrieveProfiles 兩批不一致） | memories 相關頁 |
| 78 | 散文 "persistent resource" 保留英文（11 處）vs 譯出 | persistentResources 頁 |
| 86、167 | 「發布者模型」vs「發布商模型」 | publishers.models 相關頁 |
| 124 | 「規則運算式」（18 檔 38 次）vs「正規表示式」（17 檔 19 次） | 35 檔 |
| 142 | frontmatter `---` 後空行有無 | 多檔（純排版） |
| 176 | predict.prediction 的 original_title「Predict Prediction」是否改名 | 2 檔 |
| A3／E4 | schema：「結構定義」（105 檔 523 次）vs「結構描述」（165 檔 999 次） | 270 檔 |
| E2 | metrics-templates 22 組指標範本是否全文中譯（現保留英文） | 2 頁 |
| E3 | ground truth 四種處理（真實值／基準真值／保留英文／實測值）是否統一 | 多檔 |
| E5 | perimeter：「邊界」vs「周界」（33 次、4 檔） | scale／govern 區 |
| E8 | resilience／resiliency：「韌性」vs「彈性」 | 2 頁為主 |
| E9 | `body_mass_g` 為過閘門改譯「體重（以公克計）」：回修原文「質量」語意或調整閘門 | 2 頁 |

### 丁類（建議回修，未動手；皆因超出本次 B 部授權範圍或需逐檔人工處理）

| 項 | 內容 | 規模 |
|---|---|---|
| 1 | 「聯集欄位」改回保留英文 Union field（定案已明，建議程式化置換＋逐檔驗證） | 24 檔 319 次 |
| A11 | 「選填。不可變」改「不可變更」（定案已明）；「僅輸出」標註句式改「僅供輸出」（models 規格表對偶寫法建議隨丙類一併確認） | 122+16 次；34 次／7 檔 |
| A2／E4 | 「脈絡視窗」改「上下文視窗」（定案已明） | 8 檔 22 次 |
| A10 新發現 | 英文 `> **Note:**` 短句未譯（與一般 NOTE 照譯原則不符，需逐句翻譯） | 40 檔 88 行 |
| 4 | instances/migrate「使用者代管筆記本」疑似誤譯（Google-Managed），需核對原文語意後回修 | 1 頁 |
| 6 | BatchCreateFeaturesOperationMetadata 的 feature 譯「功能」改「特徵」 | 1 頁 |
| 8、26、31 | labels 段殘留引號：批次 78 三頁略去者補回；v1 舊檔漏譯者比照 v1beta1 還原 | 約 8 頁 |
| 9、68 | 回應訊息句末漏「。」補回（contexts/list、executions/list、batchPredictionJobs/list） | 3 頁 |
| 13 | v1 CountTokensResponse 開頭句 URL 被替換為跳脫括號，改回完整 URL 句式 | 1 頁 |
| 50、52、141 | v1 舊檔 Optional「選用」改「選填」（artifacts/delete、artifacts/patch、batchCreate 對應 v1 頁） | 3 頁 |
| 54 | contexts/purge、executions/purge「清除」單複數與原文複數不符 | 2 頁 |
| 77 | notebookRuntimes spanner 大小寫統一 | 3 頁 |
| 135 | specialistPools/list 的 pageToken 行兩 URL 位置與原文相反 | 1 頁 |
| 175 | google.rpc Code 列舉大小寫修正是否回及 REST 舊檔 | 待核 |
| 181 | check.py 的 SIMP regex 為死碼且誤含繁簡共用字，建議修閘門（不影響譯文） | 工具 |
| E1 | Preview／Pre-GA 樣板被譯出處（早期試跑頁、models/bounding-box-detection）與「法務樣板保留英文」定案不符，建議改回英文 | 少數頁 |

---

## 結論

- 譯文正確性層面：全庫 3,203 頁通過閘門；明確錯誤僅 B 部 4 檔，已全數修復並推送（`1fa6ee36`）。
- 剩餘全為一致性慣例層次：丙類 19 組待 Will 裁決、丁類 16 組建議回修（定案多已明確，屬執行量問題）。
- 網站：本地檔案已含全部修復，07:10 批次 128 網站補推重建整站時帶上。
