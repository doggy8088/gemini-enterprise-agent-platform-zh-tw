---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_prompt"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `update_prompt`

更新現有提示詞的欄位（display_name、instructions、settings 或 labels）。此工具會執行修補；未指定的欄位維持不變。重要事項：此參數需要清單工具傳回的數字 ID 或 UUID，而非顯示名稱。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `update_prompt` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "update_prompt", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`DatasetService.UpdateDataset` 的請求訊息。

### UpdateDatasetRequest

| JSON 表示法 |
|---|
| ``` { "dataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`) }, "updateMask": string } ``` |

| 欄位 ||
|---|---|
| `dataset` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`)`` 必填。要取代伺服器上資源的 Dataset。 |
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於該資源。`FieldMask` 的定義請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。可更新的欄位：- `display_name` - `description` - `labels` 這是以半形逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。 |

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
| Union field `kind`. The kind of value. `kind` can be only one of the following: ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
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

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## 輸出結構描述

DataItem 及其 Annotation 的集合。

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
| Union field `kind`. The kind of value. `kind` can be only one of the following: ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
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

### 工具註解

破壞性提示： ✅ \| 冪等性提示： ✅ \| 唯讀提示： ❌ \| 開放世界提示： ❌