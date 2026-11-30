---
title: "批次搜尋資料物件"
original_title: "Batch Search Data Objects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects"
lastmod: "2026-10-29T11:42:25+00:00"
---

## Tool: `batch_search_data_objects`

在單一 RPC 中對一個 Collection 執行多個 `Search` 作業，並可選擇將它們融合為一份排名清單。

- **主要使用案例：混合檢索** --- 平行執行語意 + 文字 + 明確向量搜尋並加以合併，找回任何單一策略都無法浮現的結果。也適用於查詢擴展（將一個查詢扇出為 N 個改寫）與多欄位搜尋（以相同查詢搜尋不同向量欄位）。
- 如果省略 `combine`，每個搜尋的結果會未合併地傳回在 `results[]` 中（每個輸入搜尋一筆）。
- `combine.ranker.rrf.weights`（合併時必填）：Reciprocal Rank Fusion。請提供 N 個權重，順序與 `searches` 相符；相等的權重是合理的預設值。
- `combine.reranker.vertexRanker`（選填；在 RRF *之後*執行）：透過 Vertex Ranking API 進行 cross-encoder 重新排名。對於 RAG 與含糊的自然語言查詢，品質明顯更好；會增加 \~50-200 ms 延遲。請指定受支援的排名 `model`（例如 `semantic-ranker-fast@latest`）。`topN` 必須為正數、`<= 1000`，且 `>= combine.topK`。`textRecordSpec` 中的範本（`titleTemplate`、`contentTemplate`）使用單大括號欄位替換（例如 `"{title}"`、`"{genre}: {content}"`）；參照的每個 `{field}` 都必須存在於 Collection 的 `dataSchema` 中，否則 RPC 會傳回 `INVALID_ARGUMENT`。
- **延遲關鍵路徑（預算 \<100 ms）請選擇僅 RRF；品質關鍵的檢索則加上 Vertex Ranker。**
- **範例**（混合 RAG：語意 + 文字以 RRF 合併，然後重新排名）：

  ```yaml
  searches:
    - semanticSearch: { searchText: "<query>", searchField: "text_embedding" }
    - textSearch:     { searchText: "<query>", dataFieldNames: ["title", "content"] }
  combine:
    ranker:   { rrf: { weights: [1.0, 1.0] } }
    reranker: { vertexRanker: {
      model: "semantic-ranker-fast@latest",
      topN: 100,
      textRecordSpec: {
        query: "<query>",
        titleTemplate: "{title}",
        contentTemplate: "{genre}: {content}",
      },
    } }
    topK: 10
  ```

下列程式碼範例示範如何使用 `curl` 呼叫 `batch_search_data_objects` MCP 工具。

| Curl Request |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "batch_search_data_objects", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## Input Schema

`batch_search_data_objects` 的請求。

### BatchSearchDataObjectsRequest

| JSON representation |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string, "searches": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.Search`) } ], "combine": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.CombineResultsOptions`) } } ``` |

| Fields ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。要搜尋的 Collection ID。 |
| `searches[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.Search`)`` 必填。要平行執行的搜尋請求清單。 |
| `combine` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.CombineResultsOptions`)`` 選填。合併批次搜尋作業結果的選項。 |

### Search

| JSON representation |
|---|
| ``` { // Union field `search_type` can be only one of the following: "vectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.VectorSearch`) }, "semanticSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SemanticSearch`) }, "textSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.TextSearch`) } // End of list of possible types for union field `search_type`. } ``` |

