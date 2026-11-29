---
title: "CachedContent"
original_title: "CachedContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents"
lastmod: "2026-11-03T20:07:38+00:00"
---

## 資源：CachedContent

一種用於 LLM 查詢的資源，讓使用者明確指定要快取的內容與快取方式。
欄位 `name` `string` 不可變更。識別碼。伺服器產生的快取內容資源名稱 格式：projects/{project}/locations/{location}/cachedContents/{cachedContent}
`displayName` `string` 選填。不可變更。使用者為快取內容產生的有意義顯示名稱。
`model` `string` 不可變更。快取內容要使用的 `Model` 名稱。目前僅支援已發布的 Gemini 基礎模型，格式為 projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}
`systemInstruction` ``object (`Content`)`` 選填。僅供輸入。不可變更。開發人員設定的系統指令。目前僅支援文字
`contents[]` ``object (`Content`)`` 選填。僅供輸入。不可變更。要快取的內容
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Tool`)`` 選填。僅供輸入。不可變更。模型可用來產生下一個回應的 `Tools` 清單
`toolConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ToolConfig`)`` 選填。僅供輸入。不可變更。工具設定。此設定適用於所有工具
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。快取項目的建立時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。快取項目上次更新的時間（UTC 時間）。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`usageMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#UsageMetadata`)`` 僅供輸出。快取內容的使用情形中繼資料。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 僅供輸入。不可變更。`CachedContent` 的客戶自控加密金鑰規格。如果已設定，這個 `CachedContent` 及其所有子資源都將由這個金鑰保護。
`expiration` `Union type` 快取內容的到期時間。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 此資源視為到期的時間戳記。無論輸入傳送了什麼內容，輸出時*一律*會提供此欄位。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 僅供輸入。此資源的 TTL。到期時間的計算方式為：現在時間 + TTL。

以秒為單位的持續時間，最多九位小數位數，以 '`s`' 結尾。範例：`"3.5s"`.
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "model": string, "systemInstruction": { object (`Content`) }, "contents": [ { object (`Content`) } ], "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Tool`) } ], "toolConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ToolConfig`) }, "createTime": string, "updateTime": string, "usageMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#UsageMetadata`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, // expiration "expireTime": string, "ttl": string // Union type } ``` |

## Tool

模型可用來產生回應的工具詳細資訊。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。Tool 物件應只包含一種 Tool 類型（例如 FunctionDeclaration、Retrieval 或 GoogleSearchRetrieval）。
欄位 `functionDeclarations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#FunctionDeclaration`)`` 選填。函式工具類型。要隨目前的使用者查詢一起傳遞給模型的一或多個函式宣告。模型可能會在回應中填入 `FunctionCall`，藉此決定要呼叫其中一部分函式。使用者應在下一個回合中，為每次函式呼叫提供 `FunctionResponse`。模型會根據函式回應，產生最終回應給使用者。最多可提供 512 個函式宣告。
`retrieval` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Retrieval`)`` 選填。擷取工具類型。系統一律會執行提供的擷取工具，以取得外部知識來回答提示詞。擷取結果會提供給模型以進行生成。
`googleSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleSearch`)`` 選填。GoogleSearch 工具類型。在 Model 中支援 Google 搜尋的工具。由 Google 提供技術支援。
`googleSearchRetrieval
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleSearchRetrieval`)``

> [!WARNING]
> 選填。`google_search_retrieval` 欄位已淘汰。請改用 `google_search`。此欄位適用於 Gemini 1.5 模型；`google_search` 適用於 Gemini 2.0 及更新的模型。

選填。由 Google 搜尋提供技術支援的專門擷取工具。
`googleMaps` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleMaps`)`` 選填。GoogleMaps 工具類型。在 Model 中支援 Google 地圖的工具。
`enterpriseWebSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#EnterpriseWebSearch`)`` 選填。支援搜尋公開網路資料的工具，由 Agent Platform Search 提供技術支援並符合 Sec4 合規要求。
`parallelAiSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ParallelAiSearch`)`` 選填。如果指定，Agent Platform 將使用 Parallel.ai 搜尋資訊以回答使用者查詢。搜尋結果將以 Parallel.ai 進行接地，並提供給模型以產生回應
`exaAiSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ExaAiSearch`)`` 選填。使用 Exa.ai 搜尋資訊以回答使用者查詢。搜尋結果將以 Exa.ai 進行接地，並提供給模型以產生回應
`codeExecution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#CodeExecution`)`` 選填。CodeExecution 工具類型。讓模型可在生成過程中執行程式碼。
`urlContext` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#UrlContext`)`` 選填。支援網址內容擷取的工具。
`computerUse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ComputerUse`)`` 選填。支援模型直接與電腦互動的工具。如果啟用，會自動填入電腦使用專用的函式宣告。

