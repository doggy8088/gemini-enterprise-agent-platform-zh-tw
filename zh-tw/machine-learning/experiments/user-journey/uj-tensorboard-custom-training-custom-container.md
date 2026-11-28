---
title: "使用自訂容器的 TensorBoard 自訂訓練"
original_title: "TensorBoard custom training with custom container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-custom-training-custom-container"
lastmod: "2026-11-11T17:49:40+00:00"
---

在本教學課程中，您將瞭解如何使用自訂容器建立自訂訓練工作，
並在 Vertex AI TensorBoard 上近乎即時地監控訓練程序。

## 筆記本：使用自訂容器建立自訂訓練工作

> [!NOTE]
> 如要查看使用自訂容器的 TensorBoard 自訂訓練範例，
> 請在下列任一環境中執行「Vertex AI TensorBoard custom training with custom container」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_custom_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_custom_container.ipynb)

本教學課程使用下列 Google Cloud ML 服務與資源：

- Gemini Enterprise Agent Platform 訓練
- Vertex AI TensorBoard

執行的步驟包括：

- 建立 Docker 儲存庫與設定。
- 使用您自訂的訓練程式碼建立自訂容器映像檔。
- 設定服務帳戶與 Cloud Storage 值區。
- 使用您的自訂容器建立並啟動自訂訓練工作。

## 相關內容

- [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt)
- [自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)