| Fields ||
|---|---|
| Union field `search_type`。要執行的搜尋型別。`search_type` 只能是下列其中之一： ||
| `vectorSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.VectorSearch`)`` 以向量為基礎的搜尋。 |
| `semanticSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SemanticSearch`)`` 語意搜尋。 |
| `textSearch` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.TextSearch`)`` 文字搜尋作業。 |
|   ||

### VectorSearch

| JSON representation |
|---|
| ``` { "searchField": string, "filter": { object }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`) }, "distanceMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`), // Union field `vector_type` can be only one of the following: "vector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`) }, "sparseVector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`) } // End of list of possible types for union field `vector_type`. // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| Fields ||
|---|---|
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空篩選（`{}`）符合所有資料物件。否則，篩選中的每個 JSON 物件都必須恰好有一個鍵：不是欄位名稱對應到一個運算子（`{"price": {"$lt": 100}}`），就是邏輯運算子：`$and` 或 `$or` 搭配篩選清單，或 `$not` 搭配一個篩選。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或 bool；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受 bool。同一個物件中的多個鍵（隱含 AND）與隱含相等（`{"genre": "sci-fi"}`）會被拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深的篩選會以 `INVALID_ARGUMENT` 拒絕。哪些篩選會被接受，取決於搜尋的服務方式。如果由近似最近鄰（ANN）索引提供服務（當 `search_field` 上有就緒的索引時預設如此，或透過 `search_hint.index_hint` 選取索引時），每個被篩選的欄位都必須在建立索引時列於 `Index.filter_fields` 中，`$or` 與 `$all` 只在篩選的最上層被接受，且不支援 `$not` 與 `$exists`。並非所有不支援的篩選都會被拒絕：大多數會產生 `INVALID_ARGUMENT`，但有些會被無聲忽略，因此不要依賴該錯誤。如果 `search_field` 上沒有就緒的索引，或設定了 `search_hint.knn_hint`，搜尋會由 K-Nearest Neighbor (KNN) 搜尋提供服務，該方式沒有這些篩選限制。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`)`` 選填。設定搜尋提示。如果未指定策略，服務會在有可用索引時使用索引，否則退回預設的 KNN 搜尋。 |
| `distanceMetric` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`)`` 選填。KNN 搜尋要使用的距離指標。若未指定，將使用 DOT_PRODUCT 作為預設值。 |
| Union field `vector_type`。指定查詢要使用的向量型別。`vector_type` 只能是下列其中之一： ||
| `vector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`)`` 查詢用的稠密向量。 |
| `sparseVector` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`)`` 查詢用的稀疏向量。 |
|   ||
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的最近鄰數量。 |
|   ||

### DenseVector

| JSON representation |
|---|
| ``` { "values": [ number ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

### SparseVector

| JSON representation |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。值所對應的索引。 |

### Struct

| JSON representation |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| Fields ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": value } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON representation |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| Fields ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式在其數字型別中通常不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON representation |
|---|
| ``` { "values": [ value ] } ``` |

| Fields ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### OutputFields

| JSON representation |
|---|
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| Fields ||
|---|---|
| `dataFields[]` | `string` 選填。要納入輸出的資料欄位。使用 `"*"` 可納入所有資料欄位。若為空，結果中會省略 `data`。 |
| `vectorFields[]` | `string` 選填。要納入輸出的向量欄位。使用 `"*"` 可納入所有向量欄位。若為空，結果中會省略 `vectors`。 |
| `metadataFields[]` | `string` 選填。要納入輸出的 DataObject 中繼資料欄位：`create_time`、`update_time` 與 `etag`。使用 `"*"` 可納入所有中繼資料欄位。若為空，結果中會省略這些欄位。 |

### SearchHint

| JSON representation |
|---|
| ``` { // Union field `index_type` can be only one of the following: "knnHint": { object (`KnnHint`) }, "indexHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.IndexHint`) } // End of list of possible types for union field `index_type`. } ``` |

| Fields ||
|---|---|
| Union field `index_type`。要使用的索引型別。`index_type` 只能是下列其中之一： ||
| `knnHint` | ``object (`KnnHint`)`` 選填。若有設定，搜尋將使用系統預設的 K-Nearest Neighbor (KNN) 索引引擎。 |
| `indexHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.IndexHint`)`` 選填。指定搜尋應使用特定索引。 |
|   ||

### IndexHint

| JSON representation |
|---|
| ``` { "name": string, // Union field `params` can be only one of the following: "denseScannParams": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.DenseScannParams`) } // End of list of possible types for union field `params`. } ``` |

