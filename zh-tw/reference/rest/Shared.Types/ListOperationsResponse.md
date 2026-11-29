---
title: "ListOperationsResponse"
original_title: "ListOperationsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/list#google.longrunning.Operations.ListOperations` 的回應訊息。
欄位 `operations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`)`` 符合請求中所指定篩選條件的作業清單。
`nextPageToken` `string` 標準 List 下一頁 token。
`unreachable[]` `string` 未排序的清單。無法連線的資源。當請求設定 `ListOperationsRequest.return_partial_success` 並跨集合讀取時會填入此欄位。例如，嘗試列出所有支援位置的全部資源時。

| JSON 表示法 |
|---|
| ``` { "operations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`) } ], "nextPageToken": string, "unreachable": [ string ] } ``` |

## Operation

此資源代表長時間執行的作業，是網路 API 呼叫的結果。
欄位 `name` `string` 伺服器指派的名稱，僅在原本傳回它的同一服務內唯一。若使用預設 HTTP 對應，`name` 應為以 `operations/{uniqueId}` 結尾的資源名稱。
`metadata` `object` 與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。部分服務可能不提供此類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（若有的話）。

包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用以識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。
`done` `boolean` 若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 其中之一可用。
`result` `Union type` 作業結果，可能是 `error` 或有效的 `response`。若 `done` == `false`，`error` 與 `response` 皆未設定。若 `done` == `true`，`error` 或 `response` 恰好只能設定其中一個。部分服務可能不提供結果。以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 作業在失敗或取消時的錯誤結果。
`response` `object` 作業正常、成功的回應。若原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。若原始方法為標準 `Get`／`Create`／`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 為原始方法名稱。例如，若原始方法名稱為 `TakeSnapshot()`，推斷出的回應類型為 `TakeSnapshotResponse`。

包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用以識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // result "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "response": { "@type": string, field1: ..., ... } // Union type } ``` |

## Status

`status` 類型定義了一種邏輯錯誤模型，適用於不同的程式設計環境，包括 REST API 與 RPC API，[gRPC](https://github.com/grpc) 會使用它。每則 `status` 訊息包含三筆資料：錯誤代碼、錯誤訊息與錯誤詳細資料。

如要進一步了解此錯誤模型與使用方式，請參閱 [API 設計指南](https://cloud.google.com/apis/design/errors)。
欄位 `code` `integer` 狀態碼，應為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Code` 的列舉值。
`message` `string` 開發者導向的錯誤訊息，應以英文撰寫。任何使用者導向的錯誤訊息都應本地化，並於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.details` 欄位中傳送，或由用戶端本地化。
`details[]` `object` 攜帶錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。

包含任意類型欄位的物件。額外的 `"@type"` 欄位包含用以識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |
