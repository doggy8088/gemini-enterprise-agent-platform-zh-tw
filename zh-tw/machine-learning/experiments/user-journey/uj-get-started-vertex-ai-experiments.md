---
title: "開始使用 Vertex AI Experiments"
original_title: "Get started with Vertex AI Experiments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-get-started-vertex-ai-experiments"
lastmod: "2026-11-11T17:49:17+00:00"
---

本教學課程示範如何在正式環境中使用 Gemini Enterprise Agent Platform，並涵蓋 Vertex AI Experiments 的入門內容。

## Notebook：開始使用 Vertex AI Experiments

> [!NOTE]
> 如要查看開始使用 Vertex AI Experiments 的範例，請在下列其中一個環境中執行「Get started with Experiments」Notebook：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)

本教學課程使用下列 Google Cloud ML 服務：

- Vertex AI Experiments
- Vertex ML Metadata
- Gemini Enterprise Agent Platform 訓練

執行的步驟包括：

- 本機（Notebook）訓練
  - 建立實驗。
  - 在實驗中建立第一次執行。
  - 記錄參數與指標。
  - 建立構件譜系。
  - 以視覺化方式呈現實驗結果。
  - 執行第二次執行。
  - 比較實驗中的兩次執行。
- 雲端（Agent Platform）訓練
  - 在訓練指令碼中：
    - 建立實驗。
    - 記錄參數與指標。
    - 建立構件譜系。
  - 建立 Gemini Enterprise Agent Platform 訓練自訂工作。
  - 執行自訂工作。
  - 以視覺化方式呈現實驗結果。

## 相關內容

- [Vertex AI Experiments 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments.md.txt)
