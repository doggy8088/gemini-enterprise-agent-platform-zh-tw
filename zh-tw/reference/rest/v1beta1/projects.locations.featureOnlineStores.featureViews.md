---
title: "資源：FeatureView"
original_title: "Resource: FeatureView"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：FeatureView

FeatureView 代表 FeatureOnlineStore 依據其 syncConfig 所提供的值。
欄位 `name` `string` 識別碼。FeatureView 的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 FeatureView 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 FeatureView 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。 用於執行一致的讀取-修改-寫入更新。若未設定，將執行盲目的 "overwrite" 更新。
`labels` `map (key: string, value: string)` 選填。 用於組織 FeatureView 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個 FeatureOnlineStore 最多可關聯 64 個使用者標籤（系統標籤除外）。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。
`syncConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#SyncConfig`)`` 設定此 FeatureView 的資料同步／更新時機。同步結束時，此 FeatureView 各 entityId 的最新 featureValues 即可供線上提供服務。
`vectorSearchConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#VectorSearchConfig`)``

> [!WARNING]
> This item is deprecated!

選填。已淘汰：請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView.FIELDS.index_config`。
`indexConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#IndexConfig`)`` 選填。 為向量搜尋準備索引的設定。其中包含從來源資料建立索引所需的設定，以便在線上提供服務期間執行近似最近鄰（亦即 ANN）演算法搜尋。
`optimizedConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#OptimizedConfig`)`` 選填。 在 Optimized FeatureOnlineStore 下建立之 FeatureView 的設定。
`serviceAgentType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#ServiceAgentType`)`` 選填。 資料同步期間使用的服務代理類型。 預設會使用 Agent Platform 服務代理。使用 IAM 政策將此 FeatureView 隔離於專案內時，應將此欄位設為 `SERVICE_AGENT_TYPE_FEATURE_VIEW` 以佈建個別的服務帳戶。如此將產生個別的服務帳戶，以存取 BigQuery 來源資料表。
`serviceAccountEmail` `string` 僅供輸出。 此 FeatureView 專屬的服務帳戶。 應將 bigquery.dataViewer 角色授予此服務帳戶，以允許 Agent Platform 特徵存放區將資料同步至線上存放區。
`satisfiesPzs` `boolean` 僅供輸出。 保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。 保留供日後使用。
`bigtableMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BigtableMetadata`)`` 僅供輸出。 包含 Cloud Bigtable 相關資訊的中繼資料。
`source` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `bigQuerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BigQuerySource`)`` 選填。 設定應如何從 BigQuery 來源擷取資料，以載入 FeatureOnlineStore。
`featureRegistrySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureRegistrySource`)`` 選填。 設定須從特徵登錄檔來源載入 FeatureOnlineStore 的特徵。
`vertexRagSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#VertexRagSource`)`` 選填。 此 FeatureView 所連結的 Vertex RAG 來源。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "syncConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#SyncConfig`) }, "vectorSearchConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#VectorSearchConfig`) }, "indexConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#IndexConfig`) }, "optimizedConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#OptimizedConfig`) }, "serviceAgentType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#ServiceAgentType`), "serviceAccountEmail": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "bigtableMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BigtableMetadata`) }, // source "bigQuerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BigQuerySource`) }, "featureRegistrySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureRegistrySource`) }, "vertexRagSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#VertexRagSource`) } // Union type } ``` |

## BigQuerySource

欄位 `uri` `string` 必填。 每次依 FeatureView.SyncConfig 觸發同步時將具體化的 BigQuery 檢視表 URI。
`entityIdColumns[]` `string` 必填。 用於建構 entityId／列鍵的資料欄。

| JSON 表示法 |
|---|
| ``` { "uri": string, "entityIdColumns": [ string ] } ``` |

## FeatureRegistrySource

供須同步至線上存放區之特徵使用的特徵登錄檔來源。
欄位 `featureGroups[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureGroup`)`` 必填。 須同步至線上存放區的特徵清單。
`projectNumber` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。 特徵群組之上層專案的專案編號。

