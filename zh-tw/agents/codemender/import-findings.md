---
title: "匯入發現結果"
original_title: "Import Findings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/import-findings"
lastmod: "2026-11-20T00:25:24+00:00"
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
    "file_path": "src/auth/session_manager.py",
    "start_line": 42,
    "end_line": 47,
    "snippet": "cursor.execute(\"SELECT * FROM users WHERE id = \" + user_id)",
    "title": "SQL Injection",
    "message": "Raw user input concatenated in SQL query",
    "severity": "HIGH",
    "vuln_type": "CWE-89"
  }
]
```

每個發現結果包含下列欄位：

- `file_path`（必填）：受影響檔案的路徑。
- `start_line` 與 `end_line`：弱點程式碼的起始行與結束行。一個發現結果可以橫跨多行。若只有單行，您可以設定 `line`，而不使用 `start_line` 與 `end_line`。
- `snippet`：弱點程式碼。如果發現結果既沒有行範圍，也沒有程式碼片段，它會涵蓋整個檔案，且 `cm fix` 會在檔案中搜尋弱點程式碼。
- `title`、`message`、`analysis` 與 `vuln_type`：發現結果的說明。每個發現結果至少需要其中一個欄位。
- `severity`：`CRITICAL`、`HIGH`、`MEDIUM` 或 `LOW`。預設值為 `MEDIUM`。

您也可以匯入 SARIF 2.1.0 報告或 CSV 檔案。CSV 檔案需要
標題列，其中包含 `file_path` 以及至少一個其他欄位，例如
您以 `cm report --format csv` 匯出的檔案。如要查看您的 CLI 版本支援的格式，請執行 `cm report import --help`。

執行匯入指令：

```bash
cm report import --file ./findings.json
```

### 互動式匯入模式

如果您沒有 JSON 檔案，可以在不使用 `--file` 旗標的情況下執行匯入指令，進入終端機中的互動式精靈：

```bash
cm report import
```

依照提示，為每個發現結果輸入路徑、行號、嚴重程度與說明。在任何提示處輸入 `q` 即可完成並儲存。

## 處理已匯入的發現結果

匯入外部發現結果後：

1. 執行 `cm report` 查看已註冊發現結果的清單，並取得其產生的 `<finding-id>` 值。
2. 對已匯入的發現結果執行驗證，以產生概念驗證攻擊程式：

   ```bash
   cm verify FINDING_ID
   ```
3. 為該發現結果產生並驗證安全性修補程式：

   ```bash
   cm fix FINDING_ID
   ```
