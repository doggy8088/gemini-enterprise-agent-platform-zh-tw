---
title: "搜尋資料物件"
original_title: "Search Data Objects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects"
lastmod: "2026-10-29T11:42:43+00:00"
---

## 工具：`search_data_objects`

對集合執行向量搜尋。

下列程式碼範例示範如何使用 `curl` 呼叫 `search_data_objects` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "search_data_objects", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構定義

`search_data_objects` 的請求。

### SearchDataObjectsRequest

| JSON 表示法 |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string, "pageSize": integer, "pageToken": string, // Union field `search_type` can be only one of the following: "vectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.VectorSearch`) }, "semanticSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SemanticSearch`) }, "textSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.TextSearch`) } // End of list of possible types for union field `search_type`. } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。要搜尋的 Collection ID。 |
| `pageSize` | `integer` 選填。標準清單頁面大小。僅 KNN 支援。若未設定，最多會傳回 search_type.top_k 筆結果。最大值為 1000；超過 1000 的值會強制設為 1000。 |
| `pageToken` | `string` 選填。前一次 `search_data_objects` 呼叫傳回的標準清單頁面 token。 |
| Union field `search_type`。要搜尋的查詢。`search_type` 只能是下列其中之一： ||
| `vectorSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.VectorSearch`)`` 向量搜尋操作。 |
| `semanticSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SemanticSearch`)`` 語意搜尋操作。 |
| `textSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.TextSearch`)`` 選填。文字搜尋操作。 |
|   ||

### VectorSearch

| JSON 表示法 |
|---|
| ``` { "searchField": string, "filter": { object }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`) }, "distanceMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`), // Union field `vector_type` can be only one of the following: "vector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`) }, "sparseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`) } // End of list of possible types for union field `vector_type`. // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| 欄位 ||
|---|---|
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空的篩選條件（`{}`）會比對所有資料物件。否則，篩選條件中的每個 JSON 物件必須恰好只有一個鍵：可以是對應到一個運算子的欄位名稱（`{"price": {"$lt": 100}}`），或邏輯運算子：帶有篩選條件清單的 `$and` 或 `$or`，或帶有一個篩選條件的 `$not`。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或布林值；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受布林值。同一個物件中包含多個鍵（隱含 AND）以及隱含相等（`{"genre": "sci-fi"}`）都會遭到拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深層的篩選條件會以 `INVALID_ARGUMENT` 遭到拒絕。 哪些篩選條件會被接受，取決於搜尋的提供方式。若搜尋由近似最近鄰（ANN）索引提供（當 `search_field` 上有就緒的索引時為預設，或透過 `search_hint.index_hint` 選取索引時），每個受篩選的欄位都必須在建立索引時列於 `Index.filter_fields` 中，`$or` 與 `$all` 僅在篩選條件的最上層被接受，且不支援 `$not` 與 `$exists`。並非所有不支援的篩選條件都會遭到拒絕：大多數會產生 `INVALID_ARGUMENT`，但有些會被無聲忽略，因此不要依賴該錯誤。若 `search_field` 上沒有就緒的索引，或已設定 `search_hint.knn_hint`，搜尋會由 K 近鄰（KNN）搜尋提供，不受上述任何篩選限制。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`)`` 選填。設定搜尋提示。若未指定策略，服務會在有可用索引時使用索引，否則改用預設的 KNN 搜尋。 |
| `distanceMetric` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`)`` 選填。KNN 搜尋要使用的距離度量。若未指定，預設使用 DOT_PRODUCT。 |
| Union field `vector_type`。指定查詢要使用的向量類型。`vector_type` 只能是下列其中之一： ||
| `vector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`)`` 查詢用的密集向量。 |
| `sparseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`)`` 查詢用的稀疏向量。 |
|   ||
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的最近鄰數量。 |
|   ||

### DenseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

### SparseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。與各值對應的索引。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式的數字型別一般不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### OutputFields

| JSON 表示法 |
|---|
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| 欄位 ||
|---|---|
| `dataFields[]` | `string` 選填。要納入輸出的資料欄位。使用 `"*"` 可納入所有資料欄位。若為空，結果中會省略 `data`。 |
| `vectorFields[]` | `string` 選填。要納入輸出的向量欄位。使用 `"*"` 可納入所有向量欄位。若為空，結果中會省略 `vectors`。 |
| `metadataFields[]` | `string` 選填。要納入輸出的 DataObject 中繼資料欄位：`create_time`、`update_time` 與 `etag`。使用 `"*"` 可納入所有中繼資料欄位。若為空，結果中會省略這些欄位。 |

