---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_rag_corpora"
lastmod: "2026-07-30T18:17:57+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# MCP 工具參考：aiplatform.googleapis.com Stay organized with collections Save and categorize content based on your preferences.



## Tool: `list_rag_corpora`

列出指定 Google Cloud 位置中的所有 RagCorpora。使用此工具探索現有的 RAG 資源。格式：'projects/{project\_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `list_rag_corpora` MCP 工具。

| Curl 請求 |
| --- |
| ``` curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{   "method": "tools/call",   "params": {     "name": "list_rag_corpora",     "arguments": {       // provide these details according to the tool's MCP specification     }   },   "jsonrpc": "2.0",   "id": 1 }' ``` |

## 輸入結構描述

`VertexRagDataService.ListRagCorpora` 的請求訊息。

### ListRagCorporaRequest

| JSON 表示法 |
| --- |
| ``` {   "parent": string,   "pageSize": integer,   "pageToken": string } ``` |

| 欄位 | |
| --- | --- |
| `parent` | `string`  必填。要從中列出 RagCorpora 的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `pageSize` | `integer`  選填。標準清單頁面大小。最大值為 100。如果未指定，將使用預設值 100。|
| `pageToken` | `string`  選填。標準清單頁面 token。通常透過前一次 `VertexRagDataService.ListRagCorpora` 呼叫的 `ListRagCorporaResponse.next_page_token` 取得。|

## 輸出結構描述

`VertexRagDataService.ListRagCorpora` 的回應訊息。

### ListRagCorporaResponse

| JSON 表示法 |
| --- |
| ``` {   "ragCorpora": [     {       object (RagCorpus)     }   ],   "nextPageToken": string } ``` |

| 欄位 | |
| --- | --- |
| `ragCorpora[]` | `object (RagCorpus)`  請求頁面中的 RagCorpora 清單。|
| `nextPageToken` | `string`  用於擷取下一頁結果的 token。請將其傳遞至 `ListRagCorporaRequest.page_token` 以取得該頁面。|

### RagCorpus

| JSON 表示法 |
| --- |
| ``` {   "name": string,   "displayName": string,   "description": string,   "createTime": string,   "updateTime": string,   "corpusStatus": {     object (CorpusStatus)   },   "encryptionSpec": {     object (EncryptionSpec)   },   "satisfiesPzs": boolean,   "satisfiesPzi": boolean,    // Union field backend_config can be only one of the following:   "vectorDbConfig": {     object (RagVectorDbConfig)   },   "vertexAiSearchConfig": {     object (VertexAiSearchConfig)   }   // End of list of possible types for union field backend_config. } ``` |

| 欄位 | |
| --- | --- |
| `name` | `string`  僅供輸出。RagCorpus 的資源名稱。|
| `displayName` | `string`  必填。RagCorpus 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。|
| `description` | `string`  選填。RagCorpus 的描述。|
| `createTime` | `string (Timestamp format)`  僅供輸出。此 RagCorpus 建立的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | `string (Timestamp format)`  僅供輸出。此 RagCorpus 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `corpusStatus` | `object (CorpusStatus)`  僅供輸出。RagCorpus 狀態。|
| `encryptionSpec` | `object (EncryptionSpec)`  選填。不可變更。用於加密與此 Corpus 相關靜態資料的 CMEK 金鑰名稱。僅適用於 Vector DB 的 RagManagedDb 選項。此欄位只能在建立語料庫時設定，無法更新或刪除。|
| `satisfiesPzs` | `boolean`  僅供輸出。保留供日後使用。|
| `satisfiesPzi` | `boolean`  僅供輸出。保留供日後使用。|
| Union field `backend_config`。RagCorpus 的後端設定。可以是資料存放區及／或擷取引擎。 `backend_config` 只能是下列其中之一：| |
| `vectorDbConfig` | `object (RagVectorDbConfig)`  選填。不可變更。Vector DB 的設定。|
| `vertexAiSearchConfig` | `object (VertexAiSearchConfig)`  選填。不可變更。Agent Platform Search 的設定。|

### RagVectorDbConfig

| JSON 表示法 |
| --- |
| ``` {   "apiAuth": {     object (ApiAuth)   },   "ragEmbeddingModelConfig": {     object (RagEmbeddingModelConfig)   },    // Union field vector_db can be only one of the following:   "ragManagedDb": {     object (RagManagedDb)   },   "pinecone": {     object (Pinecone)   },   "vertexVectorSearch": {     object (VertexVectorSearch)   }   // End of list of possible types for union field vector_db. } ``` |

| 欄位 | |
| --- | --- |
| `apiAuth` | `object (ApiAuth)`  所選 Vector DB 的驗證設定。|
| `ragEmbeddingModelConfig` | `object (RagEmbeddingModelConfig)`  選填。不可變更。Vector DB 的嵌入模型設定。|
| Union field `vector_db`。Vector DB 的設定。 `vector_db` 只能是下列其中之一：| |
| `ragManagedDb` | `object (RagManagedDb)`  RAG 代管 Vector DB 的設定。|
| `pinecone` | `object (Pinecone)`  Pinecone 的設定。|
| `vertexVectorSearch` | `object (VertexVectorSearch)`  Vertex Vector Search 的設定。|

### RagManagedDb

| JSON 表示法 |
| --- |
| ``` {    // Union field retrieval_strategy can be only one of the following:   "knn": {     object (KNN)   },   "ann": {     object (ANN)   }   // End of list of possible types for union field retrieval_strategy. } ``` |

