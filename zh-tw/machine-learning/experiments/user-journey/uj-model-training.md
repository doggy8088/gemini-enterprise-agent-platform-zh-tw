---
title: "模型訓練"
original_title: "Model training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-model-training"
lastmod: "2026-11-20T00:24:58+00:00"
---

身為資料科學家，這是常見的工作流程：在本機（我的筆記本中）訓練模型、記錄參數、將訓練時間序列指標記錄到 ，
並記錄評估指標。

身為資料科學家，我希望能重複使用公司內其他人撰寫的資料預處理程式碼，簡化並標準化我們所做的各種複雜資料整理工作。我希望能：

1. 在筆記本中使用 Python 資料預處理程式庫，清理記憶體中的資料集（Pandas Dataframe）。
2. 使用 Keras 訓練模型（同樣在筆記本中）。

## 筆記本：使用預處理資料進行模型實驗

> [!NOTE]
> 如要查看為自訂訓練建立 Vertex AI Experiments 血統（lineage）的範例，
> 請在下列任一環境中執行「Build Experiment lineage for custom training」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/build_model_experimentation_lineage_with_prebuild_code.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fbuild_model_experimentation_lineage_with_prebuild_code.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/build_model_experimentation_lineage_with_prebuild_code.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/build_model_experimentation_lineage_with_prebuild_code.ipynb)

在「Build Vertex AI Experiments lineage for custom training」
筆記本中，您將瞭解如何將預處理程式碼整合至
Vertex AI Experiments。
此外，您也會建立實驗血統，讓您能記錄、分析、
除錯並稽核 ML 旅程中產生的中繼資料與構件。

您可以在 Google Cloud 控制台中查看構件血統。

![Agent Platform view artifact lineage](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/artifact-lineage-graph.png)

## 相關內容

- [手動將資料記錄至實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)
  - [記錄摘要指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#summary-metrics)
  - [記錄時間序列指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#time_series_metrics)
  - [記錄參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#parameters)
  - [記錄分類指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#classification-metrics)

<!-- -->

- [追蹤執行與構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts.md.txt)
