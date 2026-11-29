---
title: "套件 google.type"
original_title: "Package google.type"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.type"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 套件 google.type

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.type#google.type.Expr` （訊息）

## Expr

代表以通用運算式語言 (CEL) 語法編寫的文字運算式。CEL 是一種類似 C 語言的運算式語言。CEL 的語法與語意記錄於 <https://github.com/google/cel-spec>。

範例（比較）：

    title: "Summary size limit"
    description: "Determines if a summary is less than 100 chars"
    expression: "document.summary.size() < 100"

範例（相等）：

    title: "Requestor is owner"
    description: "Determines if requestor is the document owner"
    expression: "document.owner == request.auth.claims.email"

範例（邏輯）：

    title: "Public documents"
    description: "Determine whether the document should be publicly visible"
    expression: "document.type != 'private' && document.type != 'internal'"

範例（資料操作）：

    title: "Notification string"
    description: "Create a notification string with a timestamp."
    expression: "'New message received at ' + string(document.create_time)"

運算式中可參照的確切變數與函式，由評估該運算式的服務決定。詳情請參閱服務文件。

| Fields ||
|---|---|
| `expression` | `string` 以通用運算式語言語法表示的運算式文字形式。 |
| `title` | `string` 選填。運算式的標題，即描述其用途的簡短字串。例如，可用於允許輸入運算式的 UI。 |
| `description` | `string` 選填。運算式的說明。這是描述運算式的較長文字，例如在 UI 中將滑鼠游標懸停於其上時顯示。 |
| `location` | `string` 選填。指出運算式位置的字串，用於錯誤報告，例如檔案名稱及其在檔案中的位置。 |
