---
title: "資源：RagCorpus"
original_title: "Resource: RagCorpus"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：RagCorpus

RagCorpus 是 RagFile 的容器，一個專案可以有多個 RagCorpora。
欄位 `name` `string` 僅供輸出。 RagCorpus 的資源名稱。
`displayName` `string` 必填。 RagCorpus 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` 選填。 RagCorpus 的說明。
`ragEmbeddingModelConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagEmbeddingModelConfig`)``

> [!WARNING]
> This item is deprecated!

選填。 不可變更。 RagCorpus 的嵌入模型設定。
`ragVectorDbConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagVectorDbConfig`)``

> [!WARNING]
> This item is deprecated!

選填。 不可變更。 RagCorpus 的向量資料庫設定。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagCorpus 建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagCorpus 上次更新的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`corpusStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#CorpusStatus`)`` 僅供輸出。 RagCorpus 狀態。
`ragFilesCount` `integer` 僅供輸出。 RagCorpus 中的 RagFiles 數量。

注意：此欄位不會填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagCorpora` 的回應中。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 選填。 不可變更。 用於加密與此 Corpus 相關靜態資料的 CMEK 金鑰名稱。僅適用於向量資料庫的 RagManagedDb 選項。此欄位只能在建立語料庫時設定，無法更新或刪除。
`corpusTypeConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#CorpusTypeConfig`)`` 選填。 RagCorpus 的語料庫類型設定。
`satisfiesPzs` `boolean` 僅供輸出。 保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。 保留供日後使用。
`backend_config` `Union type` RagCorpus 的後端設定。可以是資料存放區及／或檢索引擎。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vectorDbConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagVectorDbConfig`)`` 選填。 不可變更。 向量資料庫的設定。
`vertexAiSearchConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexAiSearchConfig`)`` 選填。 不可變更。 Agent Platform Search 的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "ragEmbeddingModelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagEmbeddingModelConfig`) }, "ragVectorDbConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagVectorDbConfig`) }, "createTime": string, "updateTime": string, "corpusStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#CorpusStatus`) }, "ragFilesCount": integer, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "corpusTypeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#CorpusTypeConfig`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, // backend_config "vectorDbConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagVectorDbConfig`) }, "vertexAiSearchConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexAiSearchConfig`) } // Union type } ``` |

## RagVectorDbConfig

供 RAG 使用的向量資料庫設定。
欄位 `apiAuth` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#ApiAuth`)`` 所選向量資料庫的驗證設定。
`ragEmbeddingModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagEmbeddingModelConfig`)`` 選填。 不可變更。 向量資料庫的嵌入模型設定。
`vector_db` `Union type` 向量資料庫的設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `ragManagedDb` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagManagedDb`)`` RAG 代管向量資料庫的設定。
`weaviate` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Weaviate`)`` Weaviate 的設定。
`pinecone` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Pinecone`)`` Pinecone 的設定。
`vertexFeatureStore` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexFeatureStore`)`` Vertex feature Store 的設定。
`vertexVectorSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexVectorSearch`)`` Vertex Vector Search 的設定。
`ragManagedVertexVectorSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagManagedVertexVectorSearch`)`` RAG 代管 Vertex Vector Search 2.0 的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "apiAuth": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#ApiAuth`) }, "ragEmbeddingModelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagEmbeddingModelConfig`) }, // vector_db "ragManagedDb": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagManagedDb`) }, "weaviate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Weaviate`) }, "pinecone": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Pinecone`) }, "vertexFeatureStore": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexFeatureStore`) }, "vertexVectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexVectorSearch`) }, "ragManagedVertexVectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagManagedVertexVectorSearch`) } // Union type } ``` |

## RagManagedDb

預設 RAG 代管向量資料庫的設定。
欄位 `retrieval_strategy` `Union type` 檢索策略的選擇。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `knn` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#KNN`)`` 在 RagCorpus 上執行 KNN 搜尋。若未指定，為預設選擇。
`ann` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#ANN`)`` 在 RagCorpus 上執行 ANN 搜尋。若 RagCorpus 中有大量檔案（\> 10K）且想降低搜尋延遲，請使用此選項。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // retrieval_strategy "knn": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#KNN`) }, "ann": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#ANN`) } // Union type } ``` |

## KNN

此類型沒有欄位。
KNN 搜尋的設定。

## ANN

ANN 搜尋的設定。

