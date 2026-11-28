---
title: "BigQuery ML"
original_title: "Bqml"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/bqml"
lastmod: "2026-11-20T00:25:09+00:00"
---

使用本頁瞭解 Gemini Enterprise Agent Platform 與 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt) 之間的差異，並瞭解如何將 Gemini Enterprise Agent Platform 與您現有的 BigQuery 工作流程整合。Gemini Enterprise Agent Platform 與 BigQuery 可協同運作，滿足您的機器學習與 MLOps 使用案例。

如要進一步瞭解 Gemini Enterprise Agent Platform 與 BigQuery 之間的模型訓練差異，請參閱[選擇訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)。

## Gemini Enterprise Agent Platform 與 BigQuery 之間的差異

本節涵蓋 Gemini Enterprise Agent Platform、BigQuery 與 BigQuery ML 服務。

### Gemini Enterprise Agent Platform：端對端 AI/ML 平台

Agent Platform 是用於模型開發與治理的 AI/ML 平台。常見使用案例包括：

- 機器學習工作，例如預測、推論、推薦與異常偵測
- 生成式 AI 工作，例如：

  - 文字生成、分類、摘要與擷取
  - 程式碼生成與補全
  - 圖片生成
  - 嵌入生成

您可以使用 BigQuery 為 Agent Platform 模型準備訓練資料，並可[將這些資料作為特徵提供至 Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)。

您可以在 Agent Platform 中以三種方式訓練模型：

- [AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt)：在圖片、表格與影片資料集上訓練模型，無須撰寫程式碼。
- [自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service.md.txt)：執行針對您特定使用案例量身打造的自訂訓練程式碼。
- [Ray on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)：使用 Ray 擴展機器學習等 AI 與 Python 應用程式。

您也可以匯入在其他平台（例如 BigQuery ML 或 XGBoost）上訓練的模型。

