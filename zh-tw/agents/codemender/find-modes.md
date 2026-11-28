---
title: "尋找模式"
original_title: "Find Modes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/find-modes"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is subject to the "Pre-GA Offerings Terms" in the
> General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features are available "as is" and might have limited
> support. For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> Pre-GA products are in various stages of internal testing and review. As such,
> customers should closely supervise the use of CodeMender, and not use CodeMender
> in situations where serious errors cannot be corrected. This product is made
> available to Customers solely for limited testing and evaluation, and may not be
> used for commercial or production purposes.
>
>
> You may only use CodeMender to analyze (i) source code that you own or are authorized to use or (ii) open source code distributed under an OSI-approved license. You must use this offering solely for legitimate security defense purposes (and not for unauthorized testing, exploitation, or cyberattacks) in compliance with the
> [Google Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)
> and the [Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy). When using CodeMender built with a
> Google Cyber Model or Google Frontier Cyber Model, or a Google Frontier Model,
> your access to and use of those models is also governed by Sections 31 and 34 of
> the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> respectively.
>
>
> When disabling human confirmation of write and tool execution actions (as
> described in the
> [configuration file parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configuration-file)), Customer is responsible for such
> modification under Section 20(j) ("Modifying, Disregarding, or Disabling Safety
> Filters") of the Service Specific Terms. The customer agrees not to
> automatically bypass or circumvent other responses requiring human
> confirmation.

<br />

CodeMender 透過 `cm find` 指令提供三種不同的掃描模式。
每種模式都是為軟體開發生命週期的特定階段而設計，並在速度、範圍與深度之間取得平衡。

## 比較尋找模式

下表比較三種 `cm find` 掃描模式：

| 模式 | 指令 | 目標範圍 | 典型執行時間 | 最適合 |
|---|---|---|---|---|
| 深度掃描（預設） | `cm find PATH` | 指定的目錄或存放庫 | 執行時間較長 | 全方位安全性稽核、發布準備、合規認證（SOC 2、ISO） |
| 差異掃描 | `cm find PATH --diff[=REF]` | 已修改檔案加上相依檔案（例如呼叫端與被呼叫端） | 執行時間快速 | 提取要求 CI/CD 管線（GitHub Actions、Cloud Build）、預先提交 hook |
| 快速掃描 | `cm find PATH --quick` | 指定的目錄 | 執行時間適中 | 本機開發人員探索、快速檢查、探索性審查 |

## 深度掃描（預設）

深度掃描是您執行 `cm find` 且未提供
其他掃描旗標時的預設模式（同時也支援 `--deep` 旗標以保持向後相容）。這是一種詳盡的掃描模式，專為全方位
安全性稽核而設計。它會使用平行工作程序（以
`--deep-workers` 設定，預設為 `8`，支援 `1` 到 `16` 的範圍），同時稽核目標目錄或
存放庫中的原始檔案。當它
發現候選發現結果時，會根據
周圍的程式碼情境驗證並佐證這些結果，在報告結果前先過濾掉誤判。

下列範例示範如何跨存放庫執行深度掃描：

```bash
# Run an exhaustive deep scan across the repository (default mode)
cm find .

# Tune concurrency and use the cyber-specialized security model
cm find . --deep-workers=8 --model=gemini-3.8-flash-cyber
```

### 優勢

深度掃描無需任何設定即可執行，並能
在大型企業程式碼集中全方位探索弱點。它
執行的檔案遍歷範圍比單一工作階段掃描更廣，並使用自動驗證來過濾
掉候選誤判。它也與平台無關，可跨所有
Gemini 支援的語言運作，無需特定語言的編譯器、
建置設定或文法檔案。最後，它透過
聚焦分析正式環境程式碼，並盡量減少非正式環境檔案的運算與 token
消耗，來最佳化資源使用。

### 取捨與限制

請勿將深度掃描用作封鎖提取要求的同步檢查。深度
掃描會執行徹底的逐檔分析。因此，它們需要
比快速掃描或差異掃描更長的執行時間與更高的 token 花費。

### 使用時機

在下列情境中使用深度掃描：

- 依每晚或每週排程，對所有正式環境存放庫執行排程安全性稽核。
- 在主要版本發布或正式環境部署前，執行完整的發布前安全性稽核。
- 為 SOC 2、ISO 27001、FedRAMP 或 PCI-DSS 合規與認證審查產生稽核證據。
- 將新的程式碼集導入 CodeMender 時，建立初始安全性基準。

## 差異掃描

差異掃描會為提取要求工作流程與 CI/CD
管線執行 Git 差異分析，檢查已修改與新增的檔案，聚焦於變更的確切行
範圍（diff hunks）。除了檢查變更的行之外，它
還會執行影響分析，探索存放庫中未更動但
呼叫、匯入或相依於已修改函式與符號的檔案。這有助於驗證
在一個檔案中變更合約或函式簽章的修改，不會
在相依檔案中引入弱點。

在掃描期間，CodeMender 會自動隔離未更動程式碼中
既有的弱點，讓舊有問題不會導致掃描失敗或封鎖
提取要求。接著，它會根據您的 `--fail-on` 政策評估發現結果，並
以表格、JSON、SARIF v2.1.0 或 CSV 格式輸出結果。

下列範例示範如何針對工作副本
變更、已加入暫存區的變更或目標分支執行差異掃描：

```bash
# Scan working copy changes versus HEAD
cm find . --diff

# Scan staged changes only (pre-commit)
cm find . --diff --staged

# Scan a pull request branch against the main branch in CI/CD
cm find . --diff=origin/main --format=sarif --output=results.sarif \
    --fail-on=CRITICAL,HIGH
```

如需端對端管線設定，請參閱[與
CI/CD 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd)。

### 優勢

差異掃描快速且具確定性，通常在 2 分鐘內完成，讓
CI/CD 管線執行時間保持簡短。不同於只檢查
變更行的差異掃描器，`--diff` 會檢查呼叫端與被呼叫端的關係，以捕捉
跨檔案的安全性迴歸與合約違反。由於它會抑制
未更動程式碼中的發現結果，掃描只會因變更引入或影響的問題封鎖提取要求，避免雜訊報告與不必要的
建置失敗。差異掃描也會發出 SARIF v2.1.0，可直接整合到
GitHub Code Scanning 註解與 Cloud Build 資訊主頁中。

### 取捨與限制

差異掃描只分析提取要求受影響區域內的程式碼，
不會找出存放庫未更動部分中既有的弱點。
它也需要可存取目標基準參照的 Git 存放庫。

### 使用時機

在下列情境中使用差異掃描：

- 在 CI/CD 管線（例如 GitHub Actions、Cloud Build、GitLab CI 或 Jenkins）中，對每個提取要求執行自動檢查。
- 在將程式碼推送到遠端存放庫前，在預先提交或預先推送 hook 中驗證本機變更是否乾淨。
- 驗證發布分支之間的合併不會引入迴歸。

## 快速掃描

快速掃描（`cm find --quick`）會對
指定的目標目錄執行單一工作階段的自主掃描，而不是預設的並行逐檔深度掃描。
在掃描期間，CodeMender 會探索原始檔案，根據
弱點模式排定優先順序，執行初步安全性分析，並報告
依嚴重程度與類型分組的潛在弱點。

下列範例示範如何對目標
目錄執行快速掃描：

```bash
# Run a single-session quick scan on a directory using the default model
cm find ./src --quick

# Run a quick scan with a specific Gemini model
cm find ./src --quick --model gemini-3.8-flash
```

### 優勢

快速掃描以適中的執行時間在速度與涵蓋範圍之間取得平衡，並使用比
完整深度掃描更少的 token 與運算資源，因此在日常開發中進行快速
探索性檢查時具有成本效益。

### 取捨與限制

快速掃描在大型程式碼集上的召回率較低，且可能無法探索大型、多套件企業存放庫中的每個
檔案，因為它在
單一工作階段情境中運作。它也主要聚焦於個別檔案內的本機模式，這會限制跨套件分析，並可能漏掉
橫跨遠距離套件的弱點。

### 使用時機

在下列情境中使用快速掃描：

- 在您的本機電腦上執行快速掃描，在本機開發期間取得快速回饋。
- 檢查新複製的存放庫或小型專案，快速初步評估其安全性狀態。
- 在進行快速探索性檢查時，檢查特定的子目錄或模組。

## 選擇尋找模式

使用下列參考表，為您的
工作流程選擇合適的掃描模式：

| 工作流程或環境 | 用途與目標 | 建議模式 | 範例指令 |
|---|---|---|---|
| 本機終端機 | 對特定模組進行快速探索或信心檢查 | 快速掃描 | `cm find ./src --quick` |
| 本機終端機 | 推送前對已加入暫存區的變更進行預先提交檢查 | 差異掃描 | `cm find . --diff --staged` |
| CI/CD 管線 | 對變更程式碼與呼叫端進行自動提取要求把關 | 差異掃描 | `cm find . --diff=origin/main --fail-on=CRITICAL,HIGH` |
| 排程管線或稽核 | 每晚稽核、發布前把關、SOC 2 合規 | 深度掃描 | `cm find . --deep-workers=8` |

## 各模式的指令旗標參考

下表說明每種掃描
模式支援的指令列旗標。

### 通用旗標（所有模式）

下列旗標適用於所有 `cm find` 掃描模式：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `-c, --context TEXT` | `""` | 引導掃描代理程式的其他情境，例如架構說明。 |
| `--model MODEL_NAME` | `gemini-3.8-flash` | 要使用的 Gemini 模型（`gemini-3.8-flash`、`gemini-3.8-flash-cyber`）。 |
| `-y, --yes` | `false` | 略過互動式確認提示與自動更新檢查。當 OS 層級沙箱以預設網路隔離（`permissive-closed`）啟用時，`cm find` 會以唯讀方式掛載工作區，並自動略過指令確認提示。 |
| `--sandbox` | `true` | 在 OS 層級沙箱內執行指令（例如，使用 `--sandbox=false` 停用）。在 `cm find` 中，沙箱會以唯讀方式掛載工作區。 |
| `--allow-all-paths` | `false` | 停用工作區路徑邊界檢查（可與 `--sandbox=false` 搭配使用，以存取未掛載到沙箱內的主機路徑）。 |
| `--allow-all-commands` | `false` | 停用本次執行的 `command_policy.yaml` 封鎖清單強制執行。 |
| `--include-hidden` | `false` | 在檔案探索期間包含隱藏目錄與檔案（以 `.` 開頭者）。 |
| `--duration DURATION`（或 `--timeout DURATION`） | `0s`（無限制） | 掃描的最長實際執行時間（例如 `15m` 或 `1h`）。您也可以設定 `CM_DURATION` 環境變數，或 `config.yaml` 中的 `execution.duration`。如果掃描在預算上限停止，`cm find` 會儲存目前為止發現的所有發現結果；如果 `--diff` 掃描符合 `--fail-on`，則以狀態 `1` 結束，否則以狀態 `50` 結束。 |

### 深度掃描旗標

下列旗標用於設定預設的 `cm find`（或 `cm find --deep`）掃描：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `--deep` | `true` | 執行詳盡的逐檔深度掃描（未傳入模式旗標時的預設模式）。不能與 `--diff` 或 `--quick` 搭配使用。 |
| `--deep-workers COUNT` | `8` | 逐檔深度掃描的並行工作程序數量（1 到 16）。 |
| `--enable-bash` | `false` | 在逐檔 `--deep` 工作程序中啟用殼層指令執行（`run_command`）（或設定 `CMOC_FIND_ENABLE_BASH=true`）。快速掃描（`--quick`）與差異掃描（`--diff`）預設會啟用 `run_command`。 |

### 差異掃描旗標

下列旗標用於設定 `cm find --diff` 掃描：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `--diff[=REF]` | 關閉 | 針對目標參照（例如 `origin/main` 或 `HEAD~1`）啟用差異模式。未提供 `REF` 時，會與 `HEAD` 比較。不能與 `--deep` 或 `--quick` 搭配使用。 |
| `--staged` | 關閉 | 將差異範圍限定為已加入暫存區的索引（`git diff --cached`）。需要 `--diff`。 |
| `--diff-workers COUNT` | `4` | 提取要求稽核工作的並行工作程序數量（1 到 16）。 |
| `--diff-max-neighbors COUNT` | `10` | 要檢查的相依呼叫端或被呼叫端檔案數量上限。 |
| `--fail-on SEVERITIES` | `CRITICAL,HIGH` | 以逗號分隔的嚴重程度，會導致 `cm find` 以代碼 1 結束。 |
| `--fail-on-truncation` | 關閉 | 如果鄰近檔案探索超過上限，則以代碼 1 結束。 |
| `--format FORMAT` | `table` | 輸出格式：`table`、`json`、`sarif` 或 `csv`。當掃描在其 `--duration` 或停滯偵測上限停止時，`json` 輸出會將結果包在 `{"incomplete": true, "limit_reason": "duration", "unanalyzed_files": [...], "findings": [...]}` 中（其中 `limit_reason` 為 `"duration"` 或 `"stalled"`，且當仍有檔案未分析時，`--deep` 與 `--diff` 掃描會包含 `unanalyzed_files`），而 `sarif` 輸出會將 `runs[0].invocations[0].executionSuccessful` 設為 `false`，並附上 `CMOC-INCOMPLETE-SCAN` 警告與 `properties.unanalyzedFiles`。 |
| `--output FILE` | 標準輸出 | 將報告寫入檔案，而不是標準輸出。 |

### 快速掃描旗標

下列旗標用於設定 `cm find --quick` 掃描：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `--quick` | `false` | 執行單一工作階段快速掃描，而不是預設的並行逐檔深度掃描。不能與 `--deep` 或 `--diff` 搭配使用。 |
