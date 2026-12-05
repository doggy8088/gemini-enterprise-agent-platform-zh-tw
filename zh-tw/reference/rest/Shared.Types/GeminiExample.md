---
title: "GeminiExample"
original_title: "GeminiExample"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample"
lastmod: "2026-12-02T17:02:43+00:00"
---

Vertex Multimodal 資料集所使用的 Gemini 範例格式。
欄位 `model` `string` 選填。要使用的發布者模型或微調模型端點完整名稱。

發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*`

微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`
`contents[]` ``object (`Content`)`` 必要。目前與模型對話的內容。

對於單輪查詢，這是單一執行個體。對於多輪查詢，這是重複欄位，包含對話記錄與最新請求。
`cachedContent` `string` 選填。用作提供預測所需上下文的快取內容名稱。注意：僅用於明確快取，使用者可以控制快取內容（例如要快取哪些內容），並享有保證的成本節省。格式：`projects/{project}/locations/{location}/cachedContents/{cachedContent}`
`tools[]` ``object (`Tool`)`` 選填。模型可用來產生下一個回應的 `Tools` 清單。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。
`toolConfig` ``object (`ToolConfig`)`` 選填。工具設定。此設定供請求中提供的所有工具共用。
`labels` `map (key: string, value: string)` 選填。請求的使用者定義中繼資料標籤。僅用於計費與報表。

標籤鍵與值的長度不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。
`safetySettings[]` ``object (`SafetySetting`)`` 選填。每個請求用於封鎖不安全內容的設定。套用於 GenerateContentResponse.candidates。
`modelArmorConfig` ``object (`ModelArmorConfig`)`` 選填。使用 Model Armor 服務進行提示詞與回應清理的設定。若有提供，則不得提供 safetySettings。
`generationConfig` ``object (`GenerationConfig`)`` 選填。產生內容的設定。
`systemInstruction` ``object (`Content`)`` 選填。使用者提供給模型的系統指示。注意：各部分應僅使用文字，且每個部分中的內容會各自成為獨立段落。

| JSON representation |
|---|
| ``` { "model": string, "contents": [ { object (`Content`) } ], "cachedContent": string, "tools": [ { object (`Tool`) } ], "toolConfig": { object (`ToolConfig`) }, "labels": { string: string, ... }, "safetySettings": [ { object (`SafetySetting`) } ], "modelArmorConfig": { object (`ModelArmorConfig`) }, "generationConfig": { object (`GenerationConfig`) }, "systemInstruction": { object (`Content`) } } ``` |

## Tool

模型可用來產生回應的工具詳細資料。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。Tool 物件應只包含一種類型的 Tool（例如 FunctionDeclaration、Retrieval 或 GoogleSearchRetrieval）。
欄位 `functionDeclarations[]` ``object (`FunctionDeclaration`)`` 選填。函式工具類型。要隨目前使用者查詢一併傳遞給模型的一或多個函式宣告。模型可能會在回應中填入 `FunctionCall`，決定呼叫其中一部分函式。使用者應在下一輪為每次函式呼叫提供 `FunctionResponse`。模型會根據函式回應，產生最終回應傳回給使用者。最多可提供 512 個函式宣告。
`retrieval` ``object (`Retrieval`)`` 選填。擷取工具類型。系統一定會執行提供的擷取工具，以取得外部知識來回答提示詞。擷取結果會呈現給模型以產生內容。
`googleSearch` ``object (`GoogleSearch`)`` 選填。GoogleSearch 工具類型。支援在模型中使用 Google 搜尋的工具。由 Google 支援。
`googleSearchRetrieval
(deprecated)` ``object (`GoogleSearchRetrieval`)``

> [!WARNING]
> Optional. The `google_search_retrieval` field is deprecated. Use `google_search` instead. This field is for use with Gemini 1.5 models; `google_search` is used for Gemini 2.0 and newer models.

選填。由 Google 搜尋支援的專門擷取工具。
`googleMaps` ``object (`GoogleMaps`)`` 選填。GoogleMaps 工具類型。支援在模型中使用 Google 地圖的工具。
`enterpriseWebSearch` ``object (`EnterpriseWebSearch`)`` 選填。支援搜尋公開網路資料的工具，由 Agent Platform Search 支援並符合 Sec4 規範。
`parallelAiSearch` ``object (`ParallelAiSearch`)`` 選填。若有指定，Agent Platform 會使用 Parallel.ai 搜尋資訊以回答使用者查詢。搜尋結果會以 Parallel.ai 接地，並呈現給模型以產生回應
`exaAiSearch` ``object (`ExaAiSearch`)`` 選填。使用 Exa.ai 搜尋資訊以回答使用者查詢。搜尋結果會以 Exa.ai 接地，並呈現給模型以產生回應
`codeExecution` ``object (`CodeExecution`)`` 選填。CodeExecution 工具類型。可讓模型在產生內容的過程中執行程式碼。
`urlContext` ``object (`UrlContext`)`` 選填。支援 URL 上下文擷取的工具。
`computerUse` ``object (`ComputerUse`)`` 選填。支援模型直接與電腦互動的工具。若啟用，會自動填入電腦使用專用的 Function Declaration。

