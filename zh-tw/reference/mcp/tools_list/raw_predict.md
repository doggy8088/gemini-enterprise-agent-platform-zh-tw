---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/raw_predict"
lastmod: "2026-06-09T17:57:34+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `raw_predict`

以較低的額外負擔執行線上預測，適用於對延遲敏感的應用程式。此工具允許使用原始輸入／輸出格式，略過部分標準 Agent Platform 請求／回應格式。

下列範例示範如何使用 `curl` 呼叫 `raw_predict` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "raw_predict", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`PredictionService.RawPredict` 的請求訊息。

### RawPredictRequest

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "httpBody": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/raw_predict#Input.Schema.HttpBody`) } } ``` |

| 欄位 ||
|---|---|
| `endpoint` | `string` 必填。要提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `httpBody` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/raw_predict#Input.Schema.HttpBody`)`` 預測輸入。支援 HTTP 標頭與任意資料承載。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel` 每次請求支援的執行個體數量可能有上限。AutoML 模型超過此上限時，`RawPredict` 方法會傳回錯誤。自訂訓練模型超過此上限時，行為會因模型而異。建立 `Model` 時，可以在 `predict_schemata.instance_schema_uri` 欄位中指定每個執行個體的結構描述。將 `Model` 以 `DeployedModel` 部署至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Endpoint` 並使用 `RawPredict` 方法時，適用此結構描述。 |

### HttpBody

| JSON 表示法 |
|---|
| ``` { "contentType": string, "data": string, "extensions": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `contentType` | `string` 指定主體內容類型的 HTTP Content-Type 標頭值。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 原始二進位的 HTTP 請求／回應主體。Base64 編碼的字串。 |
| `extensions[]` | `object` 應用程式專屬的回應中繼資料。串流 API 必須在第一個回應中設定此欄位。包含任意類型欄位的物件。另一個 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

## 輸出結構描述

代表任意 HTTP 主體的訊息。僅適用於無法以 JSON 表示的承載格式，例如原始二進位或 HTML 頁面。

此訊息可用於請求與回應中的串流與非串流 API 方法。

可做為頂層請求欄位使用，方便從網址或 HTTP 範本中將參數擷取至請求欄位，同時也能存取原始 HTTP 主體。

範例：

    message GetResourceRequest {
      // A unique request id.
      string request_id = 1;

      // The raw HTTP body is bound to this field.
      google.api.HttpBody http_body = 2;

    }

    service ResourceService {
      rpc GetResource(GetResourceRequest)
        returns (google.api.HttpBody);
      rpc UpdateResource(google.api.HttpBody)
        returns (google.protobuf.Empty);

    }

串流方法範例：

    service CaldavService {
      rpc GetCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);
      rpc UpdateCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);

    }

使用此類型只會改變請求與回應主體的處理方式，所有其他功能將繼續照常運作。

### HttpBody

| JSON 表示法 |
|---|
| ``` { "contentType": string, "data": string, "extensions": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `contentType` | `string` 指定主體內容類型的 HTTP Content-Type 標頭值。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 原始二進位的 HTTP 請求／回應主體。Base64 編碼的字串。 |
| `extensions[]` | `object` 應用程式專屬的回應中繼資料。串流 API 必須在第一個回應中設定此欄位。包含任意類型欄位的物件。另一個 `"@type"` 欄位包含用來識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### 工具註解

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ✅