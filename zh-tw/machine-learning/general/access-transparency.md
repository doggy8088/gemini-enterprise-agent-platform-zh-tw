---
title: "存取透明度"
original_title: "Access Transparency"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-transparency"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁概述 [Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt)
為 Agent Platform 提供的支援。

## 總覽

Access Transparency 為您提供記錄，擷取 Google
人員存取您的內容時所採取的動作。

[Cloud Audit Logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt) 會顯示您
機構的成員何時存取您 Google Cloud 專案中的內容。同樣地，
Access Transparency 提供
Google 人員所採取動作的[記錄](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs.md.txt)。

如果專案位於某個機構之下，您可以
為該 Google Cloud 專案[啟用 Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/enable.md.txt)。

## 支援的服務

Access Transparency 支援下列 Gemini Enterprise Agent Platform 服務：

- [Gemini Enterprise Agent Platform Colab Enterprise](https://docs.cloud.google.com/colab/docs/introduction.md.txt)
- [Gemini Enterprise Agent Platform 上的生成式 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)
- [Gemini Enterprise Agent Platform 上的 AutoML 訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt)
- [Gemini Enterprise Agent Platform 自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)
- [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore.md.txt)
- [Gemini Enterprise Agent Platform 上的模型監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt)
- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)
- [Gemini Enterprise Agent Platform Inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)
- [Gemini Enterprise Agent Platform 上的 Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)
- [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt)
- [Gemini Enterprise Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt)
- [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai)
- [Gemini Enterprise Agent Platform ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)
- [Agent Platform Vizier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt)
- [Gemini Enterprise Agent Platform 上的 Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)
- [Gemini Enterprise Agent Platform 模型微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)

## Access Transparency 在 Agent Platform 中的限制

Google 人員對 Gemini Enterprise Agent Platform 中您資料的所有存取都會記錄下來，
但下列情境除外：

- [在所有支援的 Google Cloud 服務中，Access Transparency 記錄被排除的
  情境](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/exclusions)
- 使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)供應自訂訓練模型的[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)或[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)請求
- 搭配[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)使用 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)
- 使用 AutoML 預測相關資源，例如預測資料集與預測模型。
- 使用下列元件：
  - [Agent Platform Vizier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt)
  - [Gemini Enterprise Agent Platform 上的 RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)
  - [Gemini Enterprise Agent Platform 上的 Agent Retrieval](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview.md.txt)

## 後續步驟

- 瞭解 [Access Transparency 記錄的內容](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/reading-logs.md.txt)。
- 瞭解[何時會使用 Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt#when-to-use)。
