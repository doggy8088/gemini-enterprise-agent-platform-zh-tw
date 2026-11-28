---
title: "設定索引"
original_title: "Configuring indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes"
lastmod: "2026-11-20T00:24:58+00:00"
---

如要為相似性搜尋設定索引，您需要設定
下列欄位。

如需如何設定索引的說明，請參閱
[Configure index parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)。

## `NearestNeighborSearch`

| Fields ||
|---|---|
| `contentsDeltaUri` | `string` 允許插入、更新或刪除 Vector Search `Index` 的內容。這個字串必須是有效的 Cloud Storage 目錄路徑，例如 `gs://BUCKET_NAME/PATH_TO_INDEX_DIR/`。如果您在呼叫 `IndexService.UpdateIndex` 時設定這個欄位，則同一次呼叫中不能同時更新任何其他 `Index` 欄位。瞭解[如何組織個別資料檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup.md.txt#input-data-format)。 |
| `isCompleteOverwrite` | `boolean` 如果在呼叫 `IndexService.UpdateIndex` 時將這個欄位與 `contentsDeltaUri` 一起設定，則 `Index` 的現有內容將被來自 `contentsDeltaUri` 的資料取代。當這個欄位設為 true 時，整個索引會被您提供的新中繼資料檔案完全覆寫。 |
| `config` | [`NearestNeighborSearchConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#nearest-neighbor-search-config) Vector Search `Index` 的設定。 |

## `NearestNeighborSearchConfig`

| Fields ||
|---|---|
| `dimensions` | `int32` 必填。輸入向量的維度數。僅用於稠密嵌入。 |
| `approximateNeighborsCount` | `int32` 使用 tree-AH 演算法時必填。在執行精確重新排序之前，透過近似搜尋找出的預設鄰居數量。精確重新排序是一種程序，將近似搜尋演算法回傳的結果，使用成本更高的距離計算重新排序。 |
| `ShardSize` | [`ShardSize`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#shard-size) 每個分片的大小。當索引很大時，會依據指定的分片大小進行分片。在提供服務期間，每個分片由獨立的節點提供服務，並獨立擴展。 |
| `distanceMeasureType` | [`DistanceMeasureType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#distance-measure-type) 最近鄰搜尋中使用的距離測量方式。 |
| `featureNormType` | [`FeatureNormType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#feature-norm-type) 對每個向量執行的正規化類型。 |
| `algorithmConfig` | `oneOf:` - [`TreeAhConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#tree-ah-config) - [`BruteForceConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt#brute-force-config) Vector Search 用於高效搜尋的演算法設定。僅用於稠密嵌入。 - `TreeAhConfig`：使用 tree-AH 演算法的設定選項。如要進一步瞭解，請參閱這篇部落格文章 [Scaling deep retrieval with TensorFlow Recommenders and Vector Search](https://cloud.google.com/blog/products/ai-machine-learning/scaling-deep-retrieval-tensorflow-two-towers-architecture) - `BruteForceConfig`：這個選項為每個查詢在資料庫中實作標準線性搜尋。暴力搜尋沒有需要設定的欄位。如要選取這個演算法，請為 `BruteForceConfig` 傳入空物件。 |

## `DistanceMeasureType`

| Enums ||
|---|---|
| `SQUARED_L2_DISTANCE` | 歐幾里得 (L~2~) 距離 |
| `L1_DISTANCE` | 曼哈頓 (L~1~) 距離 |
| `DOT_PRODUCT_DISTANCE` | 預設值。定義為內積的負值。請注意，稀疏索引僅支援內積距離。 |
| `COSINE_DISTANCE` | 餘弦距離。我們強烈建議使用 DOT_PRODUCT_DISTANCE + UNIT_L2_NORM，而不是 COSINE 距離。我們的演算法針對 DOT_PRODUCT 距離做了更多最佳化，當與 UNIT_L2_NORM 結合時，它提供與 COSINE 距離相同的排名與數學等價性。 |

## `ShardSize`

| Enums ||
|---|---|
| `SHARD_SIZE_SMALL` | 每個分片 2 GiB |
| `SHARD_SIZE_MEDIUM` | 每個分片 20 GiB |
| `SHARD_SIZE_LARGE` | 每個分片 50 GiB |

## `FeatureNormType`

| Enums ||
|---|---|
| `UNIT_L2_NORM` | Unit L2 正規化類型。 |
| `NONE` | 預設值。未指定正規化類型。 |

## `TreeAhConfig`

以下是 tree-AH 演算法要選取的欄位。

| Fields ||
|---|---|
| `fractionLeafNodesToSearch` | `double` |
|   | 任何查詢可搜尋的葉節點預設比例。必須介於 0.0 - 1.0 之間（不含兩端）。未設定時預設值為 0.05。 |
| `leafNodeEmbeddingCount` | `int32` |
|   | 每個葉節點上的嵌入數量。未設定時預設值為 1000。 |
| `leafNodesToSearchPercent` | `int32` |
|   | 已淘汰，請使用 `fractionLeafNodesToSearch`。任何查詢可搜尋的葉節點預設百分比。必須介於 1-100 之間（含兩端）。未設定時預設值為 10（表示 10%）。 |

## `BruteForceConfig`

這個選項為每個查詢在資料庫中實作標準線性搜尋。
暴力搜尋沒有需要設定的欄位。
如要選取這個演算法，請將空物件的 `BruteForceConfig`
傳入 `algorithmConfig`。
