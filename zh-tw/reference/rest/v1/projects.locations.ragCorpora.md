---
title: "資源：RagCorpus"
original_title: "Resource: RagCorpus"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：RagCorpus

RagCorpus 是 RagFile 的容器，一個專案可以有多個 RagCorpora。
欄位 `name` `string` 僅供輸出。 RagCorpus 的資源名稱。
`displayName` `string` 必填。 RagCorpus 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` 選填。 RagCorpus 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagCorpus 建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 RagCorpus 上次更新的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`corpusStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#CorpusStatus`)`` 僅供輸出。 RagCorpus 狀態。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 選填。 不可變更。 用於加密與此 Corpus 相關靜態資料的 CMEK 金鑰名稱。僅適用於向量資料庫的 RagManagedDb 選項。此欄位只能在建立語料庫時設定，無法更新或刪除。
`satisfiesPzs` `boolean` 僅供輸出。 保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。 保留供日後使用。
`backend_config` `Union type` RagCorpus 的後端設定。可以是資料存放區及／或檢索引擎。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vectorDbConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagVectorDbConfig`)`` 選填。 不可變更。 向量資料庫的設定。
`vertexAiSearchConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexAiSearchConfig`)`` 選填。 不可變更。 Agent Platform Search 的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "corpusStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#CorpusStatus`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, // backend_config "vectorDbConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagVectorDbConfig`) }, "vertexAiSearchConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexAiSearchConfig`) } // Union type } ``` |

## RagVectorDbConfig

供 RAG 使用的向量資料庫設定。
欄位 `apiAuth` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#ApiAuth`)`` 所選向量資料庫的驗證設定。
`ragEmbeddingModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagEmbeddingModelConfig`)`` 選填。 不可變更。 向量資料庫的嵌入模型設定。
`vector_db` `Union type` 向量資料庫的設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `ragManagedDb` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagManagedDb`)`` RAG 代管向量資料庫的設定。
`pinecone` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#Pinecone`)`` Pinecone 的設定。
`vertexVectorSearch` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexVectorSearch`)`` Vertex Vector Search 的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "apiAuth": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#ApiAuth`) }, "ragEmbeddingModelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagEmbeddingModelConfig`) }, // vector_db "ragManagedDb": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#RagManagedDb`) }, "pinecone": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#Pinecone`) }, "vertexVectorSearch": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexVectorSearch`) } // Union type } ``` |

## RagManagedDb

預設 RAG 代管向量資料庫的設定。
欄位 `retrieval_strategy` `Union type` 檢索策略的選擇。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `knn` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#KNN`)`` 在 RagCorpus 上執行 KNN 搜尋。若未指定，為預設選擇。
`ann` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#ANN`)`` 在 RagCorpus 上執行 ANN 搜尋。若 RagCorpus 中有大量檔案（\> 10K）且想降低搜尋延遲，請使用此選項。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // retrieval_strategy "knn": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#KNN`) }, "ann": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#ANN`) } // Union type } ``` |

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

## Pinecone

Pinecone 的設定。
欄位 `indexName` `string` Pinecone 索引名稱。此值設定後即無法變更。

| JSON 表示法 |
|---|
| ``` { "indexName": string } ``` |

## VertexVectorSearch

Vertex Vector Search 的設定。
欄位 `indexEndpoint` `string` Index Endpoint 的資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`
`index` `string` Index 的資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}`

| JSON 表示法 |
|---|
| ``` { "indexEndpoint": string, "index": string } ``` |

## ApiAuth

通用的可重複使用 API 驗證設定。已淘汰。請改用 AuthConfig（google/cloud/aiplatform/master/auth.proto）。
欄位 `auth_config` `Union type` 驗證設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `apiKeyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ApiKeyConfig`)`` API 密鑰。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // auth_config "apiKeyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ApiKeyConfig`) } // Union type } ``` |

## RagEmbeddingModelConfig

供 RAG 使用的嵌入模型設定。
欄位 `model_config` `Union type` 要使用的模型設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vertexPredictionEndpoint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexPredictionEndpoint`)`` 指向發布者模型，或代管 1P 微調文字嵌入模型的 Agent Platform Prediction Endpoint。目前不支援代管非 1P 微調文字嵌入模型的端點。此設定用於密集向量搜尋。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // model_config "vertexPredictionEndpoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#VertexPredictionEndpoint`) } // Union type } ``` |

## VertexPredictionEndpoint

代表代管於 Vertex Prediction Endpoint 之模型的設定。
欄位 `endpoint` `string` 必填。 端點資源名稱。格式： `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}`
`model` `string` 僅供輸出。 部署於端點上的模型資源名稱。僅在端點不是發布者模型時出現。模式： `projects/{project}/locations/{location}/models/{model}`
`modelVersionId` `string` 僅供輸出。 部署於端點上的模型版本 ID。僅在端點不是發布者模型時出現。

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "model": string, "modelVersionId": string } ``` |

## VertexAiSearchConfig

Agent Platform Search 的設定。
欄位 `servingConfig` `string` Agent Platform Search Serving Config 資源的完整名稱。例如： `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{servingConfig}` or `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}/servingConfigs/{servingConfig}`.

| JSON 表示法 |
|---|
| ``` { "servingConfig": string } ``` |

## CorpusStatus

RagCorpus 狀態。
欄位 `state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#State`)`` 僅供輸出。 RagCorpus 生命週期狀態。
`errorStatus` `string` 僅供輸出。 僅在 `state` 欄位為 ERROR 時出現。

| JSON 表示法 |
|---|
| ``` { "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora#State`), "errorStatus": string } ``` |

## State

RagCorpus 生命週期狀態。

| 列舉 ||
|---|---|
| `UNKNOWN` | 此狀態不應發生。 |
| `INITIALIZED` | RagCorpus 資源項目已初始化，但尚未完成驗證。 |
| `ACTIVE` | RagCorpus 已成功佈建，可開始提供服務。 |
| `ERROR` | RagCorpus 處於問題狀態。詳情請參閱 `errorMessage` 欄位。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create` | 建立 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/delete` | 刪除 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/get` | 取得 RagCorpus。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/list` | 列出某個位置中的 RagCorpora。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/patch` | 更新 RagCorpus。 |