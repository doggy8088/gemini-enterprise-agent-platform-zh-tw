---
title: "追蹤自訂訓練的參數與指標"
original_title: "Uj Track Params Metrics Custom Training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-track-params-metrics-custom-training"
lastmod: "2026-11-20T00:25:24+00:00"
---

本筆記本示範如何使用 Agent Platform SDK for Python，追蹤 Gemini Enterprise Agent Platform 自訂訓練工作的指標與參數，並運用這些資料進行詳細分析。

## 筆記本：

> [!NOTE]
> 如要查看追蹤自訂訓練工作參數與指標的範例，
> 請在下列任一環境中執行「Track parameters and metrics for custom training job」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)

本教學課程使用下列 Google Cloud ML 服務與資源：

- Gemini Enterprise Agent Platform 資料集
- Gemini Enterprise Agent Platform 模型
- Gemini Enterprise Agent Platform 端點
- Gemini Enterprise Agent Platform 自訂訓練 Job
- Vertex AI Experiments

執行的步驟包括：

1. 追蹤自訂訓練工作的訓練參數與預測指標。
2. 擷取 Vertex AI Experiments 中的所有參數與指標並進行分析。

## 相關內容

- [Vertex ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)
- [自訂訓練總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)
- [端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes.md.txt#endpoint)
- [建立及管理實驗執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt#vertex-ai-sdk-for-python)
