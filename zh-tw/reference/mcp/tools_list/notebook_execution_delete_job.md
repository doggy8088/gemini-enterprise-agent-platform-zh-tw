---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/notebook_execution_delete_job"
lastmod: "2026-06-09T17:56:40+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `notebook_execution_delete_job`

刪除 Colab Enterprise 筆記本執行作業。使用此工具移除執行作業記錄。格式：'projects/{project_id}/locations/{region}/notebookExecutionJobs/{notebook_execution_job_id}'。重要事項：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `notebook_execution_delete_job` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "notebook_execution_delete_job", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`NotebookService.DeleteNotebookExecutionJob` 的請求訊息。

### DeleteNotebookExecutionJobRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要刪除的 NotebookExecutionJob 資源名稱。|

## 輸出結構描述

此資源代表長時間執行的作業，是網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在原本傳回它的同一服務內具有唯一性。如果您使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。|
| `metadata` | `object` 與作業相關的服務專屬中繼資料。通常包含進度資訊以及建立時間等常見中繼資料。部分服務可能不提供這類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。 包含任意類型欄位的物件。額外的 `"@type"` 欄位包含可識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 如果值為 `false`，表示作業仍在進行中。如果為 `true`，表示作業已完成，且 `error` 或 `response` 可供使用。 |
| Union field `result`。作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，則 `error` 和 `response` 皆未設定。如果 `done` == `true`，則 `error` 或 `response` 只能設定其中一個。部分服務可能不提供結果。`result` 只能是下列其中之一：||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 作業在失敗或取消時的錯誤結果。 |
| `response` | `object` 作業正常成功的回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。 包含任意類型欄位的物件。額外的 `"@type"` 欄位包含可識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別序列化 Protobuf 訊息的類型，使用由結尾為斜線的前置字元與完整限定類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型以標準形式表示的完整限定名稱，且不含前置句點。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試連線至這些參照。前置字元是任意的，Protobuf 實作預期只會去除最後一個 `/` 之前的所有內容（包含該斜線）來識別類型。`type.googleapis.com/` 是常見的預設前置字元，部分舊版實作會要求使用此值。此前置字元並不表示該類型的來源，包含它的 URI 也不預期會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並額外受限（就文字格式而言）為參照內容僅能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原為逸出字元，以免與現有的剖析器混淆。例如，應拒絕 `type.googleapis.com%2FFoo`。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作這項功能，並認為連線至這些網址有問題且可能造成安全性問題。請勿嘗試連線至類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 存放由 type_url 所描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應在地化，並透過 `google.rpc.Status.details` 欄位傳送，或由用戶端進行在地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。 包含任意類型欄位的物件。額外的 `"@type"` 欄位包含可識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Tool Annotations

Destructive Hint: ✅ \| Idempotent Hint: ✅ \| Read Only Hint: ❌ \| Open World Hint: ❌