| JSON 表示法 |
|---|
| ``` { "functionDeclarations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#FunctionDeclaration`) } ], "retrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Retrieval`) }, "googleSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleSearch`) }, "googleSearchRetrieval": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleSearchRetrieval`) }, "googleMaps": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#GoogleMaps`) }, "enterpriseWebSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#EnterpriseWebSearch`) }, "parallelAiSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ParallelAiSearch`) }, "exaAiSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ExaAiSearch`) }, "codeExecution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#CodeExecution`) }, "urlContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#UrlContext`) }, "computerUse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#ComputerUse`) } } ``` |

## FunctionDeclaration

依 [OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)定義的函式宣告結構化表示法。此宣告包含函式名稱、說明、參數與回應類型。此 FunctionDeclaration 代表一段程式碼，可由模型做為 `Tool` 使用，並由用戶端執行。
欄位 `name` `string` 必填。要呼叫的函式名稱。必須以字母或底線開頭。只能使用 a-z、A-Z、0-9，或包含底線、點號、冒號與破折號，長度上限為 128。
`description` `string` 選填。函式的說明與用途。模型會據此決定如何呼叫函式、以及是否呼叫函式。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`)`` 選填。以 JSON Schema 物件格式描述此函式的參數。對應 Open API 3.03 參數物件。string 鍵：參數名稱。參數名稱區分大小寫。Schema 值：定義參數所用類型的 Schema。沒有參數的函式可不設定此欄位。參數名稱必須以字母或底線開頭，且只能包含 a-z、A-Z、0-9 或底線，長度上限為 64。包含 1 個必填參數與 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1
`parametersJsonSchema` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式描述函式的參數。Schema 必須描述一個物件，其屬性即為函式的參數。例如：

    {
      "type": "object",
      "properties": {
        "name": { "type": "string" },
        "age": { "type": "integer" }
      },
      "additionalProperties": false,
      "required": ["name", "age"],
      "propertyOrdering": ["name", "age"]
    }

此欄位與 `parameters` 互斥。
`response` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`)`` 選填。以 JSON Schema 格式描述此函式的輸出。對應 Open API 3.03 回應物件。Schema 定義函式回應值所用的類型。
`responseJsonSchema` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式描述此函式的輸出。Schema 指定的值即為函式的回應值。

此欄位與 `response` 互斥。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) }, "parametersJsonSchema": value, "response": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema`) }, "responseJsonSchema": value } ``` |

## Retrieval

定義模型可呼叫以存取外部知識的擷取工具。
欄位 `disableAttribution
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。已淘汰。此選項已不再支援。
`source` `Union type` 擷取的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vertexAiSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#VertexAISearch`)`` 設定為使用由 Agent Platform Search 提供技術支援的資料來源。
`vertexRagStore` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#VertexRagStore`)`` 設定為使用由 Vertex RAG store 提供技術支援的資料來源。使用者資料是透過 VertexRagDataService 上傳。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "disableAttribution": boolean, // source "vertexAiSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#VertexAISearch`) }, "vertexRagStore": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#VertexRagStore`) } // Union type } ``` |

## VertexAISearch

從 Agent Platform Search 資料存放區或引擎擷取資料以進行接地。datastore 與 engine 互斥。請參閱 <https://cloud.google.com/products/agent-builder>
欄位 `datastore` `string` 選填。完整限定的 Agent Platform Search 資料存放區資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
`engine` `string` 選填。完整限定的 Agent Platform Search 引擎資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`
`maxResults` `integer` 選填。每個查詢要傳回的搜尋結果數量。預設值為 10。允許的最大值為 10。
`filter` `string` 選填。要傳遞給搜尋 API 的篩選字串。
`dataStoreSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#DataStoreSpec`)`` 定義要搜尋的特定 DataStore 及其設定的規格。僅適用於具有多個資料存放區的引擎。只有在使用 engine 時才應設定。

