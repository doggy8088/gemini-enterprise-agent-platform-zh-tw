---
title: "比較模型"
original_title: "Compare models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models"
lastmod: "2026-11-20T00:24:58+00:00"
---

身為資料科學家，這是常見的工作流程：在本機（我的 Notebook 中）訓練模型、記錄參數、將訓練時間序列指標記錄到 ，並記錄評估指標。

您可以在 Google Cloud 控制台的 experiments 頁面，查看與某個實驗相關聯的實驗執行。

![訓練、將參數與時間序列指標記錄到 TensorBoard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/console-compare.png)

## Notebook：比較本機訓練的模型

> [!NOTE]
> 如要查看比較模型的範例，請在下列其中一個環境中執行「: Track parameters and metrics for locally trained models」Notebook：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_local_trained_models.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)

在「Gemini Enterprise Agent Platform: Track parameters and metrics for locally trained models」Notebook 中，您將瞭解如何使用 Vertex AI Experiments 來：

- 記錄模型參數。
- 將每個 epoch 的損失與指標記錄到 TensorBoard。
- 記錄評估指標。
- 比較兩個實驗執行。

## 相關內容

- [將資料記錄到實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)
  - [為時間序列指標指派備援 Vertex AI TensorBoard 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#assign_backing_resource_for_time_series_metric)
  - [記錄摘要指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#summary_metrics)
  - [記錄時間序列指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#time_series_metrics)
  - [記錄參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#parameters)
