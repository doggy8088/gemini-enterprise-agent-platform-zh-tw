---
title: "管理工作階段"
original_title: "Manage Sessions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/manage-sessions"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

CodeMender 會將每一次掃描、驗證與修復嘗試都追蹤為有狀態的工作階段，並以本機 SQLite 資料庫（`state.db`）作為後盾。您可以檢查進行中的工作階段、繼續已暫停的工作，並匯出詳細的發現結果報告。

## 工作階段管理

CodeMender CLI 在本機維護有狀態的執行工作階段，讓您可以追蹤進行中的工作、繼續中斷的工作流程，並匯出安全性報告。

### 列出進行中與過去的工作階段

執行下列指令，列出所有工作階段、其狀態（`RUNNING`、`WAITING_FOR_TOOL`、`COMPLETED`、`FAILED`、`CANCELLED`、`BUDGET_EXCEEDED`）與目標路徑：

```bash
cm session list
```

### 繼續中斷的工作階段

如果工作階段因網路中斷或步驟失敗而暫停，可以從最新的檢查點階段繼續：

```bash
cm session resume SESSION_ID
```

您可以將 `--yes`（`-y`）、`--duration`（`--timeout`）、`--sandbox`、`--allow-all-paths`、`--allow-all-commands` 與 `--bypass-warning` 傳入 `cm session resume`，控制繼續執行時的確認提示、執行時間上限、沙箱與政策邊界。以 `COMPLETED`、`FAILED`、`CANCELLED` 或 `BUDGET_EXCEEDED` 結束的工作階段屬於終態，無法繼續。

### 取消執行中的工作階段

如要終止進行中的工作階段並停止後端代理程式的運算執行：

```bash
cm session cancel SESSION_ID
```

## 查看報告與匯出修補程式

使用 `cm report` 顯示工作階段的發現結果、驗證狀態與修補程式詳細資訊。

### 輸出格式

### 終端機表格（預設）

發現結果的摘要清單。

```bash
cm report
```

### HTML 報告

產生格式化的 HTML 報告。使用 `--open`（或 `-o`）可在預設瀏覽器中自動開啟。

```bash
cm report --format html --open
```

### Markdown

產生 GitHub 風格的 Markdown 報告。

```bash
cm report --format md
```

### JSON

將所有工作階段發現結果的詳細資訊匯出為原始 JSON。

```bash
cm report --format json
```

### SARIF

以標準 SARIF 格式（v2.1.0）匯出發現結果，以便與其他安全性工具整合。

```bash
cm report --format sarif
```

### CSV

將發現結果匯出為逗號分隔值（CSV），供試算表使用。為了防止試算表將儲存格當作公式執行，以 `=`、`+`、`-` 或 `@` 開頭的儲存格會加上單引號前綴。

```bash
cm report --format csv
```

### 篩選與排序旗標

- **顯示建議的程式碼修補程式（`--patches`）**：在報告中納入所產生修復程式的完整統一差異（unified diff）。 `bash
  cm report --patches`
- **依嚴重程度篩選（`--severity`）**：查看符合某個等級（`CRITICAL`、`HIGH`、`MEDIUM`、`LOW`）的發現結果。 `bash
  cm report --severity HIGH`
- **依狀態篩選（`--status`）**：查看符合某個狀態（`OPEN`、`FIXED`、`DISMISSED`、`REOPENED`）的發現結果。 `bash
  cm report --status OPEN`
- **依工作階段篩選（`--session`）**：查看來自特定工作階段 ID 前綴的發現結果。

  ```bash
  cm report --session SESSION_ID_PREFIX
  ```
- **顯示代理程式產出物（`--artifacts`）**：納入代理程式產生的執行產出物路徑（例如記錄檔、攻擊程式指令碼）。 `bash
  cm report --artifacts`
- **排序發現結果（`--sort`）**：依 `severity`（預設）或 `time` 排序結果。 `bash
  cm report --sort time`
- **依發現結果 ID 篩選**：將特定發現結果 ID（或前綴）作為位置引數傳入，查看單一發現結果的詳細資訊。

  ```bash
  cm report FINDING_ID_PREFIX
  ```

### 弱點發現結果狀態

