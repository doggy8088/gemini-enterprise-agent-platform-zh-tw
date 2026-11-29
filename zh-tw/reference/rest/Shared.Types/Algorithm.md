---
title: "Algorithm"
original_title: "Algorithm"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Algorithm"
lastmod: "2026-06-09T17:56:50+00:00"
---

# Algorithm

Study 可用的搜尋演算法。

| 列舉 ||
|---|---|
| `ALGORITHM_UNSPECIFIED` | Agent Platform 用於[超參數微調](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview)與 [Agent Platform Vizier](https://cloud.google.com/vertex-ai/docs/vizier) 的預設演算法。 |
| `GRID_SEARCH` | 在可行空間內進行簡單的網格搜尋。如要使用網格搜尋，所有參數都必須是 `INTEGER`、`CATEGORICAL` 或 `DISCRETE`。 |
| `RANDOM_SEARCH` | 在可行空間內進行簡單的隨機搜尋。 |
