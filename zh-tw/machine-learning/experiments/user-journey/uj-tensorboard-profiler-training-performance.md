---
title: "使用 Cloud Profiler 分析模型訓練效能"
original_title: "Uj Tensorboard Profiler Training Performance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-profiler-training-performance"
lastmod: "2026-11-11T17:49:25+00:00"
---

在本教學課程中，您將瞭解如何為自訂訓練工作啟用 Profiler。

## 筆記本：使用 Cloud Profiler 分析模型訓練效能

> [!NOTE]
> 如要查看使用 的模型訓練效能分析範例，
> 請在下列任一環境中執行「Profile model training performance using Cloud Profiler」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)

本教學課程使用下列 Google Cloud ML 服務與資源：

- Gemini Enterprise Agent Platform 訓練
- Vertex AI TensorBoard

執行的步驟包括：

- 設定服務帳戶與 Cloud Storage 值區。
- 建立 Vertex AI TensorBoard 執行個體。
- 建立並執行已啟用 Profiler 的自訂訓練工作。
- 查看 Profiler 資訊主頁，針對模型訓練效能進行除錯。

## 相關內容

- [使用 Profiler 分析模型訓練效能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt)
