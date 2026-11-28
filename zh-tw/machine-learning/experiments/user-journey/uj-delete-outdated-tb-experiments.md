---
title: "刪除過期的 TensorBoard 實驗"
original_title: "Delete outdated TensorBoard experiments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-delete-outdated-tb-experiments"
lastmod: "2026-11-20T00:25:24+00:00"
---

在本教學課程中，您將瞭解如何刪除過期的 Vertex AI TensorBoard 實驗，以避免不必要的儲存成本。

## Notebook

> [!NOTE]
> 如要查看刪除 TensorBoard 中過期實驗的範例，請在下列其中一個環境中執行「Delete Outdated Experiments in TensorBoard」Notebook：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/delete_outdated_tensorboard_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fdelete_outdated_tensorboard_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/delete_outdated_tensorboard_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/delete_outdated_tensorboard_experiments.ipynb)

本教學課程使用下列 Google Cloud ML 服務：

- Vertex AI TensorBoard

執行的步驟包括：

- 如何刪除帶有預先定義鍵值標籤組合 `<label_key, label_value>` 的 Vertex AI TensorBoard 實驗。
- 如何刪除在 `create_time` 之前建立的 Vertex AI TensorBoard 實驗。
- 如何刪除在 `update_time` 之前建立的 Vertex AI TensorBoard 實驗。

## 相關內容

- [建立或刪除實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.md.txt)
