---
title: "列出索引"
original_title: "List Indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes"
lastmod: "2026-10-29T11:42:04+00:00"
---

## 工具：`list_indexes`

列出特定集合中的所有索引。

下列程式碼範例示範如何使用 `curl` 呼叫 `list_indexes` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_indexes", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構定義

`list_indexes` 的請求。

### ListIndexesRequest

| JSON 表示法 |
|---|
| ``` { "projectId": string, "location": string, "collectionId": string, "pageSize": integer, "pageToken": string, "filter": string, "orderBy": string } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。專案 ID 或編號。 |
| `location` | `string` 必填。Collection 所在的區域，例如 `us-central1`。 |
| `collectionId` | `string` 必填。要列出 Indexes 的 Collection ID。 |
| `pageSize` | `integer` 選填。請求的分頁大小。伺服器回傳的項目數可能少於請求數量。若未指定，伺服器會選用適當的預設值。 |
| `pageToken` | `string` 選填。識別伺服器應回傳的結果分頁的 token。 |
| `filter` | `string` 選填。篩選結果。 |
| `orderBy` | `string` 選填。結果排序方式的提示。 |

## 輸出結構定義

列出 Indexes 的回應訊息

### ListIndexesResponse

| JSON 表示法 |
|---|
| ``` { "indexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.Index`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `indexes[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.Index`)`` Index 清單 |
| `nextPageToken` | `string` 識別伺服器應回傳的結果分頁的 token。 |

### Index

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "distanceMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`), "indexField": string, "filterFields": [ string ], "storeFields": [ string ], // Union field `infra_type` can be only one of the following: "dedicatedInfrastructure": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DedicatedInfrastructure`) } // End of list of possible types for union field `infra_type`. // Union field `index_type` can be only one of the following: "denseScann": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DenseScannIndex`) } // End of list of possible types for union field `index_type`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。資源名稱 |
| `displayName` | `string` 選填。使用者指定的索引顯示名稱 |
| `description` | `string` 選填。使用者指定的索引說明 |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對表示的標籤。一個包含 `"key": value` 配對清單的物件。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 建立時間戳記，採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。\[僅供輸出\] 更新時間戳記，採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`. |
| `distanceMetric` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DistanceMetric`)`` 選填。用於建立索引的距離度量。若未指定，預設為 DOT_PRODUCT。 |
| `indexField` | `string` 必填。要建立索引的集合結構定義欄位。 |
| `filterFields[]` | `string` 選填。要推送至索引以啟用快速 ANN 內嵌篩選的欄位。 |
| `storeFields[]` | `string` 選填。要推送至索引以啟用內嵌資料擷取的欄位。 |
| Union field `infra_type`。索引的基礎架構類型。`infra_type` 只能是下列其中之一： ||
| `dedicatedInfrastructure` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DedicatedInfrastructure`)`` 選填。索引的專屬基礎架構。 |
|   ||
| Union field `index_type`。索引的類型。`index_type` 只能是下列其中之一： ||
| `denseScann` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.DenseScannIndex`)`` 選填。密集 ScaNN 索引。 |
|   ||

### DedicatedInfrastructure

| JSON 表示法 |
|---|
| ``` { "autoscalingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.AutoscalingSpec`) }, // Union field `_mode` can be only one of the following: "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.Mode`) // End of list of possible types for union field `_mode`. } ``` |

| 欄位 ||
|---|---|
| `autoscalingSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.AutoscalingSpec`)`` 選填。自動擴展規格。 |
| Union field `_mode`。`_mode` 只能是下列其中之一： ||
| `mode` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.Mode`)`` 選填。專屬基礎架構的模式。 |
|   ||

### AutoscalingSpec

| JSON 表示法 |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |

| 欄位 ||
|---|---|
| `minReplicaCount` | `integer` 選填。副本數下限。若未設定或設為 `0`，預設為 `2`。必須 \>= `1` 且 \<= `1000`。 |
| `maxReplicaCount` | `integer` 選填。副本數上限。必須 \>= `min_replica_count` 且 \<= `1000`。在 v1beta 版本中，若未設定或設為 `0`，預設為 `min_replica_count` 與 `5` 兩者中較大者。其他所有版本若未設定或設為 `0`，預設為 `min_replica_count` 與 `2` 兩者中較大者。 |

### DenseScannIndex

| JSON 表示法 |
|---|
| ``` { "featureNormType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.FeatureNormType`) } ``` |

| 欄位 ||
|---|---|
| `featureNormType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes#Output.Schema.FeatureNormType`)`` 選填。特徵範數類型。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 到 253402300799 之間（含兩端，對應 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負小數秒。此欄位是持續時間的奈秒部分，並非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍必須為非負且朝時間正向計數。必須介於 0 到 999,999,999 之間（含兩端）。 |

### Mode

專屬基礎架構的模式。

| 列舉 ||
|---|---|
| `MODE_UNSPECIFIED` | 預設使用 `PERFORMANCE_OPTIMIZED`。 |
| `STORAGE_OPTIMIZED` | 這是儲存最佳化版本。 |
| `PERFORMANCE_OPTIMIZED` | 這是在 E2 或同等級系列上進行效能最佳化的版本。 |

### FeatureNormType

ScaNN 索引的特徵範數類型。

| 列舉 ||
|---|---|
| `FEATURE_NORM_TYPE_UNSPECIFIED` | 未指定的特徵範數類型。 |
| `NONE` | 不套用範數。 |
| `UNIT_L2_NORM` | 單位 L2 範數。 |

### DistanceMetric

向量搜尋的距離度量。

| 列舉 ||
|---|---|
| `DISTANCE_METRIC_UNSPECIFIED` | 預設值，未指定距離度量。 |
| `DOT_PRODUCT` | 內積距離度量。 |
| `COSINE_DISTANCE` | 餘弦距離度量。 |

### 工具註解


[工具註解](https://modelcontextprotocol.io/specification/latest/schema#toolannotations) 會傳送給 MCP 用戶端，用來說明指定工具的基本風險。大多數用戶端會將這些提示視為不受信任，但可用來判斷何時應向使用者顯示確認提示。


連同標題字串，以下布林提示的定義如下：

- `readOnlyHint`：若為 true，工具不會修改其環境。預設值：false。
- `destructiveHint`：若為 true，工具可執行破壞性動作。若為 false，工具只能執行新增性動作。預設值：true。
- `idempotentHint`：若為 true，以相同引數重複呼叫工具，不會對其環境產生額外影響。預設值：false。
- `openWorldHint`：若為 true，工具可與外部實體的「開放世界」互動。若為 false，工具只能與內部實體互動。例如，網路搜尋工具屬於開放世界，而記憶體工具則不是。

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