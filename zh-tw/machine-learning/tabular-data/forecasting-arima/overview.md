---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要查看如何使用 ARIMA+ 訓練模型的範例，
> 請在下列其中一個環境中，執行「Train a BigQuery ML ARIMA_PLUS model using Agent Platform tabular workflows」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/bqml_arima_plus.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftabular_workflows%2Fbqml_arima_plus.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tabular_workflows/bqml_arima_plus.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/bqml_arima_plus.ipynb)


[BigQuery
ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series)
是一種單變量預測模型。作為統計模型，它的訓練速度比
[以類神經網路為基礎的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)更快。
如果您需要多次快速反覆執行模型訓練，或需要一個便宜的
基準來衡量其他模型，建議您訓練 BigQuery ML ARIMA_PLUS 模型。

與 [Prophet](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt) 一樣，
BigQuery ML ARIMA_PLUS 會嘗試將每個時間序列分解為
趨勢、季節性與假日，再使用這些模型推論的彙總結果產生預測。不過，兩者之間有許多差異，其中之一是
BQML ARIMA+ 使用 ARIMA 來建立趨勢成分的模型，而 Prophet 則嘗試
使用分段邏輯式或線性模型來擬合曲線。

Google Cloud 提供用於訓練 BigQuery ML ARIMA_PLUS
模型的管線，以及用於從 BigQuery ML ARIMA_PLUS 模型取得批次推論的管線。
這兩個管線都是
[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 的執行個體，來自
[Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt) (GCPC)。

## 接下來

- 進一步瞭解 [BigQuery
  ML ARIMA_PLUS](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series)。
- 瞭解 [此工作流程使用的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#arima)。