| JSON 表示法 |
|---|
| ``` { "featureGroups": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureGroup`) } ], "projectNumber": string } ``` |

## FeatureGroup

屬於單一特徵群組、將同步至線上存放區的特徵。
欄位 `featureGroupId` `string` 必填。 特徵群組的識別碼。
`featureIds[]` `string` 必填。 特徵群組下各特徵的識別碼。

| JSON 表示法 |
|---|
| ``` { "featureGroupId": string, "featureIds": [ string ] } ``` |

## VertexRagSource

供須同步至線上存放區之特徵使用的 Vertex RAG 來源。
欄位 `uri` `string` 必填。 每次手動觸發同步時將具體化的 BigQuery 檢視表／資料表 URI。 該資料表／檢視表至少應具備下列資料欄與類型： - `corpusId` (STRING, NULLABLE/REQUIRED) - `fileId` (STRING, NULLABLE/REQUIRED) - `chunkId` (STRING, NULLABLE/REQUIRED) - `chunk_data_type` (STRING, NULLABLE/REQUIRED) - `chunk_data` (STRING, NULLABLE/REQUIRED) - `embeddings` (FLOAT, REPEATED) - `file_original_uri` (STRING, NULLABLE/REQUIRED)
`ragCorpusId` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。 與此 FeatureView 對應的 RAG 語料庫 ID。

| JSON 表示法 |
|---|
| ``` { "uri": string, "ragCorpusId": string } ``` |

## SyncConfig

同步設定。僅會設定其中一個選項。
欄位 `cron` `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。 若要明確設定 cron tab 的時區，請在 cron tab 中加上前綴： "CRON_TZ=${IANA_TIME_ZONE}" or "TZ=${IANA_TIME_ZONE}". ${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。 例如："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。
`continuous` `boolean` 選填。 若為 true，會以連續方式將 FeatureView 同步至線上存放區。

| JSON 表示法 |
|---|
| ``` { "cron": string, "continuous": boolean } ``` |

## VectorSearchConfig

> [!WARNING]
> This item is deprecated!

已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#IndexConfig`。
欄位 `embeddingColumn` `string` 選填。 內嵌資料欄。此資料欄包含用於建立向量搜尋索引的來源資料。使用向量搜尋時，必須設定 embeddingColumn。
`filterColumns[]` `string` 選填。 用於篩選向量搜尋結果的特徵資料欄。
`crowdingColumn` `string` 選填。 擁擠資料欄。此資料欄包含擁擠屬性，該屬性是對 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.SearchNearestEntities` 所產生之鄰近清單的限制條件，用於使搜尋結果多樣化。若在 `SearchNearestEntitiesRequest` 中將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NearestNeighborQuery.FIELDS.per_crowding_attribute_neighbor_count` 設為 K，則保證回應中不會傳回超過 K 個具有相同擁擠屬性的實體。
`distanceMeasureType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#DistanceMeasureType`)`` 選填。 最近鄰搜尋所用的距離量測方式。
`algorithm_config` `Union type` 關於用於有效率搜尋之演算法的設定。 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `treeAhConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#TreeAHConfig`)`` 選填。 tree-AH 演算法（淺層樹狀結構＋非對稱雜湊）的設定選項。 詳情請參閱這篇論文：<https://arxiv.org/abs/1908.10396>
`bruteForceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BruteForceConfig`)`` 選填。 使用暴力搜尋法的設定選項，暴力搜尋法只是針對每次查詢在資料庫中實作標準線性搜尋。主要用於基準測試，以及為近似搜尋產生 ground truth。
互斥欄位清單結束。 `embeddingDimension` `integer` 選填。 輸入內嵌的維度數量。

| JSON 表示法 |
|---|
| ``` { "embeddingColumn": string, "filterColumns": [ string ], "crowdingColumn": string, "distanceMeasureType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#DistanceMeasureType`), // algorithm_config "treeAhConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#TreeAHConfig`) }, "bruteForceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BruteForceConfig`) } // Union type "embeddingDimension": integer } ``` |

## TreeAHConfig

欄位 `leafNodeEmbeddingCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。 每個葉節點上的內嵌數量。若未設定，預設值為 1000。

| JSON 表示法 |
|---|
| ``` { "leafNodeEmbeddingCount": string } ``` |

## BruteForceConfig

此類型沒有欄位。
## DistanceMeasureType

| 列舉 ||
|---|---|
| `DISTANCE_MEASURE_TYPE_UNSPECIFIED` | 不應設定。 |
| `SQUARED_L2_DISTANCE` | 歐幾里得（L_2）距離。 |
| `COSINE_DISTANCE` | 餘弦距離。定義為 1 減去餘弦相似度。我們強烈建議改用 DOT_PRODUCT_DISTANCE + UNIT_L2_NORM，而非 COSINE 距離。我們的演算法針對 DOT_PRODUCT 距離的最佳化程度更高；與 UNIT_L2_NORM 結合時，在數學上等同於 COSINE 距離，且會產生相同的排序。 |
| `DOT_PRODUCT_DISTANCE` | 點積距離。定義為點積的負值。 |

## IndexConfig

向量索引設定。
欄位 `embeddingColumn` `string` 選填。 內嵌資料欄。此資料欄包含用於建立向量搜尋索引的來源資料。使用向量搜尋時，必須設定 embeddingColumn。
`filterColumns[]` `string` 選填。 用於篩選向量搜尋結果的特徵資料欄。
`crowdingColumn` `string` 選填。 擁擠資料欄。此資料欄包含擁擠屬性，該屬性是對 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.SearchNearestEntities` 所產生之鄰近清單的限制條件，用於使搜尋結果多樣化。若在 `SearchNearestEntitiesRequest` 中將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NearestNeighborQuery.FIELDS.per_crowding_attribute_neighbor_count` 設為 K，則保證回應中不會傳回超過 K 個具有相同擁擠屬性的實體。
`distanceMeasureType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#DistanceMeasureType_1`)`` 選填。 最近鄰搜尋所用的距離量測方式。
`algorithm_config` `Union type` 關於用於有效率搜尋之演算法的設定。 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `treeAhConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#TreeAHConfig_1`)`` 選填。 tree-AH 演算法（淺層樹狀結構＋非對稱雜湊）的設定選項。 詳情請參閱這篇論文：<https://arxiv.org/abs/1908.10396>
`bruteForceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BruteForceConfig_1`)`` 選填。 使用暴力搜尋法的設定選項，暴力搜尋法只是針對每次查詢在資料庫中實作標準線性搜尋。主要用於基準測試，以及為近似搜尋產生 ground truth。
互斥欄位清單結束。 `embeddingDimension` `integer` 選填。 輸入內嵌的維度數量。