CodeMender 會在下列弱點狀態之間追蹤發現結果：

- **`OPEN`**
  - **意義：** 弱點已在掃描期間成功偵測到（或從第三方工具匯入），但尚未驗證、修補或標示為非作用中。
  - **處理方式：** 這是任何新發現安全性缺陷的初始狀態。處於 `OPEN` 狀態的弱點會主動排入佇列，等待驗證（`cm verify`）或修補（`cm fix`）。
- **`FIXED`**
  - **意義：** CodeMender 已為弱點產生修補程式、將差異套用到您的本機程式碼集，並成功編譯與執行驗證測試，證明攻擊已無法再成功。
  - **處理方式：** 一旦確認修補程式能解決問題且不破壞既有的程式碼邏輯，CodeMender 就會將發現結果轉換為 `FIXED`。它會維持此狀態，除非未來的掃描偵測到迴歸問題。
- **`DISMISSED`**
  - **意義：** 弱點被指定為非作用中，原因可能是它被判定為誤報或已修復，或發現結果的可信度不足以確認可被利用（包括對照您在導入時提供的專案威脅模型）。
  - **處理方式：** 將項目標示為 `DISMISSED` 會靜音未來的警示，並以 `cm
    report --status OPEN` 將該發現結果排除在作用中的 CLI 輸出之外。對已忽略的發現結果重新執行 `cm verify`，會重新檢查或還原已忽略的項目。
- **`REOPENED`**
  - **意義：** 先前標示為 `FIXED` 或 `DISMISSED` 的弱點，在後續的程式碼集掃描中再次被偵測到。
  - **處理方式：** 此狀態表示發生迴歸（例如不當的 git 合併還原了修補程式）或緩解策略失敗。它會標示此問題需要立即重新評估，並要求開發人員檢視修補流程。

### 弱點嚴重程度等級

CodeMender 將發現結果分類為下列嚴重程度等級：

- **`CRITICAL`**
  - **意義：** 弱點對您的應用程式或基礎架構構成立即且嚴重的風險，可能導致整個系統遭入侵。
  - **為何歸類為 Critical：** 它符合高衝擊影響門檻（例如遠端程式碼執行或根層級寫入），可從不受信任的邊界直接觸及且無須前置條件，並有高可信度的汙染流（taint-flow）分析或在 CodeMender 沙箱內執行的經驗證概念驗證（PoC）作為佐證。
- **`HIGH`**
  - **意義：** 弱點代表嚴重的安全性缺陷，可能導致未經授權的系統控制、權限提升或大量資料外洩，但需要特定條件才能執行。
  - **為何歸類為 High：** 雖然利用的影響很高（例如任意資料庫讀取或管理功能劫持），但可利用性略受限制。它可能要求攻擊者具備標準使用者驗證、依賴特定的系統設定，或需要高度精確的一連串動作。
- **`MEDIUM`**
  - **意義：** 弱點構成中等風險，通常會外洩受限資料或造成局部中斷，但對主機系統的風險較低。
  - **為何歸類為 Medium：** 攻擊受到可觸及性或複雜度的高度限制。它通常需要使用者的主動互動（例如點選惡意連結）、深層權限，或需要複雜條件才能繞過防禦層，且最終受影響的範圍有限。
- **`LOW`**
  - **意義：** 發現結果代表輕微的安全性風險，或整體缺乏縱深防禦的衛生問題，本身不構成立即威脅。
  - **為何歸類為 Low：** 它的可利用性極低或影響極小。攻擊者通常利用此類發現結果進行偵察或設定指紋辨識，而非直接入侵，且無法用它執行任意程式碼或外洩敏感的應用程式資料。

## 追蹤 token 使用量

CodeMender 會將每次呼叫的工作階段記錄寫入本機的
`~/.codemender/logs/sessions/`。使用 `cm stats` 即可在不呼叫後端的情況下，檢查各指令或單一工作階段的離線 token 使用量、快取命中率、輪詢次數與執行時間。

- **彙總近期活動（`--since`）**：查看近期時間範圍（預設 `168h`，即 7 天）內依指令類型分組的 token 使用量。 `bash
  cm stats
  cm stats --since 24h`