| JSON 表示法 |
|---|
| ``` { "datastore": string, "engine": string, "maxResults": integer, "filter": string, "dataStoreSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#DataStoreSpec`) } ] } ``` |

## DataStoreSpec

定義引擎內要在搜尋呼叫中篩選的資料存放區及其設定。詳情請參閱 <https://cloud.google.com/generative-ai-app-builder/docs/reference/rpc/google.cloud.discoveryengine.v1#datastorespec>
欄位 `dataStore` `string` DataStore 的完整資源名稱，例如格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
`filter` `string` 選填。用來篩選 dataStore 欄位所指定資料存放區中文件的篩選規格。如需更多篩選資訊，請參閱[篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata)

| JSON 表示法 |
|---|
| ``` { "dataStore": string, "filter": string } ``` |

## VertexRagStore

從 Vertex RAG Store 擷取資料以進行接地。
欄位 `ragResources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagResource`)`` 選填。RAG 來源的表示法。可用來只指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。未來可能會開放支援多個語料庫。
`ragRetrievalConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagRetrievalConfig`)`` 選填。RAG 查詢的擷取設定。
`similarityTopK
(deprecated)` `integer`

> [!WARNING]
> This item is deprecated!

選填。要從選取的語料庫傳回的前 k 個結果數量。
`vectorDistanceThreshold
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

選填。僅傳回向量距離小於臨界值的結果。

| JSON 表示法 |
|---|
| ``` { "ragResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagResource`) } ], "ragRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RagRetrievalConfig`) }, "similarityTopK": integer, "vectorDistanceThreshold": number } ``` |

## RagResource

RAG 資源的定義。
欄位 `ragCorpus` `string` 選填。RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`
`ragFileIds[]` `string` 選填。ragFileId。檔案應位於 ragCorpus 欄位中設定的同一個 ragCorpus。

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

## RagRetrievalConfig

指定內容擷取設定。
欄位 `topK` `integer` 選填。要擷取的內容數量。
`filter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Filter`)`` 選填。篩選設定。
`ranking` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Ranking`)`` 選填。排序與重新排序設定。

| JSON 表示法 |
|---|
| ``` { "topK": integer, "filter": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Filter`) }, "ranking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Ranking`) } } ``` |

## Filter

篩選設定。
欄位 `metadataFilter` `string` 選填。用於中繼資料篩選的字串。
`vector_db_threshold` `Union type` 根據向量距離或向量相似度，篩選從向量資料庫擷取的內容。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vectorDistanceThreshold` `number` 選填。僅傳回向量距離小於臨界值的內容。
`vectorSimilarityThreshold` `number` 選填。僅傳回向量相似度大於臨界值的內容。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "metadataFilter": string, // vector_db_threshold "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // Union type } ``` |

## Ranking

排序與重新排序設定。
欄位 `ranking_config` `Union type` 排序的設定選項。目前僅支援 Rank Service。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rankService` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RankService`)`` 選填。Rank 服務的設定。
`llmRanker` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#LlmRanker`)`` 選填。LlmRanker 的設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // ranking_config "rankService": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RankService`) }, "llmRanker": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#LlmRanker`) } // Union type } ``` |

## RankService

Rank 服務的設定。
欄位 `modelName` `string` 選填。排序服務的模型名稱。格式：`semantic-ranker-512@latest`

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## LlmRanker

LlmRanker 的設定。
欄位 `modelName` `string` 選填。用於排序的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models).

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## GoogleSearch

GoogleSearch 工具類型。在 Model 中支援 Google 搜尋的工具。由 Google 提供技術支援。
欄位 `excludeDomains[]` `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。範例：\["amazon.com", "facebook.com"\]。
`blockingConfidence` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#PhishBlockThreshold`)`` 選填。信心水準達到所選值 \& 以上的網站，將會從搜尋結果中封鎖。

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], "blockingConfidence": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#PhishBlockThreshold`) } ``` |

## PhishBlockThreshold

以下是使用者可設定、用來封鎖達到所選信心水準及以上的惡意網址的可用信心水準。如需了解 Web Risk 的不同信心水準，請參閱 <https://cloud.google.com/web-risk/docs/reference/rpc/google.cloud.webrisk.v1eap1#confidencelevel>

