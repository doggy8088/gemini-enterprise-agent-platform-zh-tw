---
title: "比較 Pipeline 執行"
original_title: "Compare pipeline runs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs"
lastmod: "2026-11-20T00:25:24+00:00"
---

身為資料科學家，我有一個會接收多個參數的訓練 Pipeline，我想將這些 Pipeline 的執行彼此比較。

您可以在 Google Cloud 控制台的 experiments 頁面，查看與某個實驗相關聯的 Pipeline 執行。

![將 Pipeline 彼此比較](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiment-runs-list.png)

## Notebook：將 Pipeline 工作直接記錄到實驗

> [!NOTE]
> 如要查看在 Vertex AI Experiments 中比較 Pipeline 執行的範例，請在下列其中一個環境中執行「Compare pipeline runs with Experiments」Notebook：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_pipeline_runs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)

在「Compare pipeline runs with Vertex AI Experiments」Notebook 中，您將瞭解如何使用 Vertex AI Experiments 來：

- 記錄 Pipeline 工作。
- 比較不同的 Pipeline 工作。

涉及的步驟：

- 將訓練元件形式化。
- 建構訓練 Pipeline。
- 執行數個 Pipeline 工作並記錄其結果。
- 比較不同的 Pipeline 工作。

## 相關內容

- [將 Pipeline 執行加入實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment.md.txt)