| Fields ||
|---|---|
| `name` | `string` 必填。搜尋要使用的索引資源名稱。索引必須位於相同的專案、位置與 Collection 中。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
| Union field `params`。索引的參數。`params` 只能是下列其中之一： ||
| `denseScannParams` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.DenseScannParams`)`` 選填。Dense ScaNN 參數。 |
|   ||

### DenseScannParams

| JSON representation |
|---|
| ``` { // Union field `_target_recall` can be only one of the following: "targetRecall": number // End of list of possible types for union field `_target_recall`. } ``` |

| Fields ||
|---|---|
| Union field `_target_recall`。`_target_recall` 只能是下列其中之一： ||
| `targetRecall` | `number` 選填。搜尋的目標召回率。必須是 \[0, 1\] 範圍內的 double。搜尋會以達到此召回率水準為目標，但不保證達成。 |
|   ||

### SemanticSearch

| JSON representation |
|---|
| ``` { "searchText": string, "searchField": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`), "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "filter": { object }, "searchHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`) }, // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| Fields ||
|---|---|
| `searchText` | `string` 選填。查詢文字，會依 Collection 設定中指定的嵌入模型用來產生嵌入。使用文字搜尋模式時必填。 |
| `searchField` | `string` 必填。要搜尋的向量欄位。 |
| `taskType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections#Output.Schema.EmbeddingTaskType`)`` 選填。查詢嵌入的工作型別。僅文字嵌入模型必須指定，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types> 多模態嵌入模型不需要，請參閱 <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions> |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空篩選（`{}`）符合所有資料物件。否則，篩選中的每個 JSON 物件都必須恰好有一個鍵：不是欄位名稱對應到一個運算子（`{"price": {"$lt": 100}}`），就是邏輯運算子：`$and` 或 `$or` 搭配篩選清單，或 `$not` 搭配一個篩選。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或 bool；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受 bool。同一個物件中的多個鍵（隱含 AND）與隱含相等（`{"genre": "sci-fi"}`）會被拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深的篩選會以 `INVALID_ARGUMENT` 拒絕。哪些篩選會被接受，取決於搜尋的服務方式。如果由近似最近鄰（ANN）索引提供服務（當 `search_field` 上有就緒的索引時預設如此，或透過 `search_hint.index_hint` 選取索引時），每個被篩選的欄位都必須在建立索引時列於 `Index.filter_fields` 中，`$or` 與 `$all` 只在篩選的最上層被接受，且不支援 `$not` 與 `$exists`。並非所有不支援的篩選都會被拒絕：大多數會產生 `INVALID_ARGUMENT`，但有些會被無聲忽略，因此不要依賴該錯誤。如果 `search_field` 上沒有就緒的索引，或設定了 `search_hint.knn_hint`，搜尋會由 K-Nearest Neighbor (KNN) 搜尋提供服務，該方式沒有這些篩選限制。 |
| `searchHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.SearchHint`)`` 選填。設定搜尋提示。如果未指定策略，服務會在有可用索引時使用索引，否則退回 KNN 搜尋。 |
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的資料物件數量。 |
|   ||

### TextSearch

| JSON representation |
|---|
| ``` { "searchText": string, "dataFieldNames": [ string ], "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "filter": { object }, // Union field `_top_k` can be only one of the following: "topK": integer // End of list of possible types for union field `_top_k`. } ``` |

| Fields ||
|---|---|
| `searchText` | `string` 選填。查詢文字。 |
| `dataFieldNames[]` | `string` 選填。要搜尋的資料欄位名稱。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。要在搜尋結果中傳回的欄位。 |
| `filter` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 篩選運算式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。空篩選（`{}`）符合所有資料物件。否則，篩選中的每個 JSON 物件都必須恰好有一個鍵：不是欄位名稱對應到一個運算子（`{"price": {"$lt": 100}}`），就是邏輯運算子：`$and` 或 `$or` 搭配篩選清單，或 `$not` 搭配一個篩選。欄位運算子及其值：`$eq` 與 `$ne` 接受字串、數字或 bool；`$lt`、`$lte`、`$gt` 與 `$gte` 接受數字；`$in`、`$nin` 與 `$all` 接受字串清單；`$exists` 接受 bool。同一個物件中的多個鍵（隱含 AND）與隱含相等（`{"genre": "sci-fi"}`）會被拒絕；請改用 `$and` 與 `$eq`。邏輯運算子最多可巢狀 2 層，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深的篩選會以 `INVALID_ARGUMENT` 拒絕。 |
| Union field `_top_k`。`_top_k` 只能是下列其中之一： ||
| `topK` | `integer` 選填。要傳回的結果數量。 |
|   ||