- **檢查特定工作階段（`--session`）**：查看某個工作階段 ID 或唯一工作階段 ID 前綴的逐輪 token 使用量，包括多工作者（multi-worker）的 `cm find --deep` 與 `cm find --diff` 執行。

  ```bash
  cm stats --session SESSION_ID_PREFIX
  ```
- **匯出 JSON（`--json` 與 `--jsonl`）**：使用 `--json` 輸出縮排 JSON，或使用 `--jsonl` 輸出單行 JSON，供結構化記錄擷取使用。JSON 輸出包含 `model`（出現多個模型時為 `models`）與 `team_id`（彙總多個團隊時為 `team_ids`）。

  ```bash
  cm stats --json
  cm stats --jsonl
  cm stats --session SESSION_ID_PREFIX --jsonl
  ```
- **依團隊歸屬使用量（`--team-id` 或 `CM_TEAM_ID`）**：執行掃描或修復時，使用 `--team-id` 旗標、`CM_TEAM_ID` 環境變數，或 `~/.codemender/config.yaml` 中的 `team_id`，設定團隊識別碼（1 至 63 個字元，符合 `[A-Za-z0-9._-]`）。未設定團隊即執行的工作階段，在 `cm stats` JSON 輸出中不會歸屬任何團隊；當查詢的時間範圍內沒有工作階段紀錄時，`--team-id`、`CM_TEAM_ID` 或 `config.yaml` 會提供最上層的 `team_id` 標籤。

  ```bash
  CM_TEAM_ID=TEAM_ID cm find .
  cm stats --jsonl
  ```

對於本機記錄檔不會保留的 Cloud Run 工作與 Cloud Build 步驟，請參閱[將 token 遙測資料匯出至 Cloud Logging](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#export-telemetry)。

## 收集支援所需的診斷資料

如果您就 CodeMender 的問題聯絡支援團隊，請執行
`cm support-bundle`，將支援團隊需要的診斷資料收集成單一 `.tar.gz` 封存檔。此指令會讀取本機檔案，並檢查您的憑證、設定與 CodeMender 連線。它不會上傳任何內容：您自行檢視封存檔，並將它附加到您的支援案件中。

如要收集特定工作階段的資料，請傳入它們的 ID 或 ID 前綴。如要尋找工作階段 ID，請執行 `cm session list`。您可以重複使用 `--session`：

```bash
cm support-bundle --session SESSION_ID
```

未使用 `--session` 時，此指令會收集過去 72 小時的活動。如要變更時間範圍，請使用 `--since`：

```bash
cm support-bundle --since 24h
```

此指令會將 `cm-support-bundle-TIMESTAMP.tar.gz` 寫入目前目錄並印出其路徑。如要指定路徑，請使用 `--output`（或 `-o`）。

### 封存檔內容

根據預設，封存檔會排除原始碼、差異，以及工具的輸入與輸出。它包含下列內容：

- CLI 版本、作業系統，以及收集項目的清單。
- `CM_*` 環境變數，以及專案與 Proxy 設定。
- 憑證、設定與連線檢查的結果。
- 您的設定檔與指令政策。
- 每個所選工作階段的狀態、模型與目標。
- 逐輪的時間、token 使用量，以及工具呼叫的名稱與持續時間。

工作階段資料仍可能包含檔案與目錄路徑、每個 `cm` 指令的引數、發現結果標題，以及工具錯誤訊息。

如果支援團隊要求更詳細的資訊，請加上 `--include-content`。這也會收集發現結果、產生的修補程式，以及 CLI 偵錯記錄（其中記錄了每次工具呼叫的引數）。這些檔案可能包含您存放庫中的原始碼，因此分享前請先檢視封存檔。

```bash
cm support-bundle --session SESSION_ID --include-content
```

在這兩種模式下，此指令都會遮蔽存取 token、API 金鑰、私密金鑰、授權標頭與密碼欄位。

如要略過憑證、設定與連線檢查（例如在沒有網路存取的情況下執行此指令），請使用 `--skip-health`。

## 工作區維護

如要重設本機狀態追蹤檔案並清除暫存的執行快取，請執行：

```bash
cm clean
```