| JSON representation |
|---|
| ``` { "functionDeclarations": [ { object (`FunctionDeclaration`) } ], "retrieval": { object (`Retrieval`) }, "googleSearch": { object (`GoogleSearch`) }, "googleSearchRetrieval": { object (`GoogleSearchRetrieval`) }, "googleMaps": { object (`GoogleMaps`) }, "enterpriseWebSearch": { object (`EnterpriseWebSearch`) }, "parallelAiSearch": { object (`ParallelAiSearch`) }, "exaAiSearch": { object (`ExaAiSearch`) }, "codeExecution": { object (`CodeExecution`) }, "urlContext": { object (`UrlContext`) }, "computerUse": { object (`ComputerUse`) } } ``` |

## Retrieval

定義模型可呼叫以存取外部知識的擷取工具。
欄位 `disableAttribution
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。已淘汰。此選項已不再支援。
`source` `Union type` 擷取的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vertexAiSearch` ``object (`VertexAISearch`)`` 設為使用由 Agent Platform Search 支援的資料來源。
`vertexRagStore` ``object (`VertexRagStore`)`` 設為使用由 Vertex RAG store 支援的資料來源。使用者資料是透過 VertexRagDataService 上傳。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "disableAttribution": boolean, // source "vertexAiSearch": { object (`VertexAISearch`) }, "vertexRagStore": { object (`VertexRagStore`) } // Union type } ``` |

## VertexAISearch

從 Agent Platform Search 資料存放區或引擎擷取資料以進行接地。datastore 與 engine 互斥。請參閱 <https://cloud.google.com/products/agent-builder>
欄位 `datastore` `string` 選填。完整限定的 Agent Platform Search 資料存放區資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
`engine` `string` 選填。完整限定的 Agent Platform Search 引擎資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`
`maxResults` `integer` 選填。每個查詢要傳回的搜尋結果數量。預設值為 10。maximumm 允許值為 10。
`filter` `string` 選填。要傳遞給搜尋 API 的篩選字串。
`dataStoreSpecs[]` ``object (`DataStoreSpec`)`` 定義要搜尋的特定 DataStore 及其設定的規格。僅適用於具有多個資料存放區的引擎。只有在使用 engine 時才應設定。

| JSON representation |
|---|
| ``` { "datastore": string, "engine": string, "maxResults": integer, "filter": string, "dataStoreSpecs": [ { object (`DataStoreSpec`) } ] } ``` |

## DataStoreSpec

定義要在搜尋呼叫中篩選的引擎內資料存放區及其設定。如需更多資訊，請參閱 <https://cloud.google.com/generative-ai-app-builder/docs/reference/rpc/google.cloud.discoveryengine.v1#datastorespec>
欄位 `dataStore` `string` DataStore 的完整資源名稱，例如格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}`
`filter` `string` 選填。篩選規格，用於篩選 dataStore 欄位所指定資料存放區中的文件。如需更多篩選資訊，請參閱[篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata)

| JSON representation |
|---|
| ``` { "dataStore": string, "filter": string } ``` |

## VertexRagStore

從 Vertex RAG Store 擷取資料以進行接地。
欄位 `ragCorpora[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。已淘汰。請改用 ragResources。
`ragResources[]` ``object (`RagResource`)`` 選填。RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。未來可能會開放多語料庫支援。
`ragRetrievalConfig` ``object (`RagRetrievalConfig`)`` 選填。RAG 查詢的擷取設定。
`storeContext` `boolean` 選填。目前僅支援 Gemini Multimodal Live API。

在 Gemini Multimodal Live API 中，若指定 `storeContext` bool，Gemini 會利用它自動記住用戶端與 Gemini 之間的互動，並在需要時擷取上下文，以增強針對使用者目前與未來互動的回應產生。
`similarityTopK
(deprecated)` `integer`

> [!WARNING]
> This item is deprecated!

選填。要從所選語料庫傳回的前 k 個結果數量。
`vectorDistanceThreshold
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

選填。僅傳回向量距離小於閾值的結果。

