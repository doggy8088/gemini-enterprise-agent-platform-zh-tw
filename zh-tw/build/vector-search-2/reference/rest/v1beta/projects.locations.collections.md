---
title: "REST 資源：projects.locations.collections"
original_title: "REST Resource: projects.locations.collections"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections"
lastmod: "2026-06-09T17:56:40+00:00"
---

# REST 資源：projects.locations.collections

## Resource: Collection

說明 Collection 物件的訊息

| JSON representation |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "schema": { object }, "vectorSchema": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#VectorField`) }, ... }, "dataSchema": { object }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EncryptionSpec`) } } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。資源的 name |
| `displayName` | `string` 選填。使用者指定的集合顯示名稱 |
| `description` | `string` 選填。使用者指定的集合說明 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 建立時間戳記，採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 更新時間戳記，採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對形式表示的標籤。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `schema (deprecated)` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` > [!WARNING] > This item is deprecated! 選填。已淘汰：資料的 JSON Schema。請改用 dataSchema。 |
| `vectorSchema` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#VectorField`))`` 選填。向量欄位的結構定義。只有此結構定義中的向量欄位可供搜尋。欄位名稱只能包含英數字元、底線與連字號。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `dataSchema` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。資料的 JSON Schema。欄位名稱只能包含英數字元、底線與連字號。此結構定義必須符合 [JSON Schema Draft 7](https://json-schema.org/draft-07/schema)。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EncryptionSpec`)`` 選填。不可變更。指定 Collection 的客戶自行管理加密金鑰規格。設定後，此 Collection 及其所有子資源都會由此金鑰保護。 |

## VectorField

說明向量欄位的訊息。

| JSON representation |
|---|
| ``` { // Union field `vector_type_config` can be only one of the following: "denseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#DenseVectorField`) }, "sparseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#SparseVectorField`) } // End of list of possible types for union field `vector_type_config`. } ``` |

| Fields ||
|---|---|
| Union field `vector_type_config`. Vector type configuration. `vector_type_config` can be only one of the following: ||
| `denseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#DenseVectorField`)`` 稠密向量欄位。 |
| `sparseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#SparseVectorField`)`` 稀疏向量欄位。 |

## DenseVectorField

說明稠密向量欄位的訊息。

| JSON representation |
|---|
| ``` { "dimensions": integer, "vertexEmbeddingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#VertexEmbeddingConfig`) } } ``` |

| Fields ||
|---|---|
| `dimensions` | `integer` 向量欄位的維度。 |
| `vertexEmbeddingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#VertexEmbeddingConfig`)`` 選填。為向量欄位產生嵌入的設定。若未指定，必須在 DataObject 中填入嵌入欄位。 |

## VertexEmbeddingConfig

說明使用 Vertex AI embeddings API 為向量欄位產生嵌入之設定的訊息。

| JSON representation |
|---|
| ``` { "modelId": string, "textTemplate": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EmbeddingTaskType`) } ``` |

| Fields ||
|---|---|
| `modelId` | `string` 必填。必填：要使用的嵌入模型 ID。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models> 取得支援的模型清單。 |
| `textTemplate` | `string` 必填。必填：模型輸入的文字範本。此範本必須包含一或多個對 DataObject 欄位的參照，例如："Movie Title: {title} --- Movie Plot: {plot}"。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections#EmbeddingTaskType`)`` 必填。必填：嵌入的工作類型。 |

## EmbeddingTaskType

表示嵌入將用於的工作。

| Enums ||
|---|---|
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的工作類型。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼檢索。 |

## SparseVectorField

此類型沒有欄位。
說明稀疏向量欄位的訊息。

## EncryptionSpec

表示可套用至 Vector Search 集合的客戶自行管理加密金鑰規格。

| JSON representation |
|---|
| ``` { "cryptoKeyName": string } ``` |

| Fields ||
|---|---|
| `cryptoKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於相同區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/create` | 在指定的專案與位置中建立新的 Collection。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/delete` | 刪除單一 Collection。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects` | 啟動長時間執行作業，將 DataObjects 從 Collection 匯出。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/get` | 取得單一 Collection 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/importDataObjects` | 啟動長時間執行作業，將 DataObjects 匯入 Collection。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/list` | 列出指定專案與位置中的 Collections。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/patch` | 更新單一 Collection 的參數。 |