### SearchHint

| JSON 表示法 |
|---|
| ``` { // Union field `index_type` can be only one of the following: "knnHint": { object (`KnnHint`) }, "indexHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.IndexHint`) } // End of list of possible types for union field `index_type`. } ``` |

| 欄位 ||
|---|---|
| Union field `index_type`。要使用的索引類型。`index_type` 只能是下列其中之一： ||
| `knnHint` | ``object (`KnnHint`)`` 選填。若已設定，搜尋會使用系統預設的 K 近鄰（KNN）索引引擎。 |
| `indexHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.IndexHint`)`` 選填。指定搜尋應使用特定的索引。 |
|   ||

### IndexHint

| JSON 表示法 |
|---|
| ``` { "name": string, // Union field `params` can be only one of the following: "denseScannParams": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.DenseScannParams`) } // End of list of possible types for union field `params`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。搜尋要使用的索引資源名稱。該索引必須位於相同的專案、位置和集合中。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
| Union field `params`。索引的參數。`params` 只能是下列其中之一： ||
| `denseScannParams` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.DenseScannParams`)`` 選填。Dense ScaNN 參數。 |
|   ||

### DenseScannParams

| JSON 表示法 |
|---|
| ``` { // Union field `_target_recall` can be only one of the following: "targetRecall": number // End of list of possible types for union field `_target_recall`. } ``` |

| 欄位 ||
|---|---|
| Union field `_target_recall`。`_target_recall` 只能是下列其中之一： ||
| `targetRecall` | `number` 選填。搜尋的目標召回率。必須是範圍 \[0, 1\] 內的 double 值。搜尋會以達到此召回率水準為目標，但不保證達成。 |
|   ||

### SemanticSearch

| JSON 表示法 |
|---|
| ``` { "searchText": string, "searchField": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`), "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "filter": { object }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`) }, // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| 欄位 ||
|---|---|
| `searchText` | `string` 選填。查詢文字，會依照集合設定中指定的嵌入模型產生嵌入。使用文字搜尋模式時必填。 |
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`)`` 選填。查詢嵌入的工作類型。純文字嵌入模型必須指定，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types>；多模態嵌入模型則不需要，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions> |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空的篩選條件（`{}`）會比對所有資料物件。否則，篩選條件中的每個 JSON 物件必須恰好只有一個鍵：可以是對應到一個運算子的欄位名稱（`{"price": {"$lt": 100}}`），或邏輯運算子：帶有篩選條件清單的 `$and` 或 `$or`，或帶有一個篩選條件的 `$not`。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或布林值；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受布林值。同一個物件中包含多個鍵（隱含 AND）以及隱含相等（`{"genre": "sci-fi"}`）都會遭到拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深層的篩選條件會以 `INVALID_ARGUMENT` 遭到拒絕。 哪些篩選條件會被接受，取決於搜尋的提供方式。若搜尋由近似最近鄰（ANN）索引提供（當 `search_field` 上有就緒的索引時為預設，或透過 `search_hint.index_hint` 選取索引時），每個受篩選的欄位都必須在建立索引時列於 `Index.filter_fields` 中，`$or` 與 `$all` 僅在篩選條件的最上層被接受，且不支援 `$not` 與 `$exists`。並非所有不支援的篩選條件都會遭到拒絕：大多數會產生 `INVALID_ARGUMENT`，但有些會被無聲忽略，因此不要依賴該錯誤。若 `search_field` 上沒有就緒的索引，或已設定 `search_hint.knn_hint`，搜尋會由 K 近鄰（KNN）搜尋提供，不受上述任何篩選限制。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`)`` 選填。設定搜尋提示。若未指定策略，服務會在有可用索引時使用索引，否則改用 KNN 搜尋。 |
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的資料物件數量。 |
|   ||

### TextSearch

