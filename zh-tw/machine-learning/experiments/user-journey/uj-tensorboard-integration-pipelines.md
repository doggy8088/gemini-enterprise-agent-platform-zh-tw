---
title: "TensorBoard 與 Pipelines 的整合"
original_title: "TensorBoard integration with pipelines"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-integration-pipelines"
lastmod: "2026-11-20T00:25:24+00:00"
---

在本教學課程中，您將瞭解如何使用 KFP
SDK 建立訓練管線、在 Gemini Enterprise Agent Platform Pipelines 中執行該管線，並在 Vertex AI TensorBoard 上近乎即時地監控
訓練程序。

> [!NOTE]
> 如要查看 TensorBoard 與 Pipelines 整合的範例，
> 請在下列任一環境中執行「Vertex AI TensorBoard integration with Vertex AI Pipelines」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)

本教學課程使用下列 Google Cloud ML 服務與資源：

- Gemini Enterprise Agent Platform 訓練
- Vertex AI TensorBoard
- Gemini Enterprise Agent Platform Pipelines

執行的步驟包括：

- 設定服務帳戶與 Cloud Storage 值區。
- 使用您的自訂訓練程式碼建構 Kubeflow Pipelines (KPT)。
- 在 Gemini Enterprise Agent Platform Pipelines 中編譯並執行 KFP 管線，並啟用 Vertex AI TensorBoard 以進行近乎即時的監控。

## 相關內容

- [搭配 Gemini Enterprise Agent Platform Pipelines 使用 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-with-pipelines.md.txt)
