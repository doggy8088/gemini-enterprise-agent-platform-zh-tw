---
title: "儲存最佳化的 Vector Search"
original_title: "Storage Optimized Vector Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/storage-optimized-vector-search"
lastmod: "2026-11-20T00:25:09+00:00"
---

Vector Search 的儲存最佳化效能層級
是為索引與搜尋大規模資料集而設計。此層級採用
以磁碟為基礎的架構，而非使用 RAM，可大幅降低
您的營運成本。當您的優先考量是大規模下的成本效益，
而非盡可能低的查詢延遲時，儲存最佳化層級
就是您的最佳選擇。

> [!IMPORTANT]
> **重要：** 目前使用 Vector Search 時，您需為 2 個複本付費。

## 何時使用儲存最佳化索引

如果您符合下列任一情況，請考慮使用儲存最佳化索引：

- **非常龐大的資料集**：您必須索引數量非常龐大的向量，
  而託管大量效能最佳化分片的成本
  高得令人卻步。

- **低 QPS 工作負載**：在查詢量低的應用程式中，使用較少分片所省下的成本
  可能相當可觀。

- **彈性的延遲需求**：您的應用程式可以容忍查詢延遲略為
  增加，也就是取得搜尋結果所需的時間。

## 效能取捨

與預設的效能最佳化索引相比，儲存最佳化索引
具有下列特性：

- **查詢延遲增加**：在相同的召回率水準下，查詢的延遲略高。

## 如何設定儲存最佳化索引

若要[建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)並使其成為儲存最佳化，請在索引設定中將 `shardSize` 參數設為
`SHARD_SIZE_SO_DYNAMIC`。

> [!IMPORTANT]
> **重要：** 請勿指定 `algorithm_config` 欄位。Vector Search 會隨時間自動挑選要使用的演算法，並根據您的資料與查詢模式調整其設定。

## 範例：建立儲存最佳化索引

下列範例示範建立新的
儲存最佳化串流索引所需的 JSON。

```json
{
  "displayName": "my-storage-optimized-index",
  "description": "An index configured to prioritize storage over performance.",
  "metadata": {
    "contentsDeltaUri": "gs://your-bucket/source-data/",
    "config": {
      "dimensions": 100,
      "approximateNeighborsCount": 150,
      "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
      "shardSize": "SHARD_SIZE_SO_DYNAMIC"
    }
  },
  "indexUpdateMethod": "STREAM_UPDATE"
}
```

在此範例中，`shardSize` 設為 `SHARD_SIZE_SO_DYNAMIC`，
指示 Vector Search 建立密度更高的索引。這讓
每個分片能容納明顯更多的資料點，進而減少
您的資料集所需的分片總數。其他欄位，例如
`dimensions` 與 `distanceMeasureType`，則依您的需求設定。

## 端點

儲存最佳化部署可與任何現有端點搭配使用。

## 部署索引

下列範例示範將
儲存最佳化索引部署到您已建立的端點所需的 JSON。

```json
{
  "deployedIndex": {
    "id": "PROJECT_UNIQUE_ID_NAME",
    "index": "projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID",
    "displayName": "INDEX_DISPLAY_NAME",
    "deploymentTier": "STORAGE"
  }
}
```

將 `deploymentTier` 設為 `STORAGE`，即可把具有
指定 `displayName` 的儲存最佳化索引部署到端點。

您也可以指定複本數量下限（`minReplicaCount`）
與複本數量上限（`minReplicaCount`），以控制要部署的
機器複本數量。不支援設定機器類型（`machineType`）。

## 後續步驟

- [建立及管理您的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)
- [索引設定參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)