| 欄位 | |
| --- | --- |
| Union field `retrieval_strategy`。擷取策略的選擇。 `retrieval_strategy` 只能是下列其中之一：| |
| `knn` | `object (KNN)`  在 RagCorpus 上執行 KNN 搜尋。如果未指定，為預設選擇。|
| `ann` | `object (ANN)`  在 RagCorpus 上執行 ANN 搜尋。如果 RagCorpus 中有大量檔案（> 10K）且想降低搜尋延遲，請使用此選項。|

### ANN

| JSON 表示法 |
| --- |
| ``` {   "treeDepth": integer,   "leafCount": integer } ``` |

| 欄位 | |
| --- | --- |
| `treeDepth` | `integer`  樹狀結構的深度。僅支援深度值 2 與 3。如果 RagCorpus 中有 O(10K) 個檔案，建議值為 2；如果超過此數量，請設為 3。預設值為 2。|
| `leafCount` | `integer`  樹狀結構中的葉節點數量。每個葉節點包含關係密切的向量群組及其對應的質心。建議值為 10 \* sqrt（RagCorpus 中的 RagFiles 數量）。預設值為 500。|

### Pinecone

| JSON 表示法 |
| --- |
| ``` {   "indexName": string } ``` |

| 欄位 | |
| --- | --- |
| `indexName` | `string`  Pinecone 索引名稱。設定後無法變更此值。|

### VertexVectorSearch

| JSON 表示法 |
| --- |
| ``` {   "indexEndpoint": string,   "index": string } ``` |

| 欄位 | |
| --- | --- |
| `indexEndpoint` | `string`  Index Endpoint 的資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `index` | `string`  Index 的資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` |

### ApiAuth

| JSON 表示法 |
| --- |
| ``` {    // Union field auth_config can be only one of the following:   "apiKeyConfig": {     object (ApiKeyConfig)   }   // End of list of possible types for union field auth_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `auth_config`。驗證設定。 `auth_config` 只能是下列其中之一：| |
| `apiKeyConfig` | `object (ApiKeyConfig)`  API 密鑰。|

### ApiKeyConfig

| JSON 表示法 |
| --- |
| ``` {   "apiKeySecretVersion": string,   "apiKeyString": string } ``` |

| 欄位 | |
| --- | --- |
| `apiKeySecretVersion` | `string`  必填。儲存 API 金鑰的 SecretManager 密鑰版本資源名稱。例如 projects/{project}/secrets/{secret}/versions/{version} |
| `apiKeyString` | `string`  API 金鑰字串。此項或 `api_key_secret_version` 必須設定。|

### RagEmbeddingModelConfig

| JSON 表示法 |
| --- |
| ``` {    // Union field model_config can be only one of the following:   "vertexPredictionEndpoint": {     object (VertexPredictionEndpoint)   }   // End of list of possible types for union field model_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `model_config`。要使用的模型設定。 `model_config` 只能是下列其中之一：| |
| `vertexPredictionEndpoint` | `object (VertexPredictionEndpoint)`  Agent Platform Prediction Endpoint，參照發布者模型或代管 1P 微調文字嵌入模型的端點。目前不支援代管非 1P 微調文字嵌入模型的端點。用於密集向量搜尋。|

### VertexPredictionEndpoint

| JSON 表示法 |
| --- |
| ``` {   "endpoint": string,   "model": string,   "modelVersionId": string } ``` |

| 欄位 | |
| --- | --- |
| `endpoint` | `string`  必填。端點資源名稱。格式： `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` 或 `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string`  僅供輸出。部署在端點上的模型的資源名稱。僅在端點不是發布者模型時出現。模式： `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | `string`  僅供輸出。部署在端點上的模型的版本 ID。僅在端點不是發布者模型時出現。|

### VertexAiSearchConfig

| JSON 表示法 |
| --- |
| ``` {   "servingConfig": string } ``` |

| 欄位 | |
| --- | --- |
| `servingConfig` | `string`  Agent Platform Search Serving Config 資源完整名稱。例如， `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` 或 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}`。|

### Timestamp

| JSON 表示法 |
| --- |
| ``` {   "seconds": string,   "nanos": integer } ``` |

| 欄位 | |
| --- | --- |
| `seconds` | `string (int64 format)`  表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。|
| `nanos` | `integer`  以奈秒解析度表示的非負秒小數。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值仍必須具有向前計時的非負 nanos 值。必須介於 0 與 999,999,999 之間（含）。|

### CorpusStatus

| JSON 表示法 |
| --- |
| ``` {   "state": enum (State),   "errorStatus": string } ``` |

| 欄位 | |
| --- | --- |
| `state` | `enum (State)`  僅供輸出。RagCorpus 生命週期狀態。|
| `errorStatus` | `string`  僅供輸出。僅在 `state` 欄位為 ERROR 時。|

### EncryptionSpec

| JSON 表示法 |
| --- |
| ``` {   "kmsKeyName": string } ``` |

| 欄位 | |
| --- | --- |
| `kmsKeyName` | `string`  必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。|

### State

RagCorpus 生命週期狀態。

| 列舉 | |
| --- | --- |
| `UNKNOWN` | 此狀態不應發生。|
| `INITIALIZED` | RagCorpus 資源項目已初始化，但尚未完成驗證。|
| `ACTIVE` | RagCorpus 已成功佈建，可提供服務。|
| `ERROR` | RagCorpus 處於有問題的狀態。請參閱 `error_message` 欄位，以查看詳細資訊。|

### Tool Annotations

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌




提供意見回饋
