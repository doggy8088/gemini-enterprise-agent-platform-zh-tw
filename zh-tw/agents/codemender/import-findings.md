---
title: "匯入發現結果"
original_title: "Import Findings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/import-findings"
lastmod: "2026-12-04T00:47:31+00:00"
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

如果您已在使用第三方靜態分析或弱點掃描工具，可以將發現結果直接匯入 CodeMender，立即進行驗證與修補。

## 匯入安全性報告

CodeMender 會解析外部安全性報告，並將發現結果註冊到其本機資料庫中。

### 匯入 JSON 發現結果檔案

如要從 JSON 檔案匯入發現結果，請使用 `--file`（或 `-f`）旗標。JSON
檔案包含一組發現結果陣列，例如下列內容：

```json
[
  {
    "source_id": "wiz-issue-001",
    "scanner": "Wiz Green Agent",
    "file_path": "src/auth/session_manager.py",
    "start_line": 42,
    "end_line": 47,
    "snippet": "cursor.execute(\"SELECT * FROM users WHERE id = \" + user_id)",
    "title": "SQL Injection",
    "message": "Raw user input concatenated in SQL query",
    "severity": "HIGH",
    "scanner_severity": "HIGH",
    "vuln_type": "CWE-89",
    "labels": ["SAST", "REACHABLE"],
    "triage_status": "OPEN",
    "remediation": [
      "Replace string concatenation with parameterized query bindings."
    ],
    "suppression_guidance": ""
  }
]
```

每個發現結果支援下列欄位：

- `file_path`（必填）：專案目錄內受影響檔案的路徑。
- `start_line` 與 `end_line`：弱點程式碼的起始行與結束行。一個發現結果可以橫跨多行。若只有單行，您可以設定 `line`，而不使用 `start_line` 與 `end_line`。
- `snippet`：弱點程式碼。如果發現結果既沒有行範圍，也沒有程式碼片段，它會涵蓋整個檔案，且 `cm fix` 會在檔案中搜尋弱點程式碼。
- `title`、`message`、`analysis`、`vuln_type` 與 `vuln_id`：發現結果的說明。每個發現結果至少需要其中一個欄位。
- `severity`：`CRITICAL`、`HIGH`、`MEDIUM`、`LOW` 或 `INFO`。預設值為 `MEDIUM`。
- `source_id`（別名：`external_id`、`id`、`rule_id`、`ruleId`）：`cm report import --format json` 會連同產生的 `finding_id` 一併傳回的外部掃描器識別碼。
- `scanner`（別名：`source`）、`scanner_severity`（別名：`external_severity`）、`labels`（別名：`tags`）、`triage_status`（別名：`triage`、`verdict`）、`remediation`（別名：`remediation_guidance`、`remediation_steps`、`recommendation`）與 `suppression_guidance`（別名：`suppression`、`suppression_steps`）：外部掃描器的分類與修補中繼資料。CodeMender 會將這些欄位保留在發現結果的分析中，並轉送給 `cm fix`，讓修補代理程式看到掃描器嚴重程度、標籤、修補步驟與抑制指引。

您也可以匯入 SARIF 2.1.0 報告或 CSV 檔案。對於 SARIF 檔案，CodeMender 會讀取 `result.properties`（`id`、`external_id`、`source_id`、`severity`、`labels`、`tags`、`triage_status`、`remediation`、`suppression_guidance`）、`result.guid`、`result.ruleId`、`result.suppressions`、`run.tool.driver.name`，以及相符的 `rules[].help` 中繼資料。CSV 檔案需要標題列，其中包含 `file_path` 以及至少一個其他欄位，例如您以 `cm report --format csv` 匯出的檔案。如要查看您的 CLI 版本支援的格式，請執行 `cm report import --help`。

執行匯入指令：

```bash
cm report import --file ./findings.json
```

### 為 CI/CD 關聯輸出 JSON 對應

在自動化管線中，傳遞 `--format json` 來列印結構化對應，將每個輸入發現結果以 0 為起始的 `input_index` 與外部 `source_id` 對應至其已保存的 CodeMender `finding_id`：

```bash
cm report import --file ./findings.json --project-dir . --format json
```

使用 `--format json` 時，警告與略過發現結果的通知會輸出至標準錯誤，因此標準輸出只包含 JSON 承載：

```json
{
  "session_id": "import_1732995000",
  "imported_count": 1,
  "findings": [
    {
      "input_index": 0,
      "source_id": "wiz-issue-001",
      "file_path": "src/auth/session_manager.py",
      "line": 42,
      "start_line": 42,
      "end_line": 47,
      "severity": "HIGH",
      "title": "SQL Injection",
      "finding_id": "d4a8e2bc-1234-4567-89ab-cdef01234567",
      "status": "OPEN"
    }
  ]
}
```

如果發現結果已存在於本機資料庫中，`finding_id` 會傳回現有的去重後 ID，`status` 則反映其儲存狀態。您可以將輸出直接透過管道傳給 `jq` 與 `cm fix`：

```bash
FINDING_ID=$(cm report import -f ./findings.json --format json \
    | jq -r '.findings[0].finding_id')
cm fix "$FINDING_ID" --yes
```

如需完整的 GitHub Actions 工作流程（匯入 Wiz Green Agent 發現結果、轉送完整分類上下文、以存放區測試驗證修補程式，並尊重不修補的抑制結果），請參閱[使用 GitHub Actions 修補 Wiz 發現結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#wiz-github-actions)。

### 互動式匯入模式

如果您沒有 JSON 檔案，可以在不使用 `--file` 旗標的情況下執行匯入指令，進入終端機中的互動式精靈：

```bash
cm report import
```

依照提示，為每個發現結果輸入路徑、行號、嚴重程度與說明。在任何提示處輸入 `q` 即可完成並儲存。

## 處理已匯入的發現結果

匯入外部發現結果後：

1. 使用 `cm report import --format json` 傳回的 `finding_id` 值，或執行 `cm report` 列出已註冊的發現結果並取得其 `<finding-id>` 值。
2. 選用：對已匯入的發現結果執行驗證，以產生概念驗證攻擊程式：

   ```bash
   cm verify FINDING_ID
   ```
3. 為該發現結果產生並驗證安全性修補程式：

   ```bash
   cm fix FINDING_ID
   ```
