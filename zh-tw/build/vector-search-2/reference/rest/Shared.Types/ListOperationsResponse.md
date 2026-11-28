---
title: "ListOperationsResponse"
original_title: "ListOperationsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse"
lastmod: "2026-06-09T17:56:45+00:00"
---

# ListOperationsResponse

`Operations.ListOperations` 的回應訊息。

| JSON representation |
|---|
| ``` { "operations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

| Fields ||
|---|---|
| `operations[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation`)`` 符合請求中指定篩選條件的作業清單。 |
| `nextPageToken` | `string` 標準的 List 下一頁 token。 |
| `unreachable[]` | `string` 未排序的清單。無法連線的資源。當請求設定了 `ListOperationsRequest.return_partial_success` 並跨集合讀取時，此欄位會填入內容。例如，嘗試列出所有支援位置中的所有資源時。 |

## Operation

此資源代表長時間執行作業，也就是網路 API 呼叫的結果。

| JSON representation |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| Fields ||
|---|---|
| `name` | `string` 由伺服器指派的名稱，僅在最初傳回它的同一個服務內唯一。若您使用預設的 HTTP 對應，`name` 應是以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與作業相關聯的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。有些服務可能不提供這類中繼資料。任何傳回長時間執行作業的方法，都應記錄其所使用的中繼資料類型（如有）。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 其中之一可供使用。 |
| Union field `result`. 作業結果，可以是 `error`，也可以是有效的 `response`。若 `done` == `false`，`error` 與 `response` 都不會設定。若 `done` == `true`，`error` 與 `response` 兩者中恰好會有一個被設定。有些服務可能不提供結果。`result` 只能是下列其中之一： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 作業失敗或取消時的錯誤結果。 |
| `response` | `object` 作業正常且成功的回應。若原始方法在成功時不傳回任何資料，例如 `Delete`，回應即為 `google.protobuf.Empty`。若原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，若原始方法名稱是 `TakeSnapshot()`，推斷出的回應類型即為 `TakeSnapshotResponse`。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

## Status

`Status` 類型定義了一套邏輯錯誤模型，適用於不同的程式設計環境，包括 REST API 與 RPC API。它由 [gRPC](https://github.com/grpc) 使用。每個 `Status` 訊息包含三部分資料：錯誤碼、錯誤訊息與錯誤詳細資料。

您可以在 [API Design Guide](https://cloud.google.com/apis/design/errors) 中進一步瞭解此錯誤模型以及如何運用它。

| JSON representation |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| Fields ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 供開發人員閱讀的錯誤訊息，應以英文撰寫。任何供使用者閱讀的錯誤訊息都應本地化，並在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 有一組常用的訊息類型可供使用。一個包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
