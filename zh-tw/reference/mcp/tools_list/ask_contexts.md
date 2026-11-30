---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/ask_contexts"
lastmod: "2026-08-03T21:04:10+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# MCP 工具參考：aiplatform.googleapis.com Stay organized with collections Save and categorize content based on your preferences.



## Tool: `ask_contexts`

在單一代理式呼叫中，直接使用從 RAG Engine 語料庫擷取的上下文來回答自然語言問題。當使用者想要以語料庫為依據的最終答案，且不需要檢查中間擷取的上下文時，請使用此工具。如要進行原始擷取，請使用 `retrieve_contexts`；如要在傳送至另一個 LLM 步驟之前擴增提示詞，請使用 `augment_prompt`。

注意：此工具由 `v1beta1` RPC 提供支援。格式：'projects/{project\_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

**參數** \* `parent`：父項資源，格式為 `projects/{project}/locations/{location}`。\* `query`：要回答的自然語言查詢。\* `query.text`：查詢文字。\* `query.rag_retrieval_config`：用於收集支援上下文的擷取設定（top\_k、filter、ranking）。\* `tools`：代理式擷取器在回答期間可使用的工具選填清單。

下列範例示範如何使用 `curl` 呼叫 `ask_contexts` MCP 工具。

| Curl 請求 |
| --- |
| ``` curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{   "method": "tools/call",   "params": {     "name": "ask_contexts",     "arguments": {       // provide these details according to the tool's MCP specification     }   },   "jsonrpc": "2.0",   "id": 1 }' ``` |

## 輸入結構描述

RAG 代理式擷取詢問 API。`VertexRagService.AskContexts` 的請求訊息。

### AskContextsRequest