RagManagedDb 使用樹狀結構來分割資料並加快搜尋速度。作為取捨，它需要較長的索引建立時間，且須透過 ImportRagFiles 與 ragCorpora.patch API 手動觸發索引重建。
欄位 `treeDepth` `integer` 樹狀結構的深度。僅支援深度值 2 與 3。

建議值為 2，若 RagCorpus 中有 O(10K) 個檔案，若 RagCorpus 中有 O(10K) 個檔案；若超過此數量，則設為 3。

預設值為 2。
`leafCount` `integer` 樹狀結構中葉節點的數量。每個葉節點包含一組高度相關的向量及其對應的形心。

建議值為 10 \* sqrt(num of RagFiles in your RagCorpus)。

預設值為 500。

| JSON 表示法 |
|---|
| ``` { "treeDepth": integer, "leafCount": integer } ``` |

## Weaviate

Weaviate 的設定。
欄位 `httpEndpoint` `string` Weaviate 資料庫執行個體 HTTP 端點。例如 34.56.78.90:8080。Vertex RAG 僅支援以 HTTP 連線至 Weaviate。此值設定後即無法變更。
`collectionName` `string` 此語料庫對應的集合。此值設定後即無法變更。

| JSON 表示法 |
|---|
| ``` { "httpEndpoint": string, "collectionName": string } ``` |

## Pinecone

Pinecone 的設定。
欄位 `indexName` `string` Pinecone 索引名稱。此值設定後即無法變更。

| JSON 表示法 |
|---|
| ``` { "indexName": string } ``` |

## VertexFeatureStore

Vertex feature Store 的設定。
欄位 `featureViewResourceName` `string` FeatureView 的資源名稱。格式： `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

| JSON 表示法 |
|---|
| ``` { "featureViewResourceName": string } ``` |

## VertexVectorSearch

Vertex Vector Search 的設定。
欄位 `indexEndpoint` `string` Index Endpoint 的資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`
`index` `string` Index 的資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}`

| JSON 表示法 |
|---|
| ``` { "indexEndpoint": string, "index": string } ``` |

## RagManagedVertexVectorSearch

RAG 代管 Vertex Vector Search 2.0 的設定。
欄位 `collectionName` `string` 僅供輸出。 RAG 為語料庫建立的 Vector Search 2.0 集合的資源名稱。僅在語料庫成功建立後才會填入。格式： `projects/{project}/locations/{location}/collections/{collectionId}`

| JSON 表示法 |
|---|
| ``` { "collectionName": string } ``` |

## ApiAuth

通用的可重複使用 API 驗證設定。已淘汰。請改用 AuthConfig（google/cloud/aiplatform/master/auth.proto）。
欄位 `auth_config` `Union type` 驗證設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `apiKeyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`)`` API 密鑰。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // auth_config "apiKeyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig`) } // Union type } ``` |

## RagEmbeddingModelConfig

供 RAG 使用的嵌入模型設定。
欄位 `model_config` `Union type` 要使用的模型設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vertexPredictionEndpoint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexPredictionEndpoint`)`` 指向發布者模型，或代管 1P 微調文字嵌入模型的 Agent Platform Prediction Endpoint。目前不支援代管非 1P 微調文字嵌入模型的端點。此設定用於密集向量搜尋。
`hybridSearchConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#HybridSearchConfig`)`` 混合式搜尋的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // model_config "vertexPredictionEndpoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexPredictionEndpoint`) }, "hybridSearchConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#HybridSearchConfig`) } // Union type } ``` |

## VertexPredictionEndpoint

代表代管於 Vertex Prediction Endpoint 之模型的設定。
欄位 `endpoint` `string` 必填。 端點資源名稱。格式： `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`
`model` `string` 僅供輸出。 部署於端點上的模型資源名稱。僅在端點不是發布者模型時出現。模式： `projects/{project}/locations/{location}/models/{model}`
`modelVersionId` `string` 僅供輸出。 部署於端點上的模型版本 ID。僅在端點不是發布者模型時出現。

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "model": string, "modelVersionId": string } ``` |

## HybridSearchConfig

混合式搜尋的設定。
欄位 `sparseEmbeddingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#SparseEmbeddingConfig`)`` 選填。 稀疏嵌入生成的設定。此欄位為選填，預設行為取決於 RagCorpus 上的向量資料庫選擇。
`denseEmbeddingModelPredictionEndpoint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexPredictionEndpoint`)`` 必填。 代管密集嵌入生成用嵌入模型的 Agent Platform Prediction Endpoint。

