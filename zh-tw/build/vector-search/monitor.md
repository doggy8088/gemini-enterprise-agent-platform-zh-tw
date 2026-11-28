---
title: "監控索引端點"
original_title: "Monitor"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform 提供兩個指標，用於監控已部署索引的 `IndexEndpoint`：

- `aiplatform.googleapis.com/matching_engine/current_shards`

  `DeployedIndex` 的分片數量。隨著資料新增與刪除，
  Vector Search 會自動重新分片索引，
  以達到最佳效能。此指標表示已部署索引目前的分片數量。
- `aiplatform.googleapis.com/matching_engine/current_replicas`

  `DeployedIndex` 正在使用的作用中副本伺服器總數。為了因應查詢量，
  Vector Search 會依據部署索引時指定的副本數量下限與上限設定，
  自動增加或減少副本伺服器。

  如果索引有多個分片，每個分片可由不同數量的副本伺服器提供服務。此指標是指定索引所有分片的副本伺服器總數。

### 後續步驟

- 瞭解[如何查詢索引以找出其最近鄰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint)。
- 瞭解[如何在 Metrics Explorer 中選取、查詢及顯示這些指標](https://docs.cloud.google.com/monitoring/charts/metrics-selector)。
