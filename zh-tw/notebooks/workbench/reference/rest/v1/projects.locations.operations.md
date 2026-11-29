---
title: "操作"
original_title: "Operation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations"
lastmod: "2026-10-05T21:32:20+00:00"
---

## 資源：Operation

此資源代表長時間執行的操作，也就是網路 API 呼叫的結果。

| JSON representation |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "response": { "@type": string, field1: ..., ... } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初回傳此名稱的同一服務內具有唯一性。如果使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與此操作相關的服務專屬中繼資料。通常包含進度資訊與建立時間等常見中繼資料。某些服務可能不會提供這類中繼資料。任何會回傳長時間執行操作的方法，都應記錄中繼資料型別（若有）。包含任意型別欄位的物件。額外欄位 `"@type"` 包含用來識別型別的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 如果值為 `false`，表示操作仍在進行中。如果為 `true`，表示操作已完成，且可取得 `error` 或 `response`。 |
| 操作結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，則 `error` 與 `response` 皆未設定。如果 `done` == `true`，則 `error` 或 `response` 恰好只能設定其中一個。某些服務可能不會提供結果。以下是互斥欄位清單。在回應中，這些欄位最多只會設定其中一個： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 操作失敗或取消時的錯誤結果。 |
| `response` | `object` 操作的正常成功回應。如果原始方法在成功時不回傳資料（例如 `Delete`），回應會是 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的型別應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，如果原始方法名稱是 `TakeSnapshot()`，推斷出的回應型別為 `TakeSnapshotResponse`。包含任意型別欄位的物件。額外欄位 `"@type"` 包含用來識別型別的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| 互斥欄位結束。 ||

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/cancel` | 開始對長時間執行的操作進行非同步取消。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/delete` | 刪除長時間執行的操作。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/get` | 取得長時間執行操作的最新狀態。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/list` | 列出符合請求中指定篩選條件的操作。 |