| JSON representation |
|---|
| ``` { "ragCorpora": [ string ], "ragResources": [ { object (`RagResource`) } ], "ragRetrievalConfig": { object (`RagRetrievalConfig`) }, "storeContext": boolean, "similarityTopK": integer, "vectorDistanceThreshold": number } ``` |

## RagResource

RAG 資源的定義。
欄位 `ragCorpus` `string` 選填。RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`
`ragFileIds[]` `string` 選填。ragFileId。檔案應位於 ragCorpus 欄位中設定的同一個 ragCorpus。

| JSON representation |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

## RagRetrievalConfig

指定上下文擷取設定。
欄位 `topK` `integer` 選填。要擷取的上下文數量。
`hybridSearch` ``object (`HybridSearch`)`` 選填。混合式搜尋的設定。
`filter` ``object (`Filter`)`` 選填。篩選器的設定。
`ranking` ``object (`Ranking`)`` 選填。排序與重新排序的設定。

| JSON representation |
|---|
| ``` { "topK": integer, "hybridSearch": { object (`HybridSearch`) }, "filter": { object (`Filter`) }, "ranking": { object (`Ranking`) } } ``` |

## HybridSearch

混合式搜尋的設定。
欄位 `alpha` `number` 選填。Alpha 值控制密集向量搜尋結果與稀疏向量搜尋結果之間的權重。範圍為 \[0, 1\]，其中 0 表示僅使用稀疏向量搜尋，1 表示僅使用密集向量搜尋。預設值為 0.5，可均衡密集與稀疏向量搜尋。

| JSON representation |
|---|
| ``` { "alpha": number } ``` |

## Filter

篩選器的設定。
欄位 `metadataFilter` `string` 選填。用於中繼資料篩選的字串。
`vector_db_threshold` `Union type` 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vectorDistanceThreshold` `number` 選填。僅傳回向量距離小於閾值的上下文。
`vectorSimilarityThreshold` `number` 選填。僅傳回向量相似度大於閾值的上下文。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "metadataFilter": string, // vector_db_threshold "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // Union type } ``` |

## Ranking

排序與重新排序的設定。
欄位 `ranking_config` `Union type` 排序的設定選項。目前僅支援 Rank Service。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rankService` ``object (`RankService`)`` 選填。Rank 服務的設定。
`llmRanker` ``object (`LlmRanker`)`` 選填。LlmRanker 的設定。
互斥欄位結束。

| JSON representation |
|---|
| ``` { // ranking_config "rankService": { object (`RankService`) }, "llmRanker": { object (`LlmRanker`) } // Union type } ``` |

## RankService

Rank 服務的設定。
欄位 `modelName` `string` 選填。Rank 服務的模型名稱。格式：`semantic-ranker-512@latest`

| JSON representation |
|---|
| ``` { "modelName": string } ``` |

## LlmRanker

LlmRanker 的設定。
欄位 `modelName` `string` 選填。用於排序的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models)。

| JSON representation |
|---|
| ``` { "modelName": string } ``` |

## GoogleSearch

GoogleSearch 工具類型。支援在模型中使用 Google 搜尋的工具。由 Google 支援。
欄位 `excludeDomains[]` `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。例如：\["amazon.com", "facebook.com"\]。
`blockingConfidence` ``enum (`PhishBlockThreshold`)`` 選填。可信度達所選等級 \& 以上的網站會從搜尋結果中遭到封鎖。

| JSON representation |
|---|
| ``` { "excludeDomains": [ string ], "blockingConfidence": enum (`PhishBlockThreshold`) } ``` |

## GoogleSearchRetrieval

由 Google 支援、用於擷取公開網路資料以進行接地的工具。
欄位 `dynamicRetrievalConfig` ``object (`DynamicRetrievalConfig`)`` 指定給定來源的動態擷取設定。

| JSON representation |
|---|
| ``` { "dynamicRetrievalConfig": { object (`DynamicRetrievalConfig`) } } ``` |

## GoogleMaps

由 Google 支援、用於擷取公開地圖資料以進行接地的工具。
欄位 `enableWidget
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

選填。已淘汰：Grounding with Google Maps 中的 Google 地圖上下文小工具行為即將淘汰；此欄位計畫移除，移除後不再有任何作用。

若為 true，請在回應中加入小工具上下文 token。

| JSON representation |
|---|
| ``` { "enableWidget": boolean } ``` |

## ParallelAiSearch

