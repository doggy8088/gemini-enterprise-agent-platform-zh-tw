---
title: "REST 資源：projects.locations.collections.indexes"
original_title: "REST Resource: projects.locations.collections.indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes"
lastmod: "2026-06-09T17:56:45+00:00"
---

# REST 資源：projects.locations.collections.indexes

## Resource: Index

描述 Index 物件的訊息

| JSON representation |
|---|
| ``` { "name": string, "displayName": string, "description": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "distanceMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DistanceMetric`), "indexField": string, "filterFields": [ string ], "storeFields": [ string ], // Union field `infra_type` can be only one of the following: "dedicatedInfrastructure": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DedicatedInfrastructure`) } // End of list of possible types for union field `infra_type`. // Union field `index_type` can be only one of the following: "denseScann": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DenseScannIndex`) } // End of list of possible types for union field `index_type`. } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。資源的名稱 |
| `displayName` | `string` 選填。使用者指定的索引顯示名稱 |
| `description` | `string` 選填。使用者指定的索引說明 |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對表示的標籤。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 建立時間戳記。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 更新時間戳記。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `distanceMetric` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DistanceMetric`)`` 選填。用於建立索引的距離度量。若未指定，預設為 DOT_PRODUCT。 |
| `indexField` | `string` 必填。要建立索引的 collection 結構定義欄位。 |
| `filterFields[]` | `string` 選填。要推送至索引以啟用快速 ANN 內嵌篩選的欄位。 |
| `storeFields[]` | `string` 選填。要推送至索引以啟用內嵌資料擷取的欄位。 |
| Union field `infra_type`. The infrastructure type of the index. `infra_type` can be only one of the following: ||
| `dedicatedInfrastructure` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DedicatedInfrastructure`)`` 選填。索引的專用基礎架構。 |
| Union field `index_type`. The type of the index. `index_type` can be only one of the following: ||
| `denseScann` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#DenseScannIndex`)`` 選填。稠密 ScaNN 索引。 |

## DedicatedInfrastructure

表示索引的專用基礎架構。

| JSON representation |
|---|
| ``` { "autoscalingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#AutoscalingSpec`) }, "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#Mode`) } ``` |

| Fields ||
|---|---|
| `autoscalingSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#AutoscalingSpec`)`` 選填。自動調整資源配置規格。 |
| `mode` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#Mode`)`` 選填。專用基礎架構的模式。 |

## Mode

專用基礎架構的模式。

| Enums ||
|---|---|
| `MODE_UNSPECIFIED` | 預設使用 `PERFORMANCE_OPTIMIZED`。 |
| `STORAGE_OPTIMIZED` | 這是儲存空間最佳化的變體。 |
| `PERFORMANCE_OPTIMIZED` | 這是在 E2 或同等級系列上進行效能最佳化的版本。 |

## AutoscalingSpec

自動調整資源配置的規格。

| JSON representation |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |

| Fields ||
|---|---|
| `minReplicaCount` | `integer` 選填。副本數量下限。若未設定或設為 `0`，預設為 `2`。必須 \>= `1` 且 \<= `1000`。 |
| `maxReplicaCount` | `integer` 選填。副本數量上限。必須 \>= `minReplicaCount` 且 \<= `1000`。對於 v1beta 版本，若未設定或設為 `0`，預設為 `minReplicaCount` 與 `5` 中的較大值。對於所有其他版本，若未設定或設為 `0`，預設為 `minReplicaCount` 與 `2` 中的較大值。 |

## DenseScannIndex

稠密 ScaNN 索引設定。

| JSON representation |
|---|
| ``` { "featureNormType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#FeatureNormType`) } ``` |

| Fields ||
|---|---|
| `featureNormType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes#FeatureNormType`)`` 選填。特徵範數類型。 |

## FeatureNormType

ScaNN 索引的特徵範數類型。

| Enums ||
|---|---|
| `FEATURE_NORM_TYPE_UNSPECIFIED` | 未指定的特徵範數類型。 |
| `NONE` | 不套用範數。 |
| `UNIT_L2_NORM` | 單位 L2 範數。 |

## DistanceMetric

向量搜尋的距離度量。

| Enums ||
|---|---|
| `DISTANCE_METRIC_UNSPECIFIED` | 預設值，未指定距離度量。 |
| `DOT_PRODUCT` | 內積距離度量。 |
| `COSINE_DISTANCE` | 餘弦距離度量。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/create` | 在指定的專案和位置建立新的 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/delete` | 刪除單一 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/get` | 取得單一 Index 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/list` | 列出指定專案和位置中的 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/patch` | 更新單一 Index 的參數。 |