| JSON 表示法 |
|---|
| ``` { "searchText": string, "dataFieldNames": [ string ], "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "filter": { object }, // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| 欄位 ||
|---|---|
| `searchText` | `string` 選填。查詢文字。 |
| `dataFieldNames[]` | `string` 選填。要搜尋的資料欄位名稱。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空的篩選條件（`{}`）會比對所有資料物件。否則，篩選條件中的每個 JSON 物件必須恰好只有一個鍵：可以是對應到一個運算子的欄位名稱（`{"price": {"$lt": 100}}`），或邏輯運算子：帶有篩選條件清單的 `$and` 或 `$or`，或帶有一個篩選條件的 `$not`。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或布林值；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受布林值。同一個物件中包含多個鍵（隱含 AND）以及隱含相等（`{"genre": "sci-fi"}`）都會遭到拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深層的篩選條件會以 `INVALID_ARGUMENT` 遭到拒絕。 |
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的結果數量。 |
|   ||

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有單一值的列舉來表示 `Value` Union type的空值。

型別為 `NullValue` 的欄位若值不是 `0`，即視為無效。大多數 ProtoJSON 序列化器不論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返轉換後會回到 `0` 值。

| 列舉 ||
|---|---|
| `NULL_VALUE` | 空值。 |

### DistanceMetric

向量搜尋的距離度量。

| 列舉 ||
|---|---|
| `DISTANCE_METRIC_UNSPECIFIED` | 預設值，未指定距離度量。 |
| `DOT_PRODUCT` | 內積距離度量。 |
| `COSINE_DISTANCE` | 餘弦距離度量。 |

### EmbeddingTaskType

表示嵌入的用途工作。

| 列舉 ||
|---|---|
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的工作類型。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／擷取情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼擷取。 |

## 輸出結構定義

搜尋請求的回應。

### SearchDataObjectsResponse

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchResult`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchResult`)`` 僅供輸出。符合搜尋條件的 dataObjects 清單。 |
| `nextPageToken` | `string` 僅供輸出。用於擷取下一頁結果的 token。將其傳給 `pageToken` 即可取得該頁。 |

### SearchResult

| JSON 表示法 |
|---|
| ``` { "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`) }, // Union field `_distance` can be only one of the following: "distance": number // End of list of possible types for union field `_distance`. } ``` |

| 欄位 ||
|---|---|
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`)`` 僅供輸出。符合的資料物件。 |
| Union field `_distance`。`_distance` 只能是下列其中之一： ||
| `distance` | `number` 僅供輸出。BatchSearchDataObjects 傳回的相似度距離或排序器分數。 |
|   ||

### DataObject

| JSON 表示法 |
|---|
| ``` { "name": string, "dataObjectId": string, "createTime": string, "updateTime": string, "data": { object }, "vectors": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) }, ... }, "etag": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。dataObject 的完整資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}` data_object_id 長度必須為 1 到 63 個字元，且須符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。 |
| `dataObjectId` | `string` 僅供輸出。dataObject 的 ID。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 的建立時間戳記。採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 的最後更新時間戳記。採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `data` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。dataObject 的資料。 |
| `vectors` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`))`` 選填。dataObject 的向量。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `etag` | `string` 選填。dataObject 的 etag。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 到 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負小數秒。此欄位是持續時間的奈秒部分，並非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負且朝時間正向計數。必須介於 0 到 999,999,999 之間（含兩端）。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式的數字型別一般不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### VectorsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`)`` |

### Vector

| JSON 表示法 |
|---|
| ``` { // Union field `vector_type` can be only one of the following: "dense": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`) }, "sparse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`) } // End of list of possible types for union field `vector_type`. } ``` |

| 欄位 ||
|---|---|
| Union field `vector_type`。向量的類型。`vector_type` 只能是下列其中之一： ||
| `dense` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`)`` 密集向量。 |
| `sparse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`)`` 稀疏向量。 |
|   ||

### DenseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

### SparseVector

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。與各值對應的索引。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有單一值的列舉來表示 `Value` Union type的空值。

型別為 `NullValue` 的欄位若值不是 `0`，即視為無效。大多數 ProtoJSON 序列化器不論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返轉換後會回到 `0` 值。

| 列舉 ||
|---|---|
| `NULL_VALUE` | 空值。 |

### 工具註解


[工具註解](https://modelcontextprotocol.io/specification/latest/schema#toolannotations) 會傳送給 MCP 用戶端，用來說明指定工具的基本風險。大多數用戶端會將這些提示視為不受信任，但可用來判斷何時應向使用者顯示確認提示。


連同標題字串，以下布林提示的定義如下：

- `readOnlyHint`：若為 true，工具不會修改其環境。預設值：false。
- `destructiveHint`：若為 true，工具可執行破壞性動作。若為 false，工具只能執行新增性動作。預設值：true。
- `idempotentHint`：若為 true，以相同引數重複呼叫工具，不會對其環境產生額外影響。預設值：false。
- `openWorldHint`：若為 true，工具可與外部實體的「開放世界」互動。若為 false，工具只能與內部實體互動。例如，網路搜尋工具屬於開放世界，而記憶體工具則不是。

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