### CombineResultsOptions

| JSON representation |
|---|
| ``` { "ranker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.Ranker`) }, "outputFields": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`) }, "topK": integer } ``` |

| Fields ||
|---|---|
| `ranker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.Ranker`)`` 必填。用來合併結果的排名器。 |
| `outputFields` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Input.Schema.OutputFields`)`` 選填。指定要傳回哪些欄位的遮罩。 |
| `topK` | `integer` 選填。要傳回的結果數量。若未設定，將使用預設值。 |

### Ranker

| JSON representation |
|---|
| ``` { // Union field `ranker` can be only one of the following: "rrf": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.ReciprocalRankFusion`) } // End of list of possible types for union field `ranker`. // Union field `reranker` can be only one of the following: "vertexRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.VertexRanker`) } // End of list of possible types for union field `reranker`. } ``` |

| Fields ||
|---|---|
| Union field `ranker`。要使用的排名方法。`ranker` 只能是下列其中之一： ||
| `rrf` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.ReciprocalRankFusion`)`` Reciprocal Rank Fusion 排名。 |
|   ||
| Union field `reranker`。用來對排名器合併後的結果做最終排名的重新排名器。`reranker` 只能是下列其中之一： ||
| `vertexRanker` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.VertexRanker`)`` 選填。Vertex AI 排名。 |
|   ||

### ReciprocalRankFusion

| JSON representation |
|---|
| ``` { "weights": [ number ] } ``` |

| Fields ||
|---|---|
| `weights[]` | `number` 必填。融合時要套用到每個搜尋結果集的權重。 |

### VertexRanker

| JSON representation |
|---|
| ``` { "model": string, "topN": integer, // Union field `record_spec` can be only one of the following: "textRecordSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.TextRecordSpec`) } // End of list of possible types for union field `record_spec`. } ``` |

| Fields ||
|---|---|
| `model` | `string` 必填。用來為文件排名的模型。可用模型清單請參閱 <https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking#models>。目前僅支援 `semantic-ranker-fast@latest`。 |
| `topN` | `integer` 必填。要處理以進行排名的文件數量。 |
| Union field `record_spec`。排名的記錄規格。至少必須設定一個記錄規格。`record_spec` 只能是下列其中之一： ||
| `textRecordSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects#Input.Schema.TextRecordSpec`)`` 文字搜尋的記錄規格。 |
|   ||

### TextRecordSpec

| JSON representation |
|---|
| ``` { "query": string, "titleTemplate": string, "contentTemplate": string } ``` |

| Fields ||
|---|---|
| `query` | `string` 必填。記錄據以排名與評分的查詢。 |
| `titleTemplate` | `string` 選填。用來產生記錄標題的範本。 |
| `contentTemplate` | `string` 選填。用來產生記錄內容的範本。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有一個值的 enum 來表示 `Value` Union type的 null 值。

型別為 `NullValue` 的欄位若帶有 `0` 以外的值，會被視為無效。大多數 ProtoJSON 序列化器無論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返後會回到 `0` 值。

| Enums ||
|---|---|
| `NULL_VALUE` | Null 值。 |

### DistanceMetric

向量搜尋的距離指標。

| Enums ||
|---|---|
| `DISTANCE_METRIC_UNSPECIFIED` | 預設值，未指定距離指標。 |
| `DOT_PRODUCT` | 內積距離指標。 |
| `COSINE_DISTANCE` | 餘弦距離指標。 |

### EmbeddingTaskType

表示嵌入將用於的工作。

| Enums ||
|---|---|
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的工作型別。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼檢索。 |

## Output Schema

批次搜尋作業的回應。

### BatchSearchDataObjectsResponse

| JSON representation |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchDataObjectsResponse`) } ] } ``` |

| Fields ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchDataObjectsResponse`)`` 僅供輸出。搜尋回應清單，批次中的每個請求各一筆。如果使用排名器，會傳回單一份排名後的結果清單。 |

### SearchDataObjectsResponse

| JSON representation |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchResult`) } ], "nextPageToken": string } ``` |

| Fields ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/search_data_objects#Output.Schema.SearchResult`)`` 僅供輸出。符合搜尋條件的 dataObjects 清單。 |
| `nextPageToken` | `string` 僅供輸出。用來擷取下一頁結果的 token。將它傳給 `pageToken` 即可取得該頁。 |

