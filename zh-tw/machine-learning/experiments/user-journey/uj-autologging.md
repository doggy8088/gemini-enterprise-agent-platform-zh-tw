---
title: "自動記錄"
original_title: "Uj Autologging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-autologging"
lastmod: "2026-11-20T00:25:38+00:00"
---

身為資料科學團隊的一員，您想在實驗階段嘗試不同的建模方法。
為了保證可重現性，每種方法都有
不同的參數，需要您手動追蹤。Agent Platform SDK for Python
的自動記錄是一項運用 MLflow 的一行程式碼 SDK 功能，
可自動追蹤與您的
Gemini Enterprise Agent Platform Experiments 及實驗執行相關聯的指標與參數。

## 筆記本：Gemini Enterprise Agent Platform Experiments 自動記錄

> [!NOTE]
> 如需查看 Gemini Enterprise Agent Platform Experiments 中自動記錄的範例，
> 請在下列任一環境中執行「 Experiments: Autologging」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)

在「Experiments on Gemini Enterprise Agent Platform: Autologging」筆記本中，
您將瞭解如何使用 Gemini Enterprise Agent Platform Experiments 來：

- 在 Agent Platform SDK for Python 中啟用自動記錄。
- 訓練 scikit-learn 模型，並查看產生的實驗執行，其指標與參數會自動記錄到 Gemini Enterprise Agent Platform Experiments，無需設定實驗執行。
- 訓練 TensorFlow 模型，透過 `aiplatform.start_run()` 與 `aiplatform.end_run()` 手動設定實驗執行，檢查自動記錄到 Gemini Enterprise Agent Platform Experiments 的指標與參數。
- 在 Agent Platform SDK for Python 中停用自動記錄，訓練 PyTorch 模型，並確認沒有任何參數或指標被記錄。

## 相關內容

- [自動記錄資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/autolog-data.md.txt#auto-created)