| 列舉 ||
|---|---|
| `PHISH_BLOCK_THRESHOLD_UNSPECIFIED` | 預設為未指定。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖信心水準為 Low 及以上且具有風險的網址。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖信心水準為 Medium 及以上且具有風險的網址。 |
| `BLOCK_HIGH_AND_ABOVE` | 封鎖信心水準為 High 及以上且具有風險的網址。 |
| `BLOCK_HIGHER_AND_ABOVE` | 封鎖信心水準為 Higher 及以上且具有風險的網址。 |
| `BLOCK_VERY_HIGH_AND_ABOVE` | 封鎖信心水準為 Very high 及以上且具有風險的網址。 |
| `BLOCK_ONLY_EXTREMELY_HIGH` | 僅封鎖信心水準為 Extremely high 且具有風險的網址。 |

## GoogleSearchRetrieval

擷取公開網路資料以進行接地的工具，由 Google 提供技術支援。
欄位 `dynamicRetrievalConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#DynamicRetrievalConfig`)`` 指定給定來源的動態擷取設定。

| JSON 表示法 |
|---|
| ``` { "dynamicRetrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#DynamicRetrievalConfig`) } } ``` |

## DynamicRetrievalConfig

描述自訂動態擷取的選項。
欄位 `mode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Mode`)`` 動態擷取中要使用的預測器模式。
`dynamicThreshold` `number` 選填。動態擷取要使用的臨界值。如果未設定，將使用系統預設值。

| JSON 表示法 |
|---|
| ``` { "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Mode`), "dynamicThreshold": number } ``` |

## Mode

動態擷取中要使用的預測器模式。

| 列舉 ||
|---|---|
| `MODE_UNSPECIFIED` | 一律觸發擷取。 |
| `MODE_DYNAMIC` | 僅在系統判斷有必要時才執行擷取。 |

## GoogleMaps

擷取公開地圖資料以進行接地的工具，由 Google 提供技術支援。
欄位 `enableWidget
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。已淘汰：Grounding with Google Maps 中的 Google 地圖情境小工具行為正在淘汰中；此欄位計畫移除，移除後不再具有任何作用。

如果為 true，請在回應中包含小工具內容 token。

| JSON 表示法 |
|---|
| ``` { "enableWidget": boolean } ``` |

## EnterpriseWebSearch

搜尋公開網路資料的工具，由 Agent Platform Search 提供技術支援並符合 Sec4 合規要求。
欄位 `excludeDomains[]` `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。
`blockingConfidence` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#PhishBlockThreshold`)`` 選填。信心水準達到所選值 \& 以上的網站，將會從搜尋結果中封鎖。

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], "blockingConfidence": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#PhishBlockThreshold`) } ``` |

## ParallelAiSearch

ParallelAiSearch 工具類型。使用 Parallel.ai 搜尋引擎進行接地的工具。
欄位 `apiKey` `string` 選填。ParallelAiSearch 的 API 金鑰。如果未提供 API 金鑰，系統會嘗試透過 Google Cloud Marketplace 檢查是否有有效的 Parallel.ai 訂閱，以驗證存取權。詳情請參閱 <https://docs.parallel.ai/search/search-quickstart>。
`customConfigs` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。ParallelAiSearch 的自訂設定。此欄位可用來傳遞 Parallel.ai Search API 的任何參數。如需可用參數的完整清單與用法，請參閱 Parallel.ai 文件：<https://docs.parallel.ai/api-reference/search-beta/search> 目前只有 `source_policy`、`excerpts`、`maxResults`、`mode`、`fetch_policy` 可透過這個欄位設定。例如：{ "source_policy": { "include_domains": \["google.com", "wikipedia.org"\], "excludeDomains": \["example.com"\] }, "fetch_policy": { "max_age_seconds": 3600 } }

| JSON 表示法 |
|---|
| ``` { "apiKey": string, "customConfigs": { object } } ``` |

## ExaAiSearch

ExaAiSearch 工具類型。使用 Exa.ai 搜尋引擎進行接地的工具。
欄位 `apiKey` `string` 必填。ExaAiSearch 的 API 金鑰。
`customConfigs` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。此欄位可用來傳遞 Exa.ai Search API 的任何參數。

| JSON 表示法 |
|---|
| ``` { "apiKey": string, "customConfigs": { object } } ``` |

## CodeExecution

