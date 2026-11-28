---
title: "自訂訓練自動記錄"
original_title: "Custom training autologging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-custom-training-autologging"
lastmod: "2026-11-20T00:25:30+00:00"
---

身為以大型模型進行實驗的資料科學家，您需要一種方法，能在可擴展的訓練服務上執行實驗，以記錄參數與指標。這能實現可重現性。

透過 Gemini Enterprise Agent Platform 訓練與實驗自動記錄的整合，您可以使用 `enable_autolog` 引數，大規模執行 ML 實驗並自動記錄其參數與指標。

## Notebook：Vertex AI Experiments：自訂訓練自動記錄 - 本機指令碼

> [!NOTE]
> 如要查看使用本機指令碼開始自訂自動記錄的範例，請在下列其中一個環境中執行「 Experiments: Autologging」Notebook：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_custom_training_autologging_local_script.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_custom_training_autologging_local_script.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/get_started_with_custom_training_autologging_local_script.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_custom_training_autologging_local_script.ipynb)

本教學課程使用下列 Google Cloud ML 服務與資源：

- Vertex AI Experiments
- Gemini Enterprise Agent Platform 訓練

執行的步驟包括：

1. 在指令碼中將模型實驗形式化。
2. 在 Gemini Enterprise Agent Platform 訓練上使用本機指令碼執行模型訓練。
3. 在 Vertex AI Experiments 中查看 ML 實驗參數與指標。

## 相關內容

- [執行具備實驗追蹤的訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/run-training-job-experiments.md.txt)