### SearchResult

| JSON representation |
|---|
| ``` { "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`) }, // Union field `_distance` can be only one of the following: "distance": number // End of list of possible types for union field `_distance`. } ``` |

| Fields ||
|---|---|
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DataObject`)`` 僅供輸出。符合的資料物件。 |
| Union field `_distance`。`_distance` 只能是下列其中之一： ||
| `distance` | `number` 僅供輸出。BatchSearchDataObjects 傳回的相似度距離或排名器分數。 |
|   ||

### DataObject

| JSON representation |
|---|
| ``` { "name": string, "dataObjectId": string, "createTime": string, "updateTime": string, "data": { object }, "vectors": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) }, ... }, "etag": string } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。dataObject 的完整資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}` data_object_id 長度必須為 1-63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。 |
| `dataObjectId` | `string` 僅供輸出。dataObject 的 id。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 建立的時間戳記。使用 RFC 3339，產生的輸出一律會 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 上次更新的時間戳記。使用 RFC 3339，產生的輸出一律會 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `data` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。dataObject 的資料。 |
| `vectors` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`))`` 選填。dataObject 的向量。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `etag` | `string` 選填。dataObject 的 etag。 |

### Timestamp

| JSON representation |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| Fields ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負秒數小數部分。此欄位是持續時間的奈秒部分，不是秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負，且在時間上向前計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### Struct

| JSON representation |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| Fields ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序對應。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": value } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON representation |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| Fields ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中之一： ||
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示較大的 Int64 值，因為 JSON 格式在其數字型別中通常不支援。 |
| `stringValue` | `string` 表示 JSON 字串。 |
| `boolValue` | `boolean` 表示 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 表示 JSON 陣列。 |
|   ||

### ListValue

| JSON representation |
|---|
| ``` { "values": [ value ] } ``` |

| Fields ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### VectorsEntry

| JSON representation |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`) } } ``` |

| Fields ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.Vector`)`` |

### Vector

| JSON representation |
|---|
| ``` { // Union field `vector_type` can be only one of the following: "dense": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`) }, "sparse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`) } // End of list of possible types for union field `vector_type`. } ``` |

| Fields ||
|---|---|
| Union field `vector_type`。向量的型別。`vector_type` 只能是下列其中之一： ||
| `dense` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.DenseVector`)`` 稠密向量。 |
| `sparse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object#Output.Schema.SparseVector`)`` 稀疏向量。 |
|   ||

### DenseVector

| JSON representation |
|---|
| ``` { "values": [ number ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

### SparseVector

| JSON representation |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。值所對應的索引。 |

### NullValue

表示 JSON `null`。

`NullValue` 是哨兵值，使用只有一個值的 enum 來表示 `Value` Union type的 null 值。

型別為 `NullValue` 的欄位若帶有 `0` 以外的值，會被視為無效。大多數 ProtoJSON 序列化器無論整數值為何，都會將設定了 `null_value` 的 `Value` 輸出為 JSON `null`，因此往返後會回到 `0` 值。

| Enums ||
|---|---|
| `NULL_VALUE` | Null 值。 |

### Tool Annotations


[Tool annotations](https://modelcontextprotocol.io/specification/latest/schema#toolannotations) 會傳送給 MCP 用戶端，用來描述指定工具的基本風險。大多數用戶端會將這些提示視為不可信，但可用來決定何時向使用者傳送確認提示。


除了標題字串之外，下列布林提示的定義如下：

- `readOnlyHint`：若為 true，表示工具不會修改其環境。預設值：false。
- `destructiveHint`：若為 true，表示工具可執行破壞性動作。若為 false，表示工具只能執行新增性動作。預設值：true。
- `idempotentHint`：若為 true，表示以相同引數重複呼叫工具，不會對其環境產生額外影響。預設值：false。
- `openWorldHint`：若為 true，表示工具可與外部實體的「開放世界」互動。若為 false，表示工具只能與內部實體互動。舉例來說，Web 搜尋工具屬於開放世界，而記憶體工具則不屬於開放世界。

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ✅ \| Open World Hint: ❌
