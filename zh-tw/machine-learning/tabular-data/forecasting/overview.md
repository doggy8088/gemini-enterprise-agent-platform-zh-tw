---
title: "預測總覽"
original_title: "Forecasting overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如需查看如何建立、訓練及使用 AutoML
> 時間序列預測模型進行批次預測的範例，
> 請在下列其中一種環境中執行「 tabular forecasting model for batch prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_forecasting_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb)


**預測**模型會預測一連串的值。舉例來說，
假設您是零售商，您可能想預測未來 3 個月內產品的每日需求，
以便事先適當備貨。

## 建立預測模型並進行推論的工作流程

在 Agent Platform 中建立預測模型的流程如下：

| 步驟 | 說明 |
|---|---|
| 1. [為預測模型準備表格訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt) | 為預測模型訓練準備表格訓練資料。 |
| 2. [為訓練預測模型建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset.md.txt) | 建立新的資料集，並將準備好的訓練資料與其建立關聯。 |
| 3. [訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt) | 使用您的資料集，在 Gemini Enterprise Agent Platform 中訓練預測模型。 |
| 4. [評估模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt) | 評估新訓練的預測模型的推論準確度。 |
| 5. [取得預測模型的推論結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt) | 向預測模型請求批次推論。 |

使用 AutoML 進行預測不支援線上推論。如果您想
向預測模型請求線上推論，請使用
[預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt)。