此類型沒有欄位。
執行模型產生的程式碼，並自動將結果傳回模型的工具。

另請參閱 `ExecutableCode` 與 `CodeExecutionResult`，兩者分別是此工具的輸入與輸出。

## UrlContext

此類型沒有欄位。
支援網址內容的工具。

## ComputerUse

可讓模型直接與電腦環境互動的工具。
欄位 `environment` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Environment`)`` 必填。電腦使用工具運作的目標環境。
`excludedPredefinedFunctions[]` `string` 選填。要從模型呼叫中明確排除的預定義函式清單。預設會包含[預定義函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions)。排除函式可限制動作空間，或為預定義函式提供自訂定義。

| JSON 表示法 |
|---|
| ``` { "environment": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Environment`), "excludedPredefinedFunctions": [ string ] } ``` |

## Environment

電腦使用工具運作的環境。

| 列舉 ||
|---|---|
| `ENVIRONMENT_UNSPECIFIED` | 環境未指定。 |
| `ENVIRONMENT_BROWSER` | 工具在網頁瀏覽器中運作。 |

## ToolConfig

工具設定。此設定適用於要求中提供的所有工具。
欄位 `functionCallingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#FunctionCallingConfig`)`` 選填。函式呼叫設定。
`retrievalConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RetrievalConfig`)`` 選填。擷取設定。

| JSON 表示法 |
|---|
| ``` { "functionCallingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#FunctionCallingConfig`) }, "retrievalConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#RetrievalConfig`) } } ``` |

## FunctionCallingConfig

函式呼叫設定。
欄位 `mode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Mode_1`)`` 選填。函式呼叫模式。
`allowedFunctionNames[]` `string` 選填。要呼叫的函式名稱。僅在 Mode 為 ANY 時設定。函式名稱應符合 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#FunctionDeclaration.FIELDS.name`.將模式設為 ANY 時，模型會從提供的函式名稱集合中預測一個函式呼叫。
`streamFunctionCallArguments` `boolean` 選填。設為 true 時，單一函式呼叫的引數會以多個部分／內容／回應串流輸出。部分參數結果會在 `FunctionCall.partial_args` 欄位中傳回。

| JSON 表示法 |
|---|
| ``` { "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#Mode_1`), "allowedFunctionNames": [ string ], "streamFunctionCallArguments": boolean } ``` |

## Mode

函式呼叫模式。

| 列舉 ||
|---|---|
| `MODE_UNSPECIFIED` | 未指定的函式呼叫模式。不應使用此值。 |
| `AUTO` | 預設模型行為，模型會決定要預測函式呼叫或自然語言回應。 |
| `ANY` | 模型僅能預測函式呼叫。如果已設定 "allowedFunctionNames"，預測的函式呼叫將限於 "allowedFunctionNames" 中的任一個，否則預測的函式呼叫將是提供的 "functionDeclarations" 中的任一個。 |
| `NONE` | 模型不會預測任何函式呼叫。模型行為與未傳遞任何函式宣告時相同。 |
| `VALIDATED` | 模型僅能預測函式呼叫或自然語言回應。如果已設定 "allowedFunctionNames"，預測的函式呼叫將限於 "allowedFunctionNames" 中的任一個，否則預測的函式呼叫將是提供的 "functionDeclarations" 中的任一個。 |

## RetrievalConfig

擷取設定。
欄位 `latLng` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#LatLng`)`` 使用者的位置。
`languageCode` `string` 使用者的語言代碼。

| JSON 表示法 |
|---|
| ``` { "latLng": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#LatLng`) }, "languageCode": string } ``` |

## UsageMetadata

快取內容的使用情形中繼資料。
欄位 `totalTokenCount` `integer` 快取內容耗用的 token 總數。
`textCount` `integer` 文字字元數。
`imageCount` `integer` 圖片數量。
`videoDurationSeconds` `integer` 影片長度（以秒為單位）。
`audioDurationSeconds` `integer` 音訊長度（以秒為單位）。

| JSON 表示法 |
|---|
| ``` { "totalTokenCount": integer, "textCount": integer, "imageCount": integer, "videoDurationSeconds": integer, "audioDurationSeconds": integer } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/create` | 建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/delete` | 刪除快取內容 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/get` | 取得快取內容設定 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/list` | 列出專案中的快取內容 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/patch` | 更新快取內容設定 |