| JSON 表示法 |
| --- |
| ``` {   "parent": string,   "query": {     object (RagQuery)   },   "tools": [     {       object (Tool)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `parent` | `string`  必填。 要從中擷取 RagContexts 的位置資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `query` | `object (RagQuery)`  必填。 單一 RAG 擷取查詢。 |
| `tools[]` | `object (Tool)`  選填。 AskContexts 要使用的工具。 |

### RagQuery

| JSON 表示法 |
| --- |
| ``` {   "similarityTopK": integer,   "ranking": {     object (Ranking)   },   "ragRetrievalConfig": {     object (RagRetrievalConfig)   },    // Union field query can be only one of the following:   "text": string   // End of list of possible types for union field query. } ``` |

| 欄位 | |
| --- | --- |
| `similarityTopK (deprecated)` | `integer`  此項目已淘汰！  選填。 要擷取的上下文數量。 |
| `ranking (deprecated)` | `object (Ranking)`  此項目已淘汰！  選填。 混合式搜尋結果排名的設定。 |
| `ragRetrievalConfig` | `object (RagRetrievalConfig)`  選填。 查詢的擷取設定。 |
| Union field `query`。 要擷取上下文的查詢。目前僅支援文字查詢。 `query` 只能是下列其中之一： | |
| `text` | `string`  選填。 用於取得相關上下文的文字格式查詢。 |

### Ranking

| JSON 表示法 |
| --- |
| ``` {    // Union field _alpha can be only one of the following:   "alpha": number   // End of list of possible types for union field _alpha. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_alpha`。  `_alpha` 只能是下列其中之一： | |
| `alpha` | `number`  選填。 Alpha 值可控制密集向量搜尋結果與稀疏向量搜尋結果之間的權重。範圍為 [0, 1]，0 表示僅使用稀疏向量搜尋，1 表示僅使用密集向量搜尋。預設值為 0.5，可讓稀疏與密集向量搜尋取得同等平衡。 |

### RagRetrievalConfig

| JSON 表示法 |
| --- |
| ``` {   "topK": integer,   "hybridSearch": {     object (HybridSearch)   },   "filter": {     object (Filter)   },   "ranking": {     object (Ranking)   } } ``` |

| 欄位 | |
| --- | --- |
| `topK` | `integer`  選填。 要擷取的上下文數量。 |
| `hybridSearch` | `object (HybridSearch)`  選填。 混合式搜尋的設定。 |
| `filter` | `object (Filter)`  選填。 篩選器的設定。 |
| `ranking` | `object (Ranking)`  選填。 排名與重新排名的設定。 |

### HybridSearch

| JSON 表示法 |
| --- |
| ``` {    // Union field _alpha can be only one of the following:   "alpha": number   // End of list of possible types for union field _alpha. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_alpha`。  `_alpha` 只能是下列其中之一： | |
| `alpha` | `number`  選填。 Alpha 值可控制密集向量搜尋結果與稀疏向量搜尋結果之間的權重。範圍為 [0, 1]，0 表示僅使用稀疏向量搜尋，1 表示僅使用密集向量搜尋。預設值為 0.5，可讓稀疏與密集向量搜尋取得同等平衡。 |

### Filter

| JSON 表示法 |
| --- |
| ``` {   "metadataFilter": string,    // Union field vector_db_threshold can be only one of the following:   "vectorDistanceThreshold": number,   "vectorSimilarityThreshold": number   // End of list of possible types for union field vector_db_threshold. } ``` |

| 欄位 | |
| --- | --- |
| `metadataFilter` | `string`  選填。 用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 `vector_db_threshold` 只能是下列其中之一： | |
| `vectorDistanceThreshold` | `number`  選填。 僅傳回向量距離小於門檻的上下文。 |
| `vectorSimilarityThreshold` | `number`  選填。 僅傳回向量相似度大於門檻的上下文。 |

### Ranking

| JSON 表示法 |
| --- |
| ``` {    // Union field ranking_config can be only one of the following:   "rankService": {     object (RankService)   },   "llmRanker": {     object (LlmRanker)   }   // End of list of possible types for union field ranking_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `ranking_config`。 排名的設定選項。目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一： | |
| `rankService` | `object (RankService)`  選填。 Rank Service 的設定。 |
| `llmRanker` | `object (LlmRanker)`  選填。 LlmRanker 的設定。 |

### RankService

| JSON 表示法 |
| --- |
| ``` {    // Union field _model_name can be only one of the following:   "modelName": string   // End of list of possible types for union field _model_name. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： | |
| `modelName` | `string`  選填。 排名服務的模型名稱。格式：`semantic-ranker-512@latest` |

### LlmRanker

| JSON 表示法 |
| --- |
| ``` {    // Union field _model_name can be only one of the following:   "modelName": string   // End of list of possible types for union field _model_name. } ``` |

| 欄位 | |
| --- | --- |
| Union field `_model_name`。  `_model_name` 只能是下列其中之一： | |
| `modelName` | `string`  選填。 用於排名的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models)。 |

### Tool

| JSON 表示法 |
| --- |
| ``` {   "functionDeclarations": [     {       object (FunctionDeclaration)     }   ],   "retrieval": {     object (Retrieval)   },   "googleSearch": {     object (GoogleSearch)   },   "googleSearchRetrieval": {     object (GoogleSearchRetrieval)   },   "googleMaps": {     object (GoogleMaps)   },   "enterpriseWebSearch": {     object (EnterpriseWebSearch)   },   "parallelAiSearch": {     object (ParallelAiSearch)   },   "codeExecution": {     object (CodeExecution)   },   "urlContext": {     object (UrlContext)   },   "computerUse": {     object (ComputerUse)   } } ``` |

| 欄位 | |
| --- | --- |
| `functionDeclarations[]` | `object (FunctionDeclaration)`  選填。 函式工具類型。要隨目前使用者查詢一併傳遞給模型的一或多個函式宣告。模型可能會在回應中填入 `FunctionCall`，決定呼叫其中一部分函式。使用者應在下一輪為每次函式呼叫提供 `FunctionResponse`。模型會根據函式回應，產生最終回應給使用者。最多可提供 512 個函式宣告。 |
| `retrieval` | `object (Retrieval)`  選填。 擷取工具類型。系統一律會執行提供的擷取工具，以取得外部知識來回答提示詞。擷取結果會提供給模型進行生成。 |
| `googleSearch` | `object (GoogleSearch)`  選填。 GoogleSearch 工具類型。支援在模型中使用 Google 搜尋的工具。由 Google 提供技術支援。 |
| `googleSearchRetrieval (deprecated)` | `object (GoogleSearchRetrieval)`  選填。 `google_search_retrieval` 欄位已淘汰。請改用 `google_search`。此欄位適用於 Gemini 1.5 模型；`google_search` 適用於 Gemini 2.0 及更新的模型。  選填。 由 Google 搜尋提供支援的專門擷取工具。 |
| `googleMaps` | `object (GoogleMaps)`  選填。 GoogleMaps 工具類型。支援在模型中使用 Google 地圖的工具。 |
| `enterpriseWebSearch` | `object (EnterpriseWebSearch)`  選填。 支援搜尋公開網路資料的工具，由 Agent Platform Search 提供支援，並符合 Sec4 規範。 |
| `parallelAiSearch` | `object (ParallelAiSearch)`  選填。 如果指定此項，Agent Platform 會使用 Parallel.ai 搜尋資訊來回答使用者查詢。搜尋結果會以 Parallel.ai 進行接地，並提供給模型產生回應 |
| `codeExecution` | `object (CodeExecution)`  選填。 CodeExecution 工具類型。可讓模型在生成過程中執行程式碼。 |
| `urlContext` | `object (UrlContext)`  選填。 支援網址上下文擷取的工具。 |
| `computerUse` | `object (ComputerUse)`  選填。 支援模型直接與電腦互動的工具。如果啟用，系統會自動填入電腦操作專用的函式宣告。 |

### FunctionDeclaration

| JSON 表示法 |
| --- |
| ``` {   "name": string,   "description": string,   "parameters": {     object (Schema)   },   "parametersJsonSchema": value,   "response": {     object (Schema)   },   "responseJsonSchema": value } ``` |

| 欄位 | |
| --- | --- |
| `name` | `string`  必填。 要呼叫的函式名稱。必須以字母或底線開頭。只能使用 a-z、A-Z、0-9，或底線、句點、冒號和連字號，長度上限為 128。 |
| `description` | `string`  選填。 函式的說明與用途。模型會用來決定如何呼叫函式，以及是否呼叫函式。 |
| `parameters` | `object (Schema)`  選填。 以 JSON Schema 物件格式說明此函式的參數。對應 Open API 3.03 參數物件。字串索引鍵：參數名稱。參數名稱區分大小寫。結構描述值：定義參數所用類型的結構描述。如果函式沒有參數，可以不設定此欄位。參數名稱必須以字母或底線開頭，且只能包含字元 a-z、A-Z、0-9 或底線，長度上限為 64。包含 1 個必填參數與 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1 |
| `parametersJsonSchema` | `value (Value format)`  選填。 以 JSON Schema 格式說明函式的參數。結構描述必須描述一個物件，其屬性即為函式的參數。例如：     ``` {   "type": "object",   "properties": {     "name": { "type": "string" },     "age": { "type": "integer" }   },   "additionalProperties": false,   "required": ["name", "age"],   "propertyOrdering": ["name", "age"] } ```   此欄位與 `parameters` 互斥。 |
| `response` | `object (Schema)`  選填。 以 JSON Schema 格式說明此函式的輸出。對應 Open API 3.03 回應物件。結構描述會定義函式回應值所用的類型。 |
| `responseJsonSchema` | `value (Value format)`  選填。 以 JSON Schema 格式說明此函式的輸出。結構描述指定的值即為函式的回應值。  此欄位與 `response` 互斥。 |

### Schema

| JSON 表示法 |
| --- |
| ``` {   "type": enum (Type),   "format": string,   "title": string,   "description": string,   "nullable": boolean,   "default": value,   "items": {     object (Schema)   },   "minItems": string,   "maxItems": string,   "enum": [     string   ],   "properties": {     string: {       object (Schema)     },     ...   },   "propertyOrdering": [     string   ],   "required": [     string   ],   "minProperties": string,   "maxProperties": string,   "minimum": number,   "maximum": number,   "minLength": string,   "maxLength": string,   "pattern": string,   "example": value,   "anyOf": [     {       object (Schema)     }   ],   "additionalProperties": value,   "ref": string,   "defs": {     string: {       object (Schema)     },     ...   } } ``` |

| 欄位 | |
| --- | --- |
| `type` | `enum (Type)`  選填。 結構描述欄位的資料類型。 |
| `format` | `string`  選填。 資料的格式。對於 `NUMBER` 類型，格式可以是 `float` 或 `double`。對於 `INTEGER` 類型，格式可以是 `int32` 或 `int64`。對於 `STRING` 類型，格式可以是 `email`、`byte`、`date`、`date-time`、`password` 及其他格式，可進一步細化資料類型。 |
| `title` | `string`  選填。 結構描述的標題。 |
| `description` | `string`  選填。 說明資料。模型會使用此欄位來瞭解結構描述的用途與使用方式。最佳做法是在此處為結構描述及其屬性提供清楚且具描述性的說明，而不是寫在提示詞中。 |
| `nullable` | `boolean`  選填。 表示此欄位的值是否可以為 null。 |
| `default` | `value (Value format)`  選填。 如果未指定欄位，要使用的預設值。 |
| `items` | `object (Schema)`  選填。 如果類型為 `ARRAY`，`items` 會指定陣列中元素的結構描述。 |
| `minItems` | `string (int64 format)`  選填。 如果類型為 `ARRAY`，`min_items` 會指定陣列中的項目數量下限。 |
| `maxItems` | `string (int64 format)`  選填。 如果類型為 `ARRAY`，`max_items` 會指定陣列中的項目數量上限。 |
| `enum[]` | `string`  選填。 欄位的可能值。此欄位可用於將值限制為一組固定值。如要將欄位標記為列舉，請將 `format` 設為 `enum`，並在 `enum` 中提供可能值的清單。例如：1. 定義方向：`{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 定義公寓門牌號碼：`{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `properties` | `map (key: string, value: object (Schema))`  選填。 如果類型為 `OBJECT`，`properties` 是屬性名稱對應至物件各屬性結構描述定義的對應表。  包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `propertyOrdering[]` | `string`  選填。 屬性顯示或使用的順序（在順序重要的情況下）。這不是 OpenAPI 規格中的標準欄位，但可用來控制屬性的順序。 |
| `required[]` | `string`  選填。 如果類型為 `OBJECT`，`required` 會列出必須提供的屬性名稱。 |
| `minProperties` | `string (int64 format)`  選填。 如果類型為 `OBJECT`，`min_properties` 會指定可提供的屬性數量下限。 |
| `maxProperties` | `string (int64 format)`  選填。 如果類型為 `OBJECT`，`max_properties` 會指定可提供的屬性數量上限。 |
| `minimum` | `number`  選填。 如果類型為 `INTEGER` 或 `NUMBER`，`minimum` 會指定允許的最小值。 |
| `maximum` | `number`  選填。 如果類型為 `INTEGER` 或 `NUMBER`，`maximum` 會指定允許的最大值。 |
| `minLength` | `string (int64 format)`  選填。 如果類型為 `STRING`，`min_length` 會指定字串的最小長度。 |
| `maxLength` | `string (int64 format)`  選填。 如果類型為 `STRING`，`max_length` 會指定字串的最大長度。 |
| `pattern` | `string`  選填。 如果類型為 `STRING`，`pattern` 會指定字串必須符合的規則運算式。 |
| `example` | `value (Value format)`  選填。 此結構描述的執行個體範例。 |
| `anyOf[]` | `object (Schema)`  選填。 執行個體必須符合 `any_of` 中列出的任一（一個或多個）子結構描述。 |
| `additionalProperties` | `value (Value format)`  選填。 如果 `type` 為 `OBJECT`，會指定如何處理未在 `properties` 中定義的屬性。如果是布林值 `false`，則不允許其他屬性。如果是結構描述，則只要符合該結構描述，就允許其他屬性。 |
| `ref` | `string`  選填。 允許參照另一個結構描述定義，以取代此結構描述。值必須是 `defs` 中結構描述的有效參照。  例如，下列結構描述定義了對名為 "Pet":  type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string  "pet" 屬性的值是對名為 "Pet" 的結構描述節點的參照。詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring> |
| `defs` | `map (key: string, value: object (Schema))`  選填。 `defs` 提供結構描述定義的對應表，可供結構描述其他位置的 `ref` 重複使用。僅允許用於結構描述的根層級。  包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### Value

| JSON 表示法 |
| --- |
| ``` {    // Union field kind can be only one of the following:   "nullValue": null,   "numberValue": number,   "stringValue": string,   "boolValue": boolean,   "structValue": {     object   },   "listValue": array   // End of list of possible types for union field kind. } ``` |

| 欄位 | |
| --- | --- |
| Union field `kind`。 值的種類。 `kind` 只能是下列其中之一： | |
| `nullValue` | `null`  代表 JSON `null`。 |
| `numberValue` | `number`  代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此類型也無法代表較大的 Int64 值，因為 JSON 格式通常不支援在其數字類型中使用這類值。 |
| `stringValue` | `string`  代表 JSON 字串。 |
| `boolValue` | `boolean`  代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | `object (Struct format)`  代表 JSON 物件。 |
| `listValue` | `array (ListValue format)`  代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
| --- |
| ``` {   "fields": {     string: value,     ...   } } ``` |

| 欄位 | |
| --- | --- |
| `fields` | `map (key: string, value: value (Value format))`  動態類型值的無序對應表。  包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
| --- |
| ``` {   "key": string,   "value": value } ``` |

| 欄位 | |
| --- | --- |
| `key` | `string` |
| `value` | `value (Value format)` |

### ListValue

| JSON 表示法 |
| --- |
| ``` {   "values": [     value   ] } ``` |

| 欄位 | |
| --- | --- |
| `values[]` | `value (Value format)`  動態類型值的重複欄位。 |

### PropertiesEntry

| JSON 表示法 |
| --- |
| ``` {   "key": string,   "value": {     object (Schema)   } } ``` |

| 欄位 | |
| --- | --- |
| `key` | `string` |
| `value` | `object (Schema)` |

### DefsEntry

| JSON 表示法 |
| --- |
| ``` {   "key": string,   "value": {     object (Schema)   } } ``` |

| 欄位 | |
| --- | --- |
| `key` | `string` |
| `value` | `object (Schema)` |

### Retrieval

| JSON 表示法 |
| --- |
| ``` {   "disableAttribution": boolean,    // Union field source can be only one of the following:   "vertexAiSearch": {     object (VertexAISearch)   },   "vertexRagStore": {     object (VertexRagStore)   }   // End of list of possible types for union field source. } ``` |

| 欄位 | |
| --- | --- |
| `disableAttribution (deprecated)` | `boolean`  此項目已淘汰！  選填。 已淘汰。此選項已不再支援。 |
| Union field `source`。 擷取的來源。 `source` 只能是下列其中之一： | |
| `vertexAiSearch` | `object (VertexAISearch)`  設為使用由 Agent Platform Search 提供支援的資料來源。 |
| `vertexRagStore` | `object (VertexRagStore)`  設為使用由 Vertex RAG store 提供支援的資料來源。使用者資料是透過 VertexRagDataService 上傳。 |

### VertexAISearch

| JSON 表示法 |
| --- |
| ``` {   "datastore": string,   "engine": string,   "maxResults": integer,   "filter": string,   "dataStoreSpecs": [     {       object (DataStoreSpec)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `datastore` | `string`  選填。 完整格式的 Agent Platform Search 資料存放區資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `engine` | `string`  選填。 完整格式的 Agent Platform Search 引擎資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `maxResults` | `integer`  選填。 每次查詢要傳回的搜尋結果數量。預設值為 10。允許的最大值為 10。 |
| `filter` | `string`  選填。 要傳遞給搜尋 API 的篩選字串。 |
| `dataStoreSpecs[]` | `object (DataStoreSpec)`  定義要搜尋的特定 DataStore 以及這些資料存放區的設定的規格。僅適用於具有多個資料存放區的引擎。只有在使用引擎時才應設定此欄位。 |

### DataStoreSpec

| JSON 表示法 |
| --- |
| ``` {   "dataStore": string,   "filter": string } ``` |

| 欄位 | |
| --- | --- |
| `dataStore` | `string`  DataStore 的完整資源名稱，例如格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `filter` | `string`  選填。 篩選規格，用於篩選 data\_store 欄位指定之資料存放區中的文件。如要進一步瞭解篩選功能，請參閱[篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### VertexRagStore

| JSON 表示法 |
| --- |
| ``` {   "ragCorpora": [     string   ],   "ragResources": [     {       object (RagResource)     }   ],   "ragRetrievalConfig": {     object (RagRetrievalConfig)   },   "storeContext": boolean,    // Union field _similarity_top_k can be only one of the following:   "similarityTopK": integer   // End of list of possible types for union field _similarity_top_k.    // Union field _vector_distance_threshold can be only one of the following:   "vectorDistanceThreshold": number   // End of list of possible types for union field _vector_distance_threshold. } ``` |

| 欄位 | |
| --- | --- |
| `ragCorpora[] (deprecated)` | `string`  此項目已淘汰！  選填。 已淘汰。請改用 rag\_resources。 |
| `ragResources[]` | `object (RagResource)`  選填。 RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。日後可能會開放支援多個語料庫。 |
| `ragRetrievalConfig` | `object (RagRetrievalConfig)`  選填。 RAG 查詢的擷取設定。 |
| `storeContext` | `boolean`  選填。 目前僅支援 Gemini Multimodal Live API。在 Gemini Multimodal Live API 中，如果指定了 `store_context` 布林值，Gemini 會利用它自動記住用戶端與 Gemini 之間的互動，並在需要時擷取上下文，以擴增回應生成，供使用者進行目前與未來的互動使用。 |
| Union field `_similarity_top_k`。  `_similarity_top_k` 只能是下列其中之一： | |
| `similarityTopK (deprecated)` | `integer`  此項目已淘汰！  選填。 要從所選語料庫傳回的前 k 名結果數量。 |
| Union field `_vector_distance_threshold`。  `_vector_distance_threshold` 只能是下列其中之一： | |
| `vectorDistanceThreshold (deprecated)` | `number`  此項目已淘汰！  選填。 僅傳回向量距離小於門檻的結果。 |

### RagResource

| JSON 表示法 |
| --- |
| ``` {   "ragCorpus": string,   "ragFileIds": [     string   ] } ``` |

| 欄位 | |
| --- | --- |
| `ragCorpus` | `string`  選填。 RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds[]` | `string`  選填。 rag\_file\_id。檔案應位於 rag\_corpus 欄位中設定的同一個 rag\_corpus 內。 |

### GoogleSearch

| JSON 表示法 |
| --- |
| ``` {   "excludeDomains": [     string   ],    // Union field _blocking_confidence can be only one of the following:   "blockingConfidence": enum (PhishBlockThreshold)   // End of list of possible types for union field _blocking_confidence. } ``` |

| 欄位 | |
| --- | --- |
| `excludeDomains[]` | `string`  選填。 要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。 範例：["amazon.com", "facebook.com"]. |
| Union field `_blocking_confidence`。  `_blocking_confidence` 只能是下列其中之一： | |
| `blockingConfidence` | `enum (PhishBlockThreshold)`  選填。 可信度等級達到所選值及以上的網站，將會從搜尋結果中遭到封鎖。 |

### GoogleSearchRetrieval

| JSON 表示法 |
| --- |
| ``` {   "dynamicRetrievalConfig": {     object (DynamicRetrievalConfig)   } } ``` |

| 欄位 | |
| --- | --- |
| `dynamicRetrievalConfig` | `object (DynamicRetrievalConfig)`  指定指定來源的動態擷取設定。 |

### DynamicRetrievalConfig

| JSON 表示法 |
| --- |
| ``` {   "mode": enum (Mode),    // Union field _dynamic_threshold can be only one of the following:   "dynamicThreshold": number   // End of list of possible types for union field _dynamic_threshold. } ``` |

| 欄位 | |
| --- | --- |
| `mode` | `enum (Mode)`  動態擷取中要使用的預測器模式。 |
| Union field `_dynamic_threshold`。  `_dynamic_threshold` 只能是下列其中之一： | |
| `dynamicThreshold` | `number`  選填。 動態擷取中要使用的門檻。如果未設定，系統會使用預設值。 |

### GoogleMaps

| JSON 表示法 |
| --- |
| ``` {   "enableWidget": boolean,   "groundingTypes": {     object (GroundingTypes)   } } ``` |

| 欄位 | |
| --- | --- |
| `enableWidget (deprecated)` | `boolean`  此項目已淘汰！  選填。 已淘汰：Google 地圖情境小工具在「使用 Google 地圖接地」中的行為即將淘汰；此欄位預計移除，移除後不再有任何作用。如果設為 true，請在回應中加入小工具上下文 token。 |
| `groundingTypes` | `object (GroundingTypes)`  選填。 指定要啟用的 Google 地圖接地類型。未設定時預設為 `places`。 |

### GroundingTypes

| JSON 表示法 |
| --- |
| ``` {   "places": {     object (Places)   },   "routing": {     object (Routing)   } } ``` |

| 欄位 | |
| --- | --- |
| `places` | `object (Places)`  選填。 啟用 Google 地圖地點接地。未指定 `GroundingTypes` 時，這是預設的接地類型。 |
| `routing` | `object (Routing)`  選填。 啟用 Google 地圖路徑規劃 API 接地（ComputeRoutes 與 SearchAlongRoute）。 |

### EnterpriseWebSearch

| JSON 表示法 |
| --- |
| ``` {   "excludeDomains": [     string   ],    // Union field _blocking_confidence can be only one of the following:   "blockingConfidence": enum (PhishBlockThreshold)   // End of list of possible types for union field _blocking_confidence. } ``` |

| 欄位 | |
| --- | --- |
| `excludeDomains[]` | `string`  選填。 要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。 |
| Union field `_blocking_confidence`。  `_blocking_confidence` 只能是下列其中之一： | |
| `blockingConfidence` | `enum (PhishBlockThreshold)`  選填。 可信度等級達到所選值及以上的網站，將會從搜尋結果中遭到封鎖。 |

### ParallelAiSearch

| JSON 表示法 |
| --- |
| ``` {   "apiKey": string,   "customConfigs": {     object   } } ``` |

| 欄位 | |
| --- | --- |
| `apiKey` | `string`  選填。 ParallelAiSearch 的 API 金鑰。如果未提供 API 金鑰，系統會嘗試透過 Google Cloud Marketplace 檢查是否有有效的 Parallel.ai 訂閱，以驗證存取權。詳情請參閱 <https://docs.parallel.ai/search/search-quickstart>。 |
| `customConfigs` | `object (Struct format)`  選填。 ParallelAiSearch 的自訂設定。此欄位可用來傳遞 Parallel.ai Search API 的任何參數。請參閱 Parallel.ai 文件，瞭解可用參數的完整清單及其用法：<https://docs.parallel.ai/api-reference/search-beta/search> 目前僅可透過此欄位設定 `source_policy`、`excerpts`、`max_results`、`mode`、`fetch_policy`。例如： { "source\_policy": { "include\_domains": ["google.com", "wikipedia.org"], "exclude\_domains": ["example.com"] }, "fetch\_policy": { "max\_age\_seconds": 3600 } } |

### ComputerUse

| JSON 表示法 |
| --- |
| ``` {   "environment": enum (Environment),   "excludedPredefinedFunctions": [     string   ] } ``` |

| 欄位 | |
| --- | --- |
| `environment` | `enum (Environment)`  必填。 要操作的環境。 |
| `excludedPredefinedFunctions[]` | `string`  選填。 根據預設，[預先定義的函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions)會包含在最終的模型呼叫中。其中一部分可以明確排除，不自動加入。這有兩種用途：1. 使用更受限／不同的動作空間。2. 改善預先定義函式的定義／指示。 |

### Type

Type 包含 OpenAPI 資料類型的清單，定義請參閱 <https://swagger.io/docs/specification/data-models/data-types/>

| 列舉 | |
| --- | --- |
| `TYPE_UNSPECIFIED` | 未指定，不應使用。 |
| `STRING` | OpenAPI 字串類型 |
| `NUMBER` | OpenAPI 數字類型 |
| `INTEGER` | OpenAPI 整數類型 |
| `BOOLEAN` | OpenAPI 布林值類型 |
| `ARRAY` | OpenAPI 陣列類型 |
| `OBJECT` | OpenAPI 物件類型 |
| `NULL` | Null 類型 |

### NullValue

代表 JSON `null`。

`NullValue` 是一個哨兵值，使用只有一個值的列舉來代表 `Value` Union type的 null 值。

類型為 `NullValue` 的欄位若有 `0` 以外的任何值，都視為無效。大多數 ProtoJSON 序列化器會發出 `Value`，並將 `null_value` 設為 JSON `null`，無論整數值為何，因此往返後會得到 `0` 值。

| 列舉 | |
| --- | --- |
| `NULL_VALUE` | Null 值。 |

### PhishBlockThreshold

這些是使用者可以設定的可信度等級，可用來封鎖具有所選可信度及以上的惡意網址。如要瞭解 webrisk 的不同可信度，請參閱 <https://cloud.google.com/web-risk/docs/reference/rpc/google.cloud.webrisk.v1eap1#confidencelevel>

| 列舉 | |
| --- | --- |
| `PHISH_BLOCK_THRESHOLD_UNSPECIFIED` | 預設為未指定。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖可信度為 Low 及以上且有風險的網址。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖可信度為 Medium 及以上且有風險的網址。 |
| `BLOCK_HIGH_AND_ABOVE` | 封鎖可信度為 High 及以上且有風險的網址。 |
| `BLOCK_HIGHER_AND_ABOVE` | 封鎖可信度為 Higher 及以上且有風險的網址。 |
| `BLOCK_VERY_HIGH_AND_ABOVE` | 封鎖可信度為 Very high 及以上且有風險的網址。 |
| `BLOCK_ONLY_EXTREMELY_HIGH` | 封鎖可信度為 Extremely high 且有風險的網址。 |

### Mode

動態擷取中要使用的預測器模式。

| 列舉 | |
| --- | --- |
| `MODE_UNSPECIFIED` | 一律觸發擷取。 |
| `MODE_DYNAMIC` | 僅在系統判定有必要時才執行擷取。 |

### Environment

代表要操作的環境，例如網頁瀏覽器。

| 列舉 | |
| --- | --- |
| `ENVIRONMENT_UNSPECIFIED` | 預設為瀏覽器。 |
| `ENVIRONMENT_BROWSER` | 在網頁瀏覽器中操作。 |

## 輸出結構描述

`VertexRagService.AskContexts` 的回應訊息。

### AskContextsResponse

| JSON 表示法 |
| --- |
| ``` {   "response": string,   "contexts": {     object (RagContexts)   } } ``` |

| 欄位 | |
| --- | --- |
| `response` | `string`  擷取回應。 |
| `contexts` | `object (RagContexts)`  查詢的上下文。 |

### RagContexts

| JSON 表示法 |
| --- |
| ``` {   "contexts": [     {       object (Context)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `contexts[]` | `object (Context)`  其所有上下文。 |

### Context

| JSON 表示法 |
| --- |
| ``` {   "sourceUri": string,   "sourceDisplayName": string,   "text": string,   "distance": number,   "sparseDistance": number,   "chunk": {     object (RagChunk)   },    // Union field _score can be only one of the following:   "score": number   // End of list of possible types for union field _score. } ``` |

| 欄位 | |
| --- | --- |
| `sourceUri` | `string`  如果檔案是從 Cloud Storage 或 Google Drive 匯入，source\_uri 會是 Cloud Storage 或 Google Drive 中的原始檔案 URI；如果檔案是上傳的，source\_uri 會是檔案顯示名稱。 |
| `sourceDisplayName` | `string`  檔案顯示名稱。 |
| `text` | `string`  文字區塊。 |
| `distance (deprecated)` | `number`  此項目已淘汰！  查詢密集嵌入向量與上下文文字向量之間的距離。 |
| `sparseDistance (deprecated)` | `number`  此項目已淘汰！  查詢稀疏嵌入向量與上下文文字向量之間的距離。 |
| `chunk` | `object (RagChunk)`  擷取區塊的上下文。 |
| Union field `_score`。  `_score` 只能是下列其中之一： | |
| `score` | `number`  根據底層向量資料庫與所選的度量類型，分數可以是查詢與上下文之間的距離或相似度，其範圍取決於度量類型。例如，如果度量類型為 COSINE\_DISTANCE，分數代表查詢與上下文之間的距離。距離越大，上下文與查詢的相關性越低。範圍為 [0, 2]，0 表示最相關，2 表示最不相關。 |

### RagChunk

| JSON 表示法 |
| --- |
| ``` {   "text": string,   "fileId": string,   "chunkId": string,    // Union field _page_span can be only one of the following:   "pageSpan": {     object (PageSpan)   }   // End of list of possible types for union field _page_span. } ``` |

| 欄位 | |
| --- | --- |
| `text` | `string`  區塊的內容。 |
| `fileId` | `string`  區塊所屬檔案的 ID。 |
| `chunkId` | `string`  區塊的 ID。 |
| Union field `_page_span`。  `_page_span` 只能是下列其中之一： | |
| `pageSpan` | `object (PageSpan)`  如果有填入，代表區塊在文件中的開始與結束位置。 |

### PageSpan

| JSON 表示法 |
| --- |
| ``` {   "firstPage": integer,   "lastPage": integer } ``` |

| 欄位 | |
| --- | --- |
| `firstPage` | `integer`  區塊在文件中開始的頁面。包含該頁。從 1 開始編號。 |
| `lastPage` | `integer`  區塊在文件中結束的頁面。包含該頁。從 1 開始編號。 |

### 工具註解

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌




提供意見回饋