ParallelAiSearch 工具類型。使用 Parallel.ai 搜尋引擎進行接地的工具。
欄位 `apiKey` `string` 選填。ParallelAiSearch 的 API 金鑰。若未提供 API 金鑰，系統會嘗試透過 Google Cloud Marketplace 檢查是否有有效的 Parallel.ai 訂閱，以驗證存取權。如需更多詳細資料，請參閱 <https://docs.parallel.ai/search/search-quickstart>。
`customConfigs` ``object (`Struct` format)`` 選填。ParallelAiSearch 的自訂設定。此欄位可用來傳遞 Parallel.ai Search API 的任何參數。如需可用參數的完整清單與用法，請參閱 Parallel.ai 文件：<https://docs.parallel.ai/api-reference/search-beta/search> 目前僅可透過此欄位設定 `source_policy`、`excerpts`、`maxResults`、`mode`、`fetch_policy`。例如：{ "source_policy": { "include_domains": \["google.com", "wikipedia.org"\], "excludeDomains": \["example.com"\] }, "fetch_policy": { "max_age_seconds": 3600 } }

| JSON representation |
|---|
| ``` { "apiKey": string, "customConfigs": { object } } ``` |

## ExaAiSearch

ExaAiSearch 工具類型。使用 Exa.ai 搜尋引擎進行接地的工具。
欄位 `apiKey` `string` 必要。ExaAiSearch 的 API 金鑰。
`customConfigs` ``object (`Struct` format)`` 選填。此欄位可用來傳遞 Exa.ai Search API 的任何參數。

| JSON representation |
|---|
| ``` { "apiKey": string, "customConfigs": { object } } ``` |

## CodeExecution

此類型沒有欄位。
執行模型產生的程式碼，並自動將結果傳回給模型的工具。

另請參閱 `ExecutableCode` 與 `CodeExecutionResult`，兩者分別是此工具的輸入與輸出。

## UrlContext

此類型沒有欄位。
支援 URL 上下文的工具。

## ComputerUse

可讓模型直接與電腦環境互動的工具。
欄位 `environment` ``enum (`Environment`)`` 必要。電腦使用工具運作的目標環境。
`excludedPredefinedFunctions[]` `string` 選填。要從模型呼叫中明確排除的預先定義函式清單。預設會包含[預先定義的函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions)。排除函式可讓動作空間更受限，或為預先定義的函式自訂定義。
`enablePromptInjectionDetection` `boolean` 選填。是否對電腦使用請求啟用提示詞注入偵測檢查。

| JSON representation |
|---|
| ``` { "environment": enum (`Environment`), "excludedPredefinedFunctions": [ string ], "enablePromptInjectionDetection": boolean } ``` |

## ToolConfig

工具設定。此設定供請求中提供的所有工具共用。
欄位 `functionCallingConfig` ``object (`FunctionCallingConfig`)`` 選填。函式呼叫設定。
`retrievalConfig` ``object (`RetrievalConfig`)`` 選填。擷取設定。
`includeServerSideToolInvocations` `boolean` 選填。若為 true，API 回應會在 `Content` 訊息中包含伺服器端工具呼叫與回應。如此一來，用戶端便可觀察伺服器的工具互動情形。

| JSON representation |
|---|
| ``` { "functionCallingConfig": { object (`FunctionCallingConfig`) }, "retrievalConfig": { object (`RetrievalConfig`) }, "includeServerSideToolInvocations": boolean } ``` |

## RetrievalConfig

擷取設定。
欄位 `latLng` ``object (`LatLng`)`` 使用者的位置。
`languageCode` `string` 使用者的語言代碼。

| JSON representation |
|---|
| ``` { "latLng": { object (`LatLng`) }, "languageCode": string } ``` |

## LatLng

代表緯度／經度配對的物件。以一對 double 表示緯度與經度的度數。除非另有指定，否則此物件必須符合 [WGS84 標準](https://en.wikipedia.org/wiki/World_Geodetic_System#1984_version)。值必須在正規化範圍內。
欄位 `latitude` `number` 以度數表示的緯度。必須在 \[-90.0, +90.0\] 範圍內。
`longitude` `number` 以度數表示的經度。必須在 \[-180.0, +180.0\] 範圍內。

| JSON representation |
|---|
| ``` { "latitude": number, "longitude": number } ``` |

## SafetySetting

影響安全封鎖行為的安全設定。

`SafetySetting` 由有害 `category` 與該類別的 `threshold` 組成。
欄位 `category` ``enum (`HarmCategory`)`` 必要。要封鎖的有害類別。
`threshold` ``enum (`HarmBlockThreshold`)`` 必要。封鎖內容的閾值。若有害機率超過此閾值，內容會遭到封鎖。
`method` ``enum (`HarmBlockMethod`)`` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。

| JSON representation |
|---|
| ``` { "category": enum (`HarmCategory`), "threshold": enum (`HarmBlockThreshold`), "method": enum (`HarmBlockMethod`) } ``` |

## ModelArmorConfig

Model Armor 的設定。

Model Armor 是 Google Cloud 服務，可為提示詞與回應提供安全與安全性篩選。它有助於保護您的 AI 應用程式免於有害內容、敏感資料外洩與提示詞注入攻擊等風險。
欄位 `promptTemplateName` `string` 選填。要用於提示詞篩選的 Model Armor 範本資源名稱。

Model Armor 範本是一組自訂篩選器與閾值，定義 Model Armor 篩選內容的方式。若有指定，Model Armor 會在使用者提示詞傳送給模型之前，使用此範本檢查提示詞的安全與安全性風險。

名稱必須採用以下格式：`projects/{project}/locations/{location}/templates/{template}`。
`responseTemplateName` `string` 選填。要用於回應篩選的 Model Armor 範本資源名稱。

Model Armor 範本是一組自訂篩選器與閾值，定義 Model Armor 篩選內容的方式。若有指定，Model Armor 會在模型回應傳回給使用者之前，使用此範本檢查回應的安全與安全性風險。

名稱必須採用以下格式：`projects/{project}/locations/{location}/templates/{template}`。

| JSON representation |
|---|
| ``` { "promptTemplateName": string, "responseTemplateName": string } ``` |

## GenerationConfig

內容產生的設定。

此訊息包含控制模型產生內容方式的所有參數。可用來影響輸出的隨機性、長度與結構。
欄位 `stopSequences[]` `string` 選填。會讓模型停止產生更多 token 的字元序列清單。若產生停止序列，輸出會在該處結束。這有助於控制輸出的長度與結構。例如，您可以使用 \["\\n", "###"\] 在換行處或特定標記處停止產生內容。
`responseMimeType
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。回應的 IANA 標準 MIME 類型。模型會產生符合此 MIME 類型的輸出。支援的值包括 'text/plain'（預設值）與 'application/json'。必須提示模型輸出適當的回應類型，否則行為未定義。已淘汰：請改用 `responseFormat`。
`responseModalities[]` ``enum (`Modality`)`` 選填。回應的模態。模型會產生包含所有指定模態的回應。例如，若設為 `[TEXT, IMAGE]`，回應會同時包含文字與圖片。
`thinkingConfig` ``object (`ThinkingConfig`)`` 選填。思考功能的設定。若為不支援思考的模型設定此欄位，會傳回錯誤。
`modelConfig
(deprecated)` ``object (`ModelConfig`)``

> [!WARNING]
> Optional. The `model_config` field is deprecated and is not supported anymore. Use `routing_config` instead.

選填。模型選取的設定。
`responseFormat[]` ``object (`ResponseFormat`)`` 選填。供模型設定輸出格式與傳遞方式的新回應格式欄位。
`temperature` `number` 選填。控制輸出的隨機性。較高的 temperature 會產生更有創意、更多樣化的回應，較低的 temperature 則使輸出更可預測、更聚焦。有效範圍為 (0.0, 2.0\]。
`topP` `number` 選填。指定 nucleus sampling 閾值。模型僅考慮累積機率至少為 `topP` 的最小 token 集合。這有助於產生更多樣化、較不重複的回應。例如，`topP` 為 0.9 表示模型會考慮 token，直到可選 token 的累積機率達到 0.9。建議調整 temperature 或 `topP` 其中之一，而非兩者都調整。
`topK` `number` 選填。指定 top-k 取樣閾值。模型在選擇下一個 token 時，僅考慮機率最高的前 k 個 token。這有助於產生更連貫、較不隨機的文字。例如，`topK` 為 40 表示模型會從最可能的前 40 個字中選擇下一個字。
`candidateCount` `integer` 選填。要產生的候選回應數量。

較高的 `candidateCount` 可提供更多選項，但也會消耗更多資源。這有助於產生多種回應並從中選出最佳者。
`maxOutputTokens` `integer` 選填。回應中要產生的 token 數量上限。

一個 token 約為四個字元。預設值因模型而異。此參數可用來控制產生文字的長度，避免回應過長。
`responseLogprobs` `boolean` 選填。若設為 true，會傳回輸出 token 的對數機率。

對數機率是 token 出現在輸出中之機率的對數。對數機率越高，表示該 token 越可能產生。這有助於分析模型對自身輸出的信心，並用於除錯。
`logprobs` `integer` 選填。每個 token 要傳回的前幾名對數機率數量。

可用來查看在特定位置上還有哪些 token 被視為可能的候選者。值越高會傳回越多選項，但也會增加回應的大小。
`presencePenalty` `number` 選填。對已出現在產生文字中的 token 施加懲罰。正值會鼓勵模型產生更多樣化、較不重複的文字。有效值範圍為 \[-2.0, 2.0\]。
`frequencyPenalty` `number` 選填。根據 token 在產生文字中出現的頻率施加懲罰。正值有助於減少字詞與片語的重複。有效值範圍為 \[-2.0, 2.0\]。
`seed` `integer` 選填。亂數產生器的種子。

設定種子後，可讓模型的輸出大致具有確定性。對於給定的提示詞與參數（例如 temperature、topP 等），模型每次都會產生相同的回應。不過，這並不保證絕對確定性的行為。這與 `temperature` 等參數不同，後者控制的是隨機性的*程度*。`seed` 可確保模型每次執行時所做的「隨機」選擇都相同，對於測試與確保結果可重現至關重要。
`responseSchema
(deprecated)` ``object (`Schema`)``

> [!WARNING]
> This item is deprecated!

選填。可讓您為模型的回應指定 Schema，確保輸出符合特定結構。這有助於產生 JSON 等結構化資料。Schema 是 [OpenAPI 3.0 schema 物件](https://spec.openapis.org/oas/v3.0.3#schema)物件的子集。

設定此欄位時，也必須將 `responseMimeType` 設為 `application/json`。已淘汰：請改用 `responseFormat`。
`responseJsonSchema
(deprecated)` ``value (`Value` format)``

> [!WARNING]
> This item is deprecated!

選填。設定此欄位時，必須省略 `responseSchema`，且必須將 `responseMimeType` 設為 `application/json`。已淘汰：請改用 `responseFormat`。
`routingConfig` ``object (`RoutingConfig`)`` 選填。路由設定。
`audioTimestamp` `boolean` 選填。若啟用，傳送給模型的請求中會包含音訊時間戳記。這有助於將音訊與回應中的其他模態同步。
`mediaResolution` ``enum (`MediaResolution`)`` 選填。取樣輸入媒體內容時所用的 token 解析度。用於控制回應品質與用來表示媒體的 token 數量之間的取捨。較高的解析度可讓模型感知更多細節，進而產生更細膩的回應，但也會使用更多 token。這不會影響傳送給模型的圖片尺寸。
`speechConfig` ``object (`SpeechConfig`)`` 選填。語音產生的設定。
`enableAffectiveDialog` `boolean` 選填。若啟用，模型會偵測情緒並相應調整回應。例如，若模型偵測到使用者感到沮喪，可能會提供更有同理心的回應。
`imageConfig
(deprecated)` ``object (`ImageConfig`)``

> [!WARNING]
> This item is deprecated!

選填。圖片產生功能的設定。已淘汰：請改用 `responseFormat.image`。

| JSON representation |
|---|
| ``` { "stopSequences": [ string ], "responseMimeType": string, "responseModalities": [ enum (`Modality`) ], "thinkingConfig": { object (`ThinkingConfig`) }, "modelConfig": { object (`ModelConfig`) }, "responseFormat": [ { object (`ResponseFormat`) } ], "temperature": number, "topP": number, "topK": number, "candidateCount": integer, "maxOutputTokens": integer, "responseLogprobs": boolean, "logprobs": integer, "presencePenalty": number, "frequencyPenalty": number, "seed": integer, "responseSchema": { object (`Schema`) }, "responseJsonSchema": value, "routingConfig": { object (`RoutingConfig`) }, "audioTimestamp": boolean, "mediaResolution": enum (`MediaResolution`), "speechConfig": { object (`SpeechConfig`) }, "enableAffectiveDialog": boolean, "imageConfig": { object (`ImageConfig`) } } ``` |

## RoutingConfig

將請求路由至特定模型的設定。可用來控制產生內容時使用的模型，可自動進行或透過指定模型名稱。
欄位 `routing_config` `Union type` 請求的路由模式。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `autoMode` ``object (`AutoRoutingMode`)`` 在此模式下，模型會根據請求內容自動選取。
`manualMode` ``object (`ManualRoutingMode`)`` 在此模式下，模型由手動指定。
互斥欄位結束。

| JSON representation |
|---|
| ``` { // routing_config "autoMode": { object (`AutoRoutingMode`) }, "manualMode": { object (`ManualRoutingMode`) } // Union type } ``` |

## AutoRoutingMode

自動路由的設定。

指定自動路由時，路由會由預先訓練的路由模型與客戶提供的模型路由偏好決定。
欄位 `modelRoutingPreference` ``enum (`ModelRoutingPreference`)`` 模型路由偏好。

| JSON representation |
|---|
| ``` { "modelRoutingPreference": enum (`ModelRoutingPreference`) } ``` |

## ManualRoutingMode

手動路由的設定。

指定手動路由時，模型會根據提供的模型名稱選取。
欄位 `modelName` `string` 要使用的模型名稱。僅接受公開的 LLM 模型。

| JSON representation |
|---|
| ``` { "modelName": string } ``` |

## SpeechConfig

語音產生的設定。
欄位 `voiceConfig` ``object (`VoiceConfig`)`` 要使用的語音設定。
`languageCode` `string` 選填。語音合成的語言代碼（ISO 639-1）。
`multiSpeakerVoiceConfig` ``object (`MultiSpeakerVoiceConfig`)`` 多講者文字轉語音請求的設定。此欄位與 `voiceConfig` 互斥。

| JSON representation |
|---|
| ``` { "voiceConfig": { object (`VoiceConfig`) }, "languageCode": string, "multiSpeakerVoiceConfig": { object (`MultiSpeakerVoiceConfig`) } } ``` |

## VoiceConfig

語音的設定。
欄位 `voice_config` `Union type` 要使用的講者設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `prebuiltVoiceConfig` ``object (`PrebuiltVoiceConfig`)`` 預先建立的語音設定。
`replicatedVoiceConfig` ``object (`ReplicatedVoiceConfig`)`` 選填。複製語音的設定。可用來讓使用者從音訊樣本複製語音。
互斥欄位結束。

| JSON representation |
|---|
| ``` { // voice_config "prebuiltVoiceConfig": { object (`PrebuiltVoiceConfig`) }, "replicatedVoiceConfig": { object (`ReplicatedVoiceConfig`) } // Union type } ``` |

## PrebuiltVoiceConfig

預先建立的語音設定。
欄位 `voiceName` `string` 要使用的預先建立語音名稱。

| JSON representation |
|---|
| ``` { "voiceName": string } ``` |

## ReplicatedVoiceConfig

要使用的複製語音設定。
欄位 `mimeType` `string` 選填。語音樣本的 MIME 類型。目前唯一支援的值為 `audio/wav`。代表 16 位元有符號小端序 wav 資料，取樣率為 24kHz。若未設定，`mimeType` 預設為 `audio/wav`。
`voiceSampleAudio` `string (bytes format)` 選填。自訂語音的樣本。

Base64 編碼的字串。

| JSON representation |
|---|
| ``` { "mimeType": string, "voiceSampleAudio": string } ``` |

## MultiSpeakerVoiceConfig

多講者文字轉語音請求的設定。
欄位 `speakerVoiceConfigs[]` ``object (`SpeakerVoiceConfig`)`` 必要。講者語音的設定清單。必須提供 2 至 10 個講者語音設定。

| JSON representation |
|---|
| ``` { "speakerVoiceConfigs": [ { object (`SpeakerVoiceConfig`) } ] } ``` |

## SpeakerVoiceConfig

多講者設定中單一講者的設定。
欄位 `speaker` `string` 必要。講者的名稱。應與提示詞中使用的講者名稱相同。
`voiceConfig` ``object (`VoiceConfig`)`` 必要。此講者的語音設定。

| JSON representation |
|---|
| ``` { "speaker": string, "voiceConfig": { object (`VoiceConfig`) } } ``` |

## ThinkingConfig

模型思考功能的設定。

「思考」是模型將複雜工作拆解為較小、可管理步驟的過程。這可讓模型對工作進行推理、規劃方法，並執行計畫以產生高品質的回應。
欄位 `includeThoughts` `boolean` 選填。若為 true，模型會在回應中包含其思考內容。「思考內容」是模型得出最終回應所採取的中間步驟。可提供模型推理過程的深入資訊，並協助除錯。若為 true，僅在有思考內容時才會傳回。
`thinkingBudget` `integer` 選填。模型思考過程的 token 預算。模型會盡力維持在此預算內。可用來控制回應品質與延遲之間的取捨。
`thinkingLevel` ``enum (`ThinkingLevel`)`` 選填。模型應產生的 thoughts token 數量。

| JSON representation |
|---|
| ``` { "includeThoughts": boolean, "thinkingBudget": integer, "thinkingLevel": enum (`ThinkingLevel`) } ``` |

## ModelConfig

模型選取的設定。
欄位 `featureSelectionPreference` ``enum (`FeatureSelectionPreference`)`` 必要。特徵選取偏好。

| JSON representation |
|---|
| ``` { "featureSelectionPreference": enum (`FeatureSelectionPreference`) } ``` |

## ImageConfig

圖片產生的設定。

此訊息可讓您控制圖片產生的各個方面，例如輸出格式、長寬比，以及模型是否可產生人物圖片。
欄位 `prominentPeople` ``enum (`ProminentPeople`)`` 選填。控制是否允許產生知名人物（名人）。若與 personGeneration 併用，personGeneration 列舉優先。例如，若設定 ALLOW_NONE，所有人物產生都會遭到封鎖。若未指定此欄位，預設行為是允許知名人物。
`imageOutputOptions` ``object (`ImageOutputOptions`)`` 選填。產生圖片的圖片輸出格式。
`aspectRatio` `string` 選填。產生圖片的期望長寬比。支援以下長寬比：

"1:1" "2:3", "3:2" "3:4", "4:3" "4:5", "5:4" "9:16", "16:9" "21:9"
`personGeneration` ``enum (`PersonGeneration`)`` 選填。控制模型是否可產生人物。
`imageSize` `string` 選填。指定產生圖片的大小。支援的值為 `1K`、`2K`、`4K`。若未指定，模型會使用預設值 `1K`。

| JSON representation |
|---|
| ``` { "prominentPeople": enum (`ProminentPeople`), "imageOutputOptions": { object (`ImageOutputOptions`) }, "aspectRatio": string, "personGeneration": enum (`PersonGeneration`), "imageSize": string } ``` |

## ImageOutputOptions

產生圖片的圖片輸出格式。
欄位 `mimeType` `string` 選填。輸出應儲存為的圖片格式。
`compressionQuality` `integer` 選填。輸出圖片的壓縮品質。

| JSON representation |
|---|
| ``` { "mimeType": string, "compressionQuality": integer } ``` |

## ResponseFormat

供模型設定輸出格式與傳遞方式的設定。
欄位 `format` `Union type` 輸出內容的格式。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` ``object (`TextResponseFormat`)`` 文字輸出格式。
`audio` ``object (`AudioResponseFormat`)`` 音訊輸出格式。
`image` ``object (`ImageResponseFormat`)`` 圖片輸出格式。
`video` ``object (`VideoResponseFormat`)`` 影片輸出格式。
互斥欄位結束。

| JSON representation |
|---|
| ``` { // format "text": { object (`TextResponseFormat`) }, "audio": { object (`AudioResponseFormat`) }, "image": { object (`ImageResponseFormat`) }, "video": { object (`VideoResponseFormat`) } // Union type } ``` |

## TextResponseFormat

文字專屬輸出格式的設定。
欄位 `mimeType` ``enum (`MimeType`)`` 選填。回應的 IANA 標準 MIME 類型。
`schema` ``value (`Value` format)`` 選填。輸出應符合的 JSON Schema。僅在 mimeType 為 APPLICATION_JSON 時適用。

| JSON representation |
|---|
| ``` { "mimeType": enum (`MimeType`), "schema": value } ``` |

## ImageResponseFormat

圖片專屬輸出格式的設定。
欄位 `delivery` ``enum (`DeliveryMode`)`` 選填。產生內容的傳遞模式。
`mimeType` ``enum (`MimeType`)`` 選填。圖片輸出的 MIME 類型。
`aspectRatio` ``enum (`AspectRatio`)`` 選填。圖片輸出的長寬比。
`imageSize` ``enum (`ImageSize`)`` 選填。圖片輸出的大小。

| JSON representation |
|---|
| ``` { "delivery": enum (`DeliveryMode`), "mimeType": enum (`MimeType`), "aspectRatio": enum (`AspectRatio`), "imageSize": enum (`ImageSize`) } ``` |

## VideoResponseFormat

影片專屬輸出格式的設定。
欄位 `delivery` ``enum (`DeliveryMode`)`` 選填。產生內容的傳遞模式。
`gcsUri` `string` 選填。用來儲存影片輸出的 Google Cloud Storage URI。若 delivery 為 URI，Vertex 會要求提供。
`aspectRatio` ``enum (`AspectRatio`)`` 影片輸出的長寬比。
`resolution` `string` 選填。影片輸出的解析度。支援的值："360p"、"720p"、"1080p"、"4k"。
`duration` ``string (`Duration` format)`` 選填。影片輸出的長度。

以秒為單位的長度，最多九位小數，以 '`s`' 結尾。例如：`"3.5s"`。

| JSON representation |
|---|
| ``` { "delivery": enum (`DeliveryMode`), "gcsUri": string, "aspectRatio": enum (`AspectRatio`), "resolution": string, "duration": string } ``` |