| JSON 表示法 |
|---|
| ``` { "sparseEmbeddingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#SparseEmbeddingConfig`) }, "denseEmbeddingModelPredictionEndpoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#VertexPredictionEndpoint`) } } ``` |

## SparseEmbeddingConfig

稀疏嵌入生成的設定。
欄位 `model` `Union type` 用於稀疏嵌入生成的模型。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `bm25` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Bm25`)`` 使用 BM25 評分演算法。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // model "bm25": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#Bm25`) } // Union type } ``` |

## Bm25

BM25 參數的訊息。
欄位 `multilingual` `boolean` 選填。 若設為 true，則使用多語言 tokenizer。
`k1` `number` 選填。 用於控制詞頻飽和的參數。它決定相符詞頻與最終分數之間的縮放比例。k1 的範圍為 \[1.2, 3\]。預設值為 1.2.
`b` `number` 選填。 用於控制文件長度正規化的參數。它決定文件長度對最終分數的影響程度。b 的範圍為 \[0, 1\]。預設值為 0.75.

| JSON 表示法 |
|---|
| ``` { "multilingual": boolean, "k1": number, "b": number } ``` |

## VertexAiSearchConfig

Agent Platform Search 的設定。
欄位 `servingConfig` `string` Agent Platform Search Serving Config 資源的完整名稱。例如： `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{servingConfig}` or `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}/servingConfigs/{servingConfig}`.

| JSON 表示法 |
|---|
| ``` { "servingConfig": string } ``` |

## CorpusStatus

RagCorpus 狀態。
欄位 `state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#State`)`` 僅供輸出。 RagCorpus 生命週期狀態。
`errorStatus` `string` 僅供輸出。 僅在 `state` 欄位為 ERROR 時出現。

| JSON 表示法 |
|---|
| ``` { "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#State`), "errorStatus": string } ``` |

## State

RagCorpus 生命週期狀態。

| 列舉 ||
|---|---|
| `UNKNOWN` | 此狀態不應發生。 |
| `INITIALIZED` | RagCorpus 資源項目已初始化，但尚未完成驗證。 |
| `ACTIVE` | RagCorpus 已成功佈建，可開始提供服務。 |
| `ERROR` | RagCorpus 處於問題狀態。詳情請參閱 `errorMessage` 欄位。 |

## CorpusTypeConfig

RagCorpus 語料庫類型的設定。
欄位 `corpus_type_config` `Union type` 選填。 RagCorpus 是用作文件存放區或記憶存放區。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `documentCorpus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#DocumentCorpus`)`` 選填。文件語料庫的設定。
`memoryCorpus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#MemoryCorpus`)`` 選填。 記憶語料庫的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // corpus_type_config "documentCorpus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#DocumentCorpus`) }, "memoryCorpus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#MemoryCorpus`) } // Union type } ``` |

## DocumentCorpus

此類型沒有欄位。
文件語料庫的設定。

## MemoryCorpus

記憶語料庫的設定。
欄位 `llmParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#LlmParser`)`` 記憶語料庫要使用的 LLM 剖析器。

| JSON 表示法 |
|---|
| ``` { "llmParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#LlmParser`) } } ``` |

## LlmParser

指定 RagFiles 的 LLM 剖析。
欄位 `modelName` `string` 用於剖析的 LLM 模型名稱。格式： \* `projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}`
`maxParsingRequestsPerMin` `integer` 作業每分鐘可向 LLM 模型發出的請求數上限。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/quotas> 並考量文件大小，以在此設定適當的值。若未指定，將使用預設值 5000 QPM。
`globalMaxParsingRequestsPerMin` `integer` 作業在這個專案中每分鐘可向 LLM 模型發出的請求數上限。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/quotas> 並考量文件大小，以在此設定適當的值。若未指定此值，索引管線作業將使用 maxParsingRequestsPerMin 作為全域上限。
`customParsingPrompt` `string` 用於剖析的提示詞。若未指定，將使用預設提示詞。

| JSON 表示法 |
|---|
| ``` { "modelName": string, "maxParsingRequestsPerMin": integer, "globalMaxParsingRequestsPerMin": integer, "customParsingPrompt": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/create` | 建立 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/delete` | 刪除 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/get` | 取得 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list` | 列出某個位置中的 RagCorpora。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/patch` | 更新 RagCorpus。 |