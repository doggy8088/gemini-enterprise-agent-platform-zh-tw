---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_prompts"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `list_prompts`

列出位置中的所有受管提示詞。使用此工具瀏覽現有提示詞，或將使用者易懂的 display_name 對應至技術資源名稱。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `list_prompts` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_prompts", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`DatasetService.ListDatasets` 的請求訊息。

### ListDatasetsRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string, "readMask": string, "orderBy": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。Dataset 父系資源的名稱。格式： `projects/{project}/locations/{location}` |
| `filter` | `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `display_name`：支援 = 與 != - `metadata_schema_uri`：支援 = 與 != - `labels` 支援一般對應函式，具體如下：- `labels.key=value` - key:value 相等 - \`labels.key:\* 或 labels:key - key 存在 - 包含空格的 key 必須加上引號。 `labels."a key"`。例如：- `displayName="myDisplayName"` - `labels.myKey="myValue"` |
| `pageSize` | `integer` 標準清單頁面大小。|
| `pageToken` | `string` 標準清單頁面 token。|
| `readMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。這是以逗號分隔的欄位完整名稱清單。範例： `"user.displayName,photo"`。|
| `orderBy` | `string` 以逗號分隔的欄位清單，用於排序，依遞增順序排列。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：- `display_name` - `create_time` - `update_time` |

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。|

## 輸出結構描述

`DatasetService.ListDatasets` 的回應訊息。

### ListDatasetsResponse

| JSON 表示法 |
|---|
| ``` { "datasets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `datasets[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.Dataset`)`` 符合請求中指定篩選條件的 Dataset 清單。|
| `nextPageToken` | `string` 標準 List 下一頁 token。|

### Dataset

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "metadataSchemaUri": string, "metadata": value, "dataItemCount": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "savedQueries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.SavedQuery`) } ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`) }, "metadataArtifact": string, "modelReference": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。Dataset 的資源名稱。格式： `projects/{project}/locations/{location}/datasets/{dataset}` |
| `displayName` | `string` 必填。使用者定義的 Dataset 名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `description` | `string` Dataset 的描述。|
| `metadataSchemaUri` | `string` 必填。指向儲存在 Google Cloud Storage 上的 YAML 檔案，描述關於 Dataset 的額外資訊。結構描述定義為 OpenAPI 3.0.2 Schema Object。可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/metadata/。|
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。關於 Dataset 的額外資訊。|
| `dataItemCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此 Dataset 中的 DataItem 數量。僅適用於非結構化 Dataset。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。|
| `labels` | `map (key: string, value: string)` 使用者定義中繼資料的標籤，用於整理您的 Datasets。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。一個 Dataset 最多可關聯 64 個使用者標籤（不含系統標籤）。請參閱 <https://goo.gl/xmQnxf> ，以取得更多標籤資訊與範例。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前置詞，且不可變更。每個 Dataset 都有下列系統標籤：- "aiplatform.googleapis.com/dataset_metadata_schema"：僅供輸出，其值為 `metadata_schema's` 標題。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `savedQueries[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_prompt#Input.Schema.SavedQuery`)`` 屬於 Dataset 的所有 SavedQueries 都會在 List/Get Dataset 回應中傳回。除了僅使用 `annotation_spec_count`的 UI 案例外，不會填入 annotation_specs 欄位。在 CreateDataset 請求中，如果已設定此欄位，會一併建立一個 SavedQuery，CreateDatasetRequest 中最多可設定一個 SavedQuery。SavedQuery 不應包含任何 AnnotationSpec。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`)`` Dataset 的客戶代管加密金鑰規格。如果已設定，此 Dataset 及其所有子資源都會由此金鑰保護。|
| `metadataArtifact` | `string` 僅供輸出。建立 Dataset 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`。|
| `modelReference` | `string` 選填。資料集最近使用的公開基礎模型的參照。僅針對提示詞資料集設定。|
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。|
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。|

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。|
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示大型 Int64 值，因為 JSON 格式通常不在其數字類型中支援這些值。|
| `stringValue` | `string` 代表 JSON 字串。|
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` 的 JSON 字面值）。|
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。|
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。|

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|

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
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。|

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。|
| `nanos` | `integer` 以奈秒解析度表示的非負秒小數。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值仍必須具有向前計時的非負 nanos 值。必須介於 0 與 999,999,999 之間（含）。|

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
| `name` | `string` 僅供輸出。SavedQuery 的資源名稱。|
| `displayName` | `string` 必填。使用者定義的 SavedQuery 名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 關於 SavedQuery 的一些額外資訊。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SavedQuery 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。SavedQuery 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `annotationFilter` | `string` 僅供輸出。資料集中 Annotations 的篩選條件。|
| `problemType` | `string` 必填。SavedQuery 的問題類型。允許的值：- IMAGE_CLASSIFICATION_SINGLE_LABEL - IMAGE_CLASSIFICATION_MULTI_LABEL - IMAGE_BOUNDING_POLY - IMAGE_BOUNDING_BOX - TEXT_CLASSIFICATION_SINGLE_LABEL - TEXT_CLASSIFICATION_MULTI_LABEL - TEXT_EXTRACTION - TEXT_SENTIMENT - VIDEO_CLASSIFICATION - VIDEO_OBJECT_TRACKING |
| `annotationSpecCount` | `integer` 僅供輸出。SavedQuery 內容中的 AnnotationSpec 數量。|
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。|
| `supportAutomlTraining` | `boolean` 僅供輸出。屬於 SavedQuery 的 Annotations 是否可用於 AutoML 訓練。|

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。|

### Tool Annotations

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