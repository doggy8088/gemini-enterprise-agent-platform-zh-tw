---
title: "REST 資源：projects.locations.operations"
original_title: "REST Resource: projects.locations.operations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations"
lastmod: "2026-06-09T17:57:25+00:00"
---

# REST 資源：projects.locations.operations

## Resource: Operation

此資源代表長時間執行的作業，也就是網路 API 呼叫的結果。

| JSON representation |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| Fields ||
|---|---|
| `name` | `string` 由伺服器指派的名稱，僅在最初傳回它的同一個服務內具有唯一性。若您使用預設的 HTTP 對應，`name` 應是以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與作業相關聯的服務專屬中繼資料。通常包含進度資訊，以及建立時間等常見中繼資料。某些服務可能不提供這類中繼資料。凡是傳回長時間執行作業的方法，都應說明其中繼資料類型（如有）。包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 其中之一可供使用。 |
| Union field `result`。作業的結果，可以是 `error`，也可以是有效的 `response`。若 `done` == `false`，`error` 與 `response` 都不會設定。若 `done` == `true`，`error` 與 `response` 恰好只有一個會被設定。某些服務可能不提供結果。`result` 只能是下列其中之一： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 作業在失敗或取消時的錯誤結果。 |
| `response` | `object` 作業正常、成功的回應。若原始方法在成功時不傳回資料，例如 `Delete`，回應為 `google.protobuf.Empty`。若原始方法為標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應應為 `XxxResponse` 類型，其中 `Xxx` 為原始方法名稱。例如，若原始方法名稱為 `TakeSnapshot()`，推斷出的回應類型為 `TakeSnapshotResponse`。包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/cancel` | 對長時間執行的作業啟動非同步取消。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/delete` | 刪除長時間執行的作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/get` | 取得長時間執行作業的最新狀態。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/list` | 列出符合請求中指定篩選條件的作業。 |
