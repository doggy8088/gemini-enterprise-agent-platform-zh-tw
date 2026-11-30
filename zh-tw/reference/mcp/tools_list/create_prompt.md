---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `create_prompt`

在 Agent Platform 中建立受管理的提示詞資源。重要引數：1. parent：必須是區域路徑（例如 'projects/{project}/locations/{region}'）。請使用對話上下文中的區域。絕對不要使用 'global'。2. dataset.modelReference：文字提示詞必填。請使用完整模型路徑（例如 'projects/{project}/locations/global/publishers/google/models/gemini-3-pro'）。3. dataset.metadataSchemaUri：請使用 'gs://google-cloud-aiplatform/schema/dataset/metadata/text_prompt_1.0.0.yaml'。4. dataset.metadata：此欄位必須包含 'text' 索引鍵。'text' 的值必須是遵循 structured_prompt 結構描述的字串化 JSON 物件。提示詞中繼資料結構：metadata.text 中的字串化 JSON 必須包含：{"structured_prompt": {"prompt_message": {"model": "{model_id}", "contents": \[{"parts": \[{"text": "{prompt_content_with_variables}"}\]}\]}}}注意：請使用 `variable_name` 語法表示提示詞文字中的預留位置。

下列範例示範如何使用 `curl` 呼叫 `create_prompt` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "create_prompt", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`DatasetService.CreateDataset` 的請求訊息。

### CreateDatasetRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "dataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`) } } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要建立 Dataset 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `dataset` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`)`` 必填。要建立的 Dataset。 |

### Dataset

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "metadataSchemaUri": string, "metadata": value, "dataItemCount": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "savedQueries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.SavedQuery`) } ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`) }, "metadataArtifact": string, "modelReference": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。Dataset 的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `displayName` | `string` 必填。使用者自訂的 Dataset 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` Dataset 的描述。 |
| `metadataSchemaUri` | `string` 必填。指向存放於 Google Cloud Storage 的 YAML 檔案，其中描述 Dataset 的其他資訊。結構描述定義為 OpenAPI 3.0.2 Schema 物件。可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/metadata/。 |
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。關於 Dataset 的其他資訊。 |
| `dataItemCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此 Dataset 中的 DataItem 數量。僅適用於非結構化 Dataset。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Datasets。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Dataset 最多可關聯 64 個使用者標籤（系統標籤除外）。如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置字元，且不可變更。每個 Dataset 都有下列系統標籤：- "aiplatform.googleapis.com/dataset_metadata_schema"：僅供輸出，其值為 `metadata_schema's` 標題。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `savedQueries[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.SavedQuery`)`` 屬於 Dataset 的所有 SavedQuery 都會在 List/Get Dataset 回應中傳回。annotation_specs 欄位不會填入，僅供 UI 使用的情況例外，該情況只會使用 `annotation_spec_count`。在 CreateDataset 請求中，若設定此欄位，會一併建立一個 SavedQuery；CreateDatasetRequest 中最多可設定一個 SavedQuery。SavedQuery 不應包含任何 AnnotationSpec。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`)`` Dataset 的客戶代管加密金鑰規格。若有設定，此 Dataset 及其所有子資源都會受到此金鑰保護。 |
| `metadataArtifact` | `string` 僅供輸出。建立 Dataset 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`。 |
| `modelReference` | `string` 選填。資料集上次使用的公開基礎模型參照。僅針對提示詞資料集設定。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中一項： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表一個 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。由於 JSON 格式的數字類型一般不支援大型 Int64 值，因此也無法表示這類值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表一個 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### SavedQuery

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "metadata": value, "createTime": string, "updateTime": string, "annotationFilter": string, "problemType": string, "annotationSpecCount": integer, "etag": string, "supportAutomlTraining": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。SavedQuery 的資源名稱。 |
| `displayName` | `string` 必填。使用者自訂的 SavedQuery 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` SavedQuery 的其他資訊。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SavedQuery 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。SavedQuery 上次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `annotationFilter` | `string` 僅供輸出。資料集中註解的篩選條件。 |
| `problemType` | `string` 必填。SavedQuery 的問題類型。允許的值：- IMAGE_CLASSIFICATION_SINGLE_LABEL - IMAGE_CLASSIFICATION_MULTI_LABEL - IMAGE_BOUNDING_POLY - IMAGE_BOUNDING_BOX - TEXT_CLASSIFICATION_SINGLE_LABEL - TEXT_CLASSIFICATION_MULTI_LABEL - TEXT_EXTRACTION - TEXT_SENTIMENT - VIDEO_CLASSIFICATION - VIDEO_OBJECT_TRACKING |
| `annotationSpecCount` | `integer` 僅供輸出。SavedQuery 內容中的 AnnotationSpec 數量。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。若未設定，會進行盲目「覆寫」更新。 |
| `supportAutomlTraining` | `boolean` 僅供輸出。屬於 SavedQuery 的註解是否可用於 AutoML 訓練。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

## 輸出結構描述

此資源代表長時間執行的作業，是網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初傳回該名稱的同一服務內具有唯一性。如果使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。某些服務可能不會提供此類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 如果值為 `false`，表示作業仍在進行中。如果為 `true`，表示作業已完成，且 `error` 或 `response` 可用。 |
| Union field `result`。作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，`error` 與 `response` 皆未設定。如果 `done` == `true`，`error` 或 `response` 恰好只能設定其中一個。某些服務可能不會提供結果。`result` 只能是下列其中一項： ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 作業在失敗或取消時的錯誤結果。 |
| `response` | `object` 作業的一般成功回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 為原始方法名稱。舉例來說，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### 工具註解

破壞性提示： ❌ \| 冪等性提示： ❌ \| 唯讀提示： ❌ \| 開放世界提示： ❌