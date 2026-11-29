---
title: "Model Registry 與 BigQuery ML"
original_title: "Model Registry BQML"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-registry-bqml"
lastmod: "2026-11-20T00:25:38+00:00"
---

[影片](https://www.youtube.com/watch?v=AVwwkqLOito)

[BigQuery ML](https://docs.cloud.google.com/bigquery/docs/bqml-introduction.md.txt) 是 Google Cloud 服務，可讓您使用標準 SQL 查詢在 BigQuery ML 中建立及執行機器學習模型。透過 Gemini Enterprise Agent Platform，您可以在統一平台中使用預先訓練與自訂工具。將 BigQuery ML 模型註冊到 Model Registry 後，您可以像管理其他機器學習模型一樣管理這些模型，進行版本管理、評估與部署。

透過這項整合，您可以選擇要向 Model Registry 註冊哪些 BigQuery ML 模型。註冊 BigQuery ML 模型後，您可以將 BigQuery ML 模型部署到端點，以進行線上推論。

如要瞭解如何將 BigQuery ML 模型與 Gemini Enterprise Agent Platform Model Registry 整合，請參閱 [在 Gemini Enterprise Agent Platform 中管理 BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex.md.txt)。

## 限制

- 您無法註冊 [遠端模型](https://docs.cloud.google.com/bigquery/docs/bqml-introduction.md.txt#remote_models)。

- 下列模型可以在 Model Registry 中註冊，但無法部署到 Agent Platform：

  - [匯入的 XGBoost 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost.md.txt)
  - [`ARIMA_PLUS` 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series.md.txt)
  - [`ARIMA_PLUS_XREG` 模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series.md.txt)
