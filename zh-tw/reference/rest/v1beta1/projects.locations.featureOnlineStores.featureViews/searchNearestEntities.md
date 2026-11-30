---
title: "方法：projects.locations.featureOnlineStores.featureViews.searchNearestEntities"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.searchNearestEntities"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.searchNearestEntities

搜尋 FeatureView 下最接近的實體。搜尋僅適用於可建立索引的特徵檢視；如果特徵檢視無法建立索引，會傳回 Invalid argument 回應。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:searchNearestEntities`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `query` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NearestNeighborQuery`)`` 必填。查詢。
`returnFullEntity` `boolean` 選填。若設為 true，會傳回最接近鄰居的完整實體（包含所有向量值與中繼資料）；否則只會傳回最接近鄰居的實體 ID。請注意，傳回完整實體會大幅增加查詢的延遲與成本。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.SearchNearestEntities` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `nearestNeighbors` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NearestNeighbors`)`` 查詢實體的最接近鄰居。

| JSON 表示法 |
|---|
| ``` { "nearestNeighbors": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NearestNeighbors`) } } ``` |

### IAM 權限

需要在 `featureView` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.searchNearestEntities`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## NearestNeighborQuery

用於尋找若干個相似實體的查詢。
欄位 `neighborCount` `integer` 選填。每個查詢要從特徵檢視擷取的相似實體數量。
`stringFilters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#StringFilter`)`` 選填。字串篩選條件清單。
`numericFilters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NumericFilter`)`` 選填。數值篩選條件清單。
`perCrowdingAttributeNeighborCount` `integer` 選填。Crowding 是對最近鄰居搜尋產生的鄰居清單所加的限制，要求傳回的 k 個鄰居中，具有相同 crowdingAttribute 值的鄰居不得超過 sper_crowding_attribute_neighbor_count 個。用於提升結果多樣性。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Parameters`)`` 選填。可即時設定以調整查詢的參數。
`instance` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`entityId` `string` 選填。要搜尋其相似實體的實體 ID。如果已設定 embedding，搜尋會改用 embedding，而非 entityId。
`embedding` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Embedding`)`` 選填。用於相似搜尋的 embedding 向量。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "neighborCount": integer, "stringFilters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#StringFilter`) } ], "numericFilters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#NumericFilter`) } ], "perCrowdingAttributeNeighborCount": integer, "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Parameters`) }, // instance "entityId": string, "embedding": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Embedding`) } // Union type } ``` |

## Embedding

embedding 向量。
欄位 `value[]` `number` 選填。embedding 中的個別值。

| JSON 表示法 |
|---|
| ``` { "value": [ number ] } ``` |

## StringFilter

字串篩選條件用於透過字串欄位的布林規則，搜尋實體的子集。例如：如果查詢指定的字串篩選條件為 'name = color, allowTokens = {red, blue}, denyTokens = {purple}','，則該查詢會比對紅色或藍色的實體，但如果這些點同時也是紫色，即使是紅色／藍色也會被排除。目前僅支援字串篩選條件，數值篩選條件將於近期支援。
欄位 `name` `string` 必填。用作篩選條件的 BigQuery 欄位名稱。
`allowTokens[]` `string` 選填。允許的 token。
`denyTokens[]` `string` 選填。拒絕的 token。

| JSON 表示法 |
|---|
| ``` { "name": string, "allowTokens": [ string ], "denyTokens": [ string ] } ``` |

## NumericFilter

數值篩選條件用於透過數值欄位的布林規則，搜尋實體的子集。例如：資料庫點 0：{name: "a" valueInt: 42} {name: "b" valueFloat: 1.0} 資料庫點 1：{name: "a" valueInt: 10} {name: "b" valueFloat: 2.0} 資料庫點 2：{name: "a" valueInt: -1} {name: "b" valueFloat: 3.0} 查詢：{name: "a" valueInt: 12 operator: LESS} // 符合點 1、2 {name: "b" valueFloat: 2.0 operator: EQUAL} // 符合點 1
欄位 `name` `string` 必填。用作篩選條件的 BigQuery 欄位名稱。
`Value` `Union type` 對於指定名稱，Value 的類型在所有資料點上必須一致。這會在執行階段驗證。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`valueInt` `string (https://developers.google.com/discovery/v1/type-format format)` int 值類型。
`valueFloat` `number` float 值類型。
`valueDouble` `number` double 值類型。
互斥欄位清單結束。`op` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Operator`)`` 選填。查詢必須指定此欄位，資料庫點則不得指定。

| JSON 表示法 |
|---|
| ``` { "name": string, // Value "valueInt": string, "valueFloat": number, "valueDouble": number // Union type "op": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Operator`) } ``` |

## Operator

Operator 相對於查詢值欄位為 true 的資料點將會列入允許清單。

| Enums ||
|---|---|
| `OPERATOR_UNSPECIFIED` | 未指定的運算子。 |
| `LESS` | 實體的值 \< 查詢值時符合資格。 |
| `LESS_EQUAL` | 實體的值 \<= 查詢值時符合資格。 |
| `EQUAL` | 實體的值 == 查詢值時符合資格。 |
| `GREATER_EQUAL` | 實體的值 \>= 查詢值時符合資格。 |
| `GREATER` | 實體的值 \> 查詢值時符合資格。 |
| `NOT_EQUAL` | 實體的值 != 查詢值時符合資格。 |

## Parameters

可在每次查詢中覆寫以調整查詢延遲與召回率的參數。
欄位 `approximateNeighborCandidates` `integer` 選填。在執行精確重新排序之前，透過近似搜尋尋找的鄰居數量；如果已設定，此值必須 \> neighborCount。
`leafNodesSearchFraction` `number` 選填。要搜尋的葉節點數量比例，在查詢時設定可讓使用者調整搜尋效能。此值提高會同時提升搜尋準確度與延遲。此值應介於 0.0 與 1.0 之間。

| JSON 表示法 |
|---|
| ``` { "approximateNeighborCandidates": integer, "leafNodesSearchFraction": number } ``` |

## NearestNeighbors

單一查詢的最接近鄰居。
欄位 `neighbors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Neighbor`)`` 其所有鄰居。

| JSON 表示法 |
|---|
| ``` { "neighbors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities#Neighbor`) } ] } ``` |

## Neighbor

查詢向量的鄰居。
欄位 `entityId` `string` 相似實體的 ID。
`distance` `number` 鄰居與查詢向量之間的距離。
`entityKeyValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse`)`` 鄰居的屬性，例如篩選條件、crowding 與中繼資料。請注意，只有在 "returnFullEntity" 設為 true 時才會傳回完整實體。否則，只有 "entityId" 與 "distance" 欄位會填入值。

| JSON 表示法 |
|---|
| ``` { "entityId": string, "distance": number, "entityKeyValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse`) } } ``` |