| JSON 表示法 |
|---|
| ``` { "embeddingColumn": string, "filterColumns": [ string ], "crowdingColumn": string, "distanceMeasureType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#DistanceMeasureType_1`), // algorithm_config "treeAhConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#TreeAHConfig_1`) }, "bruteForceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#BruteForceConfig_1`) } // Union type "embeddingDimension": integer } ``` |

## TreeAHConfig

tree-AH 演算法的設定選項。
欄位 `leafNodeEmbeddingCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。 每個葉節點上的內嵌數量。若未設定，預設值為 1000。

| JSON 表示法 |
|---|
| ``` { "leafNodeEmbeddingCount": string } ``` |

## BruteForceConfig

此類型沒有欄位。
使用暴力搜尋法的設定選項。

## DistanceMeasureType

最近鄰搜尋所用的距離量測方式。

| 列舉 ||
|---|---|
| `DISTANCE_MEASURE_TYPE_UNSPECIFIED` | 不應設定。 |
| `SQUARED_L2_DISTANCE` | 歐幾里得（L_2）距離。 |
| `COSINE_DISTANCE` | 餘弦距離。定義為 1 減去餘弦相似度。我們強烈建議改用 DOT_PRODUCT_DISTANCE + UNIT_L2_NORM，而非 COSINE 距離。我們的演算法針對 DOT_PRODUCT 距離的最佳化程度更高；與 UNIT_L2_NORM 結合時，在數學上等同於 COSINE 距離，且會產生相同的排序。 |
| `DOT_PRODUCT_DISTANCE` | 點積距離。定義為點積的負值。 |

## OptimizedConfig

在 Optimized FeatureOnlineStore 中建立之 FeatureView 的設定。
欄位 `automaticResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`)`` 選填。 關於 FeatureView 所用資源的說明，這些資源在很大程度上由 Agent Platform 決定，僅允許少量的額外設定。若未設定 minReplicaCount，預設值為 2。若未設定 maxReplicaCount，預設值為 6。允許的副本數量上限為 1000。

| JSON 表示法 |
|---|
| ``` { "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`) } } ``` |

## ServiceAgentType

資料同步期間使用的服務代理類型。

| 列舉 ||
|---|---|
| `SERVICE_AGENT_TYPE_UNSPECIFIED` | 預設會啟用專案層級的 Agent Platform 服務代理。 |
| `SERVICE_AGENT_TYPE_PROJECT` | 表示專案層級的 Agent Platform 服務代理（<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>）將用於同步作業。 |
| `SERVICE_AGENT_TYPE_FEATURE_VIEW` | 讓 Agent Platform 建立 FeatureView 服務帳戶，並輸出於 `serviceAccountEmail` 欄位。此服務帳戶將用於在同步期間讀取來源 BigQuery 資料表。 |

## BigtableMetadata

支援直接與 Bigtable 執行個體互動之 Cloud Bigtable 的中繼資料。
欄位 `readAppProfile` `string` 僅供輸出。 從 Bigtable 讀取時要使用的 Bigtable 應用程式設定檔。

| JSON 表示法 |
|---|
| ``` { "readAppProfile": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/create` | 在指定的 FeatureOnlineStore 中建立新的 FeatureView。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/delete` | 刪除單一 FeatureView。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite` | 可直接將特徵值寫入特徵檢視表的雙向串流 RPC。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues` | 擷取 FeatureView 下的特徵值。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/generateFetchAccessToken` | 為指定的特徵檢視表產生存取 token 的 RPC。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/get` | 取得單一 FeatureView 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/getIamPolicy` | 取得資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/list` | 列出指定 FeatureOnlineStore 中的 FeatureView。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/patch` | 更新單一 FeatureView 的參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities` | 搜尋 FeatureView 下最近的實體。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/setIamPolicy` | 設定指定資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues` | 可擷取 FeatureView 下特徵值的雙向串流 RPC。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/sync` | 為 FeatureView 觸發隨選同步。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |