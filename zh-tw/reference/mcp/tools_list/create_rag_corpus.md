---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_rag_corpus"
lastmod: "2026-07-30T18:17:57+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# MCP 工具參考：aiplatform.googleapis.com Stay organized with collections Save and categorize content based on your preferences.



## Tool: `create_rag_corpus`

建立新的 RagCorpus 來存放 RAG 文件。這是長時間執行的作業。格式：'projects/{project\_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `create_rag_corpus` MCP 工具。

| Curl 請求 |
| --- |
| ``` curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{   "method": "tools/call",   "params": {     "name": "create_rag_corpus",     "arguments": {       // provide these details according to the tool's MCP specification     }   },   "jsonrpc": "2.0",   "id": 1 }' ``` |

## 輸入結構描述

`VertexRagDataService.CreateRagCorpus` 的請求訊息。

### CreateRagCorpusRequest

| JSON 表示法 |
| --- |
| ``` {   "parent": string,   "ragCorpus": {     object (RagCorpus)   } } ``` |

| 欄位 | |
| --- | --- |
| `parent` | `string`  必填。要建立 RagCorpus 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `ragCorpus` | `object (RagCorpus)`  必填。要建立的 RagCorpus。 |

### RagCorpus

| JSON 表示法 |
| --- |
| ``` {   "name": string,   "displayName": string,   "description": string,   "createTime": string,   "updateTime": string,   "corpusStatus": {     object (CorpusStatus)   },   "encryptionSpec": {     object (EncryptionSpec)   },   "satisfiesPzs": boolean,   "satisfiesPzi": boolean,    // Union field backend_config can be only one of the following:   "vectorDbConfig": {     object (RagVectorDbConfig)   },   "vertexAiSearchConfig": {     object (VertexAiSearchConfig)   }   // End of list of possible types for union field backend_config. } ``` |

| 欄位 | |
| --- | --- |
| `name` | `string`  僅供輸出。RagCorpus 的資源名稱。 |
| `displayName` | `string`  必填。RagCorpus 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string`  選填。RagCorpus 的描述。 |
| `createTime` | `string (Timestamp format)`  僅供輸出。此 RagCorpus 的建立時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)`  僅供輸出。此 RagCorpus 最近一次更新的時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `corpusStatus` | `object (CorpusStatus)`  僅供輸出。RagCorpus 狀態。 |
| `encryptionSpec` | `object (EncryptionSpec)`  選填。不可變更。用來加密與此 Corpus 相關靜態資料的 CMEK 金鑰名稱。僅適用於 Vector DB 的 RagManagedDb 選項。此欄位只能在建立語料庫時設定，無法更新或刪除。 |
| `satisfiesPzs` | `boolean`  僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean`  僅供輸出。保留供日後使用。 |
| Union field `backend_config`。RagCorpus 的後端設定。可以是資料存放區及／或擷取引擎。`backend_config` 只能是下列其中一項： |  |
| `vectorDbConfig` | `object (RagVectorDbConfig)`  選填。不可變更。Vector DB 的設定。 |
| `vertexAiSearchConfig` | `object (VertexAiSearchConfig)`  選填。不可變更。Agent Platform Search 的設定。 |

### RagVectorDbConfig

| JSON 表示法 |
| --- |
| ``` {   "apiAuth": {     object (ApiAuth)   },   "ragEmbeddingModelConfig": {     object (RagEmbeddingModelConfig)   },    // Union field vector_db can be only one of the following:   "ragManagedDb": {     object (RagManagedDb)   },   "pinecone": {     object (Pinecone)   },   "vertexVectorSearch": {     object (VertexVectorSearch)   }   // End of list of possible types for union field vector_db. } ``` |

| 欄位 | |
| --- | --- |
| `apiAuth` | `object (ApiAuth)`  所選 Vector DB 的驗證設定。 |
| `ragEmbeddingModelConfig` | `object (RagEmbeddingModelConfig)`  選填。不可變更。Vector DB 的嵌入模型設定。 |
| Union field `vector_db`。Vector DB 的設定。`vector_db` 只能是下列其中一項： |  |
| `ragManagedDb` | `object (RagManagedDb)`  RAG 代管 Vector DB 的設定。 |
| `pinecone` | `object (Pinecone)`  Pinecone 的設定。 |
| `vertexVectorSearch` | `object (VertexVectorSearch)`  Vertex Vector Search 的設定。 |

### RagManagedDb

| JSON 表示法 |
| --- |
| ``` {    // Union field retrieval_strategy can be only one of the following:   "knn": {     object (KNN)   },   "ann": {     object (ANN)   }   // End of list of possible types for union field retrieval_strategy. } ``` |

| 欄位 | |
| --- | --- |
| Union field `retrieval_strategy`。擷取策略的選擇。`retrieval_strategy` 只能是下列其中一項： |  |
| `knn` | `object (KNN)`  對 RagCorpus 執行 KNN 搜尋。若未指定，則為預設選項。 |
| `ann` | `object (ANN)`  對 RagCorpus 執行 ANN 搜尋。如果 RagCorpus 中有大量檔案（> 10K）且想降低搜尋延遲，請使用此選項。 |

### ANN

| JSON 表示法 |
| --- |
| ``` {   "treeDepth": integer,   "leafCount": integer } ``` |

| 欄位 | |
| --- | --- |
| `treeDepth` | `integer`  樹狀結構的深度。僅支援深度值 2 與 3。若 RagCorpus 中有 O(10K) 個檔案，建議值為 2；若超過此數量，請設為 3。預設值為 2。 |
| `leafCount` | `integer`  樹狀結構中的葉節點數量。每個葉節點包含一組密切相關的向量及其對應的形心。建議值為 10 \* sqrt(RagCorpus 中的 RagFile 數量)。預設值為 500。 |

### Pinecone

| JSON 表示法 |
| --- |
| ``` {   "indexName": string } ``` |

| 欄位 | |
| --- | --- |
| `indexName` | `string`  Pinecone 索引名稱。設定後即無法變更此值。 |

### VertexVectorSearch

| JSON 表示法 |
| --- |
| ``` {   "indexEndpoint": string,   "index": string } ``` |

| 欄位 | |
| --- | --- |
| `indexEndpoint` | `string`  Index Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `index` | `string`  Index 的資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}` |

### ApiAuth

| JSON 表示法 |
| --- |
| ``` {    // Union field auth_config can be only one of the following:   "apiKeyConfig": {     object (ApiKeyConfig)   }   // End of list of possible types for union field auth_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `auth_config`。驗證設定。`auth_config` 只能是下列其中一項： |  |
| `apiKeyConfig` | `object (ApiKeyConfig)`  API 密鑰。 |

### ApiKeyConfig

| JSON 表示法 |
| --- |
| ``` {   "apiKeySecretVersion": string,   "apiKeyString": string } ``` |

| 欄位 | |
| --- | --- |
| `apiKeySecretVersion` | `string`  必填。存放 API 金鑰的 SecretManager 密鑰版本資源名稱。例如 projects/{project}/secrets/{secret}/versions/{version} |
| `apiKeyString` | `string`  API 金鑰字串。`api_key_secret_version` 或此欄位必須擇一設定。 |

### RagEmbeddingModelConfig

| JSON 表示法 |
| --- |
| ``` {    // Union field model_config can be only one of the following:   "vertexPredictionEndpoint": {     object (VertexPredictionEndpoint)   }   // End of list of possible types for union field model_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `model_config`。要使用的模型設定。`model_config` 只能是下列其中一項： |  |
| `vertexPredictionEndpoint` | `object (VertexPredictionEndpoint)`  Agent Platform Prediction Endpoint，可參照發布者模型，或裝載 1P 微調文字嵌入模型的端點。目前不支援裝載非 1P 微調文字嵌入模型的端點。用於密集向量搜尋。 |

### VertexPredictionEndpoint

| JSON 表示法 |
| --- |
| ``` {   "endpoint": string,   "model": string,   "modelVersionId": string } ``` |

| 欄位 | |
| --- | --- |
| `endpoint` | `string`  必填。端點資源名稱。格式：`projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` 或 `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string`  僅供輸出。部署於端點上的模型資源名稱。僅在端點不是發布者模型時提供。Pattern: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | `string`  僅供輸出。部署於端點上的模型版本 ID。僅在端點不是發布者模型時提供。 |

### VertexAiSearchConfig

| JSON 表示法 |
| --- |
| ``` {   "servingConfig": string } ``` |

| 欄位 | |
| --- | --- |
| `servingConfig` | `string`  Agent Platform Search Serving Config 資源全名。例如 `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` 或 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}`。 |

### Timestamp

| JSON 表示法 |
| --- |
| ``` {   "seconds": string,   "nanos": integer } ``` |

| 欄位 | |
| --- | --- |
| `seconds` | `string (int64 format)`  代表自 Unix 紀元 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer`  奈秒解析度的非負秒數小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 至 999,999,999 之間（含）。 |

### CorpusStatus

| JSON 表示法 |
| --- |
| ``` {   "state": enum (State),   "errorStatus": string } ``` |

| 欄位 | |
| --- | --- |
| `state` | `enum (State)`  僅供輸出。RagCorpus 的生命週期狀態。 |
| `errorStatus` | `string`  僅供輸出。僅當 `state` 欄位為 ERROR 時。 |

### EncryptionSpec

| JSON 表示法 |
| --- |
| ``` {   "kmsKeyName": string } ``` |

| 欄位 | |
| --- | --- |
| `kmsKeyName` | `string`  必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### State

RagCorpus 的生命週期狀態。

| 列舉 | |
| --- | --- |
| `UNKNOWN` | 此狀態不應發生。 |
| `INITIALIZED` | RagCorpus 資源項目已初始化，但尚未完成驗證。 |
| `ACTIVE` | RagCorpus 已成功佈建，可開始提供服務。 |
| `ERROR` | RagCorpus 處於問題狀態。詳情請參閱 `error_message` 欄位。 |

## 輸出結構描述

此資源代表長時間執行的作業，是網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
| --- |
| ``` {   "name": string,   "metadata": {     "@type": string,     field1: ...,     ...   },   "done": boolean,    // Union field result can be only one of the following:   "error": {     object (Status)   },   "response": {     "@type": string,     field1: ...,     ...   }   // End of list of possible types for union field result. } ``` |

| 欄位 | |
| --- | --- |
| `name` | `string`  伺服器指派的名稱，在原本傳回它的同一服務內才具有唯一性。若使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object`  與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。某些服務可能不會提供此類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean`  若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 可用。 |
| Union field `result`。作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，`error` 與 `response` 皆未設定。如果 `done` == `true`，`error` 或 `response` 恰好只能設定其中一個。某些服務可能不會提供結果。`result` 只能是下列其中一項： |  |
| `error` | `object (Status)`  作業在失敗或取消時的錯誤結果。 |
| `response` | `object`  作業正常成功的回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 為原始方法名稱。舉例來說，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
| --- |
| ``` {   "typeUrl": string,   "value": string } ``` |

| 欄位 | |
| --- | --- |
| `typeUrl` | `string`  可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (bytes format)`  保存 type\_url 所描述類型的 Protobuf 序列化內容。base64 編碼的字串。 |

### Status

| JSON 表示法 |
| --- |
| ``` {   "code": integer,   "message": string,   "details": [     {       "@type": string,       field1: ...,       ...     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `code` | `integer`  狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string`  面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object`  攜帶錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### 工具註解

破壞性提示： ❌ | 冪等性提示： ❌ | 唯讀提示： ❌ | 開放世界提示： ❌




提供意見回饋
