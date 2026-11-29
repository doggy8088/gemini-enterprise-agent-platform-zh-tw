---
title: "作業"
original_title: "Operation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations"
lastmod: "2026-10-05T21:20:28+00:00"
---

## 資源：Operation

此資源代表長時間執行的作業，也就是網路 API 呼叫的結果。

| JSON representation |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "response": { "@type": string, field1: ..., ... } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `name` | `string` 由伺服器指派的名稱，僅在最初傳回它的同一個服務內唯一。若您使用預設的 HTTP 對應，`name` 應是以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與作業相關聯的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。有些服務可能不提供這類中繼資料。任何傳回長時間執行作業的方法，都應記錄其所使用的中繼資料類型（如有）。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 其中之一可供使用。 |
| 作業結果，可以是 `error`，也可以是有效的 `response`。若 `done` == `false`，`error` 與 `response` 都不會設定。若 `done` == `true`，`error` 與 `response` 兩者中恰好會有一個被設定。有些服務可能不提供結果。以下是互斥欄位清單。在回應中，最多只會有一個欄位被設定： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 作業失敗或取消時的錯誤結果。 |
| `response` | `object` 作業正常且成功的回應。若原始方法在成功時不傳回任何資料，例如 `Delete`，回應即為 `google.protobuf.Empty`。若原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，若原始方法名稱是 `TakeSnapshot()`，推斷出的回應類型即為 `TakeSnapshotResponse`。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| 互斥欄位結束。 ||

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/cancel` | 對長時間執行的作業啟動非同步取消。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/delete` | 刪除長時間執行的作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/get` | 取得長時間執行作業的最新狀態。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/list` | 列出符合請求中指定篩選條件的作業。 |
