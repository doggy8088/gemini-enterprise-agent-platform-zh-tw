---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_operation"
lastmod: "2026-06-09T17:57:15+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `get_operation`

取得長時間執行作業的狀態。

***使用方式***

某些工具（例如， `deploy_model`) 傳回長時間執行的作業。您可以使用此工具取得該作業的狀態。長時間執行的作業可能需要數分鐘才能完成。如果作業需要較長時間，請使用命令列工具暫停 30 秒，再重新檢查該作業的狀態。

**參數**

- `name`：要取得的作業名稱。
  - `name` 應為啟動該作業的工具所傳回的名稱。
  - `name` 通常格式為 `projects/{project}/locations/{location}.*/operations/{operation}`.

**傳回值**

- 一個 `Operation` 包含作業狀態的物件。
- 若作業尚未完成，回應會是空的。
- 如果作業完成，回應會包含下列其中一項：
  - `response` 包含作業結果並指出其成功的欄位。
  - `error` 指出作業期間發生之任何錯誤的欄位。

下列範例示範如何使用 `curl` 呼叫 `get_operation` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_operation", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`Operations.GetOperation` 的請求訊息。

### GetOperationRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 作業資源的名稱。 |

## 輸出結構描述

此資源代表網路 API 呼叫所產生的長時間執行作業。

### Operation

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初傳回它的同一服務內唯一。若您使用預設 HTTP 對應，則 `name` 應為資源名稱，結尾為 `operations/{unique_id}`. |
| `metadata` | `object` 與作業相關聯的服務專屬中繼資料。它通常包含進度資訊，以及建立時間等常見中繼資料。部分服務可能不會提供這類中繼資料。任何會傳回長時間執行作業的方法，都應記載中繼資料類型（若有）。包含任意類型欄位的物件。一個額外欄位 `"@type"` 包含可識別型別的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`. |
| `done` | `boolean` 若值為 `false`，表示作業仍在進行中。若 `true`，作業已完成，且任一 `error` 或 `response` 可用。 |
| Union field `result`。作業結果，可以是其中一個 `error` 或有效的 `response`。如果 `done` == `false`，既不是 `error` 亦非 `response` 已設定。如果 `done` == `true`，只能是下列其中之一 `error` 或 `response` 可以設定。部分服務可能不會提供結果。 `result` 只能是下列其中之一： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 作業失敗或取消時的錯誤結果。 |
| `response` | `object` 作業的正常成功回應。如果原始方法在成功時未傳回任何資料，例如 `Delete`，回應為 `google.protobuf.Empty`。若原始方法為標準 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應應具有類型 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應型別為 `TakeSnapshotResponse`。包含任意類型欄位的物件。額外欄位 `"@type"` 包含可識別型別的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`. |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由以斜線結尾的前綴及完整限定的類型名稱所組成的 URI 參照，來識別序列化 Protobuf 訊息的類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，以及最後一個之後的內容 `/` 必須是該類型以標準形式表示的完整限定名稱，且不含前置點。請勿在這些 URI 參照上寫入 scheme，以免用戶端嘗試聯絡它們。前置字串可為任意值，且 Protobuf 實作預期會直接移除直到最後一個（含）為止的所有內容 `/` 來識別類型。 `type.googleapis.com/` 是某些舊版實作所需的常見預設前置字串。此前置字串並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型 URL 字串都必須是合法的 URI 參照，並有額外限制（針對文字格式）：參照的內容只能由英數字元、百分比編碼逸出，以及下列集合中的字元組成（不包含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其解除轉義，以避免與現有解析器產生混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中，關於 `Any`，曾考慮在這些 type URL 上啟動型別解析服務，但 Protobuf 從未實作這類服務，且認為聯絡這些 URL 會造成問題並可能引發安全性問題。請勿嘗試聯絡 type URL。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 存放由 type_url 所描述之類型的 Protobuf 序列化資料。base64 編碼的字串。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，其應為某個列舉值，屬於 `google.rpc.Code`. |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文表示。任何面向使用者的錯誤訊息都應進行本地化，並傳送於 `google.rpc.Status.details` 欄位，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。有一組常見的訊息類型可供 API 使用。包含任意類型欄位的物件。額外欄位 `"@type"` 包含可識別型別的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`. |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