您可以將自訂訓練的模型註冊到 [Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。您也可以匯入在 Gemini Enterprise Agent Platform 外部訓練的模型，並將其註冊到 Model Registry。AutoML 模型無須註冊；它們在建立時會自動註冊。

在登錄檔中，您可以管理模型版本、部署到端點以進行線上推論、執行模型評估、使用 Gemini Enterprise Agent Platform Model Monitoring 監控部署，並使用 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。

**可用語言：**

- [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-sdk.md.txt) 支援 Python、Java、Node.js 與 Go。

### BigQuery：無伺服器、多雲企業資料倉儲

[BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt) 是全代管的企業資料倉儲，透過機器學習、地理空間分析與商業智慧等內建功能，協助您管理與分析資料。BigQuery 資料表可透過 SQL 查詢，主要使用 SQL 的資料科學家只需幾行程式碼即可執行大型查詢。

您也可以將 BigQuery 作為資料存放區，在 Agent Platform 中建構表格與自訂模型時加以參照。如要進一步瞭解如何將 BigQuery 作為資料存放區，請參閱 [BigQuery 儲存空間總覽](https://docs.cloud.google.com/bigquery/docs/storage_overview)。

**可用語言：**

- BigQuery 的 SDK。如要進一步瞭解，請參閱 [BigQuery API 用戶端程式庫](https://docs.cloud.google.com/bigquery/docs/reference/libraries.md.txt)。
- GoogleSQL
- Legacy SQL

如要進一步瞭解，請參閱 [BigQuery SQL 方言](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/introduction#bigquery-sql-dialects)。

### BigQuery ML：直接在 BigQuery 中進行機器學習

BigQuery ML 可讓您在 BigQuery 中開發與呼叫模型。透過 BigQuery ML，您可以使用 SQL 直接在 BigQuery 中訓練 ML 模型，無須移動資料，也不必擔心底層訓練基礎架構。您可以為 BigQuery ML 模型建立批次推論，從 BigQuery 資料中獲得洞察。

您也可以透過 BigQuery ML 存取 Agent Platform 模型。您可以針對 [Agent Platform 內建模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model.md.txt)（例如 Gemini），或針對 [Agent Platform 自訂模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https.md.txt)，建立 BigQuery ML 遠端模型。您在 BigQuery 中使用 SQL 與遠端模型互動，就像使用其他 BigQuery ML 模型一樣，但遠端模型的所有訓練與推論都在 Agent Platform 中處理。

**可用語言：**

- GoogleSQL
- [BigQuery 用戶端程式庫](https://docs.cloud.google.com/bigquery/docs/reference/libraries.md.txt)

如要進一步瞭解使用 BigQuery ML 的優點，請參閱 [BigQuery 中的 AI 與 ML 簡介](https://docs.cloud.google.com/bigquery/docs/bqml-introduction.md.txt)。

## 在 Agent Platform 中管理 BigQuery ML 模型的優點

您可以將 BigQuery ML 模型註冊到 Model Registry，以便在 Agent Platform 中管理這些模型。在 Agent Platform 中管理 BigQuery ML 模型有兩大優點：

- **線上模型服務**：BigQuery ML 僅支援模型的批次推論。如要取得線上推論，您可以在 BigQuery ML 中訓練模型，並透過 Model Registry 將其部署到 Agent Platform 端點。

- **MLOps 功能**：模型透過持續訓練保持最新狀態時最有價值。Agent Platform 提供 MLOps 工具，可自動化模型的監控與重新訓練，讓推論的準確度隨時間維持。透過 Agent Platform Pipelines，您可以使用 BigQuery 運算子，將任何 BigQuery 工作（包括 BigQuery ML）插入 ML 管線。透過 Gemini Enterprise Agent Platform Model Monitoring，您可以隨時間監控 BigQuery ML 的推論結果。

![Google Cloud products and where they fit in an MLOps workflow](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/mlops_bq2_new.png)

如要瞭解如何將 BigQuery ML 模型註冊到 Model Registry，請參閱[使用 Agent Platform 管理 BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex.md.txt)。

## 相關筆記本教學課程

| 您想做什麼？ | 資源 |
|---|---|
| 使用 BigQuery ML，透過 Agent Platform 上的基礎模型，在 BigQuery 資料表或非結構化資料上生成文字 | [使用 BigQuery ML 與 Agent Platform 中的基礎模型生成文字](https://docs.cloud.google.com/bigquery/docs/generate-text-tutorial) |
| 使用 BigQuery ML，針對文字與圖片生成向量嵌入 | [從 BigQuery ML 呼叫 Agent Platform 中的多模態嵌入端點，生成用於語意搜尋的嵌入](https://github.com/GoogleCloudPlatform/bigquery-ml-utils/blob/master/notebooks/bqml-generate-embedding-with-multimodalembedding-model.ipynb) |
| 使用兩個 Agent Platform Tabular Workflows 管線，以不同設定訓練 AutoML 模型。 | [Tabular Workflow: AutoML Tabular Pipeline](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_tabular_on_vertex_pipelines.ipynb) |
| 使用 Agent Platform SDK for Python 訓練用於表格*迴歸*的 AutoML 模型，並從模型取得批次推論。 | [Agent Platform SDK for Python: AutoML training tabular regression model for batch prediction using BigQuery](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb) |
| 在 BigQuery ML 中訓練並評估傾向模型，預測手機遊戲的使用者留存。 | [使用 Google Analytics 4 與 BigQuery ML 為遊戲開發人員進行流失預測](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/gaming_churn_prediction/churn_prediction_for_game_developers.ipynb) |
| 使用 BigQuery ML，針對 CDM 定價資料執行定價最佳化。 | [CDM 定價資料的定價最佳化分析](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/pricing_optimization/pricing-optimization.ipynb) |

## 後續步驟

- 如要開始使用 Gemini Enterprise Agent Platform，請參閱：
  - [選擇訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)
  - [將 BigQuery ML 模型與 Model Registry 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-registry-bqml.md.txt)
