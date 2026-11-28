---
title: "使用 HParams 儀表板的 TensorBoard 超參數調整"
original_title: "TensorBoard hyperparameter tuning with the HParams dashboard"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-hyperparameter-tuning-hparam-dashboard"
lastmod: "2026-11-11T17:52:14+00:00"
---

在本筆記本中，您將使用 TensorFlow 訓練模型並執行超參數調整。
您也會將超參數與指標記錄至
Vertex AI TensorBoard。

## 筆記本：使用 HParams 儀表板進行 Vertex AI TensorBoard 超參數調整

> [!NOTE]
> 如要查看使用 TensorFlow 進行超參數調整的範例，
> 請在下列任一環境中執行「Vertex AI TensorBoard hyperparameter tuning with the HParams dashboard」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_hyperparameter_tuning_with_hparams.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)

本教學課程使用下列 Gemini Enterprise Agent Platform 服務與資源：

- Vertex AI TensorBoard
- Gemini Enterprise Agent Platform Experiments

執行的步驟包括：

- 調整 TensorFlow 執行，記錄超參數與指標。
- 啟動執行，並將所有執行記錄在同一個父目錄下。
- 在 TensorBoard 的 HParams 儀表板中將結果視覺化。

## 相關內容

- [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt)
