---
title: "推論"
original_title: "Predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions"
lastmod: "2026-11-20T00:25:38+00:00"
---

推論是經過訓練的機器學習模型的輸出內容。本頁面概述如何在 Gemini Enterprise Agent Platform 上從您的模型取得推論的工作流程。Agent Platform 提供兩種取得推論的方法：

<br />

- **線上推論**是向部署至 [`Endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) 的模型提出的同步請求。因此，在傳送請求之前，您必須先將 [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源部署至端點。如此一來，模型便會與 [運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)建立關聯，讓模型能以低延遲提供線上推論。當您因應應用程式輸入提出請求，或是處於需要及時推論的情況時，請使用線上推論。
- 是向未部署至端點的模型提出的非同步請求。您是將請求（以 [`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt) 資源的形式）直接傳送至 `Model` 資源。當您不需要立即取得回應，且希望以單一請求處理累積的資料時，請使用批次推論。

## 在本機測試模型

在取得推論之前，於開發與測試階段將模型部署至本機端點會很有幫助。這麼做可讓您更快地反覆運算，並在不將模型部署至線上端點或產生推論費用的情況下測試模型。本機部署僅適用於本機開發與測試，不適用於正式部署。

如要在本機部署模型，請使用 Agent Platform SDK for Python，並將 [`LocalModel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.prediction.LocalModel.md.txt) 部署至 [`LocalEndpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.prediction.LocalEndpoint.md.txt)。

如需示範，請參閱 [這份筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/find_ideal_machine_type/find_ideal_machine_type.ipynb)。


即使您的用戶端不是以 Python 撰寫，您仍可使用 Agent Platform SDK for Python 啟動容器與伺服器，以便測試來自用戶端的請求。

## 從自訂訓練模型取得推論

如要取得推論，您必須先 [匯入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model)。匯入後，模型會成為 [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源，並顯示在 [Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt) 中。

接著，請閱讀下列文件，瞭解如何取得推論：
\* [取得批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)

<br />

    或

- [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment)，並 [取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions)。

  ## 從 AutoML 模型取得推論

  與自訂訓練模型不同，AutoML 模型會在訓練完成後自動匯入 Model Registry。

  除此之外，AutoML 模型的工作流程大致相同，但會因資料類型與模型目標而略有不同。取得 AutoML 推論的文件位於其他 AutoML 文件旁。以下各節提供相關文件的連結。

  ### 影像

  瞭解如何從下列類型的影像 AutoML 模型取得推論：
  - [影像分類模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/get-predictions.md.txt)
  - [影像物件偵測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/get-predictions.md.txt)

  ### 表格

  瞭解如何從下列類型的表格 AutoML 模型取得推論：
  - 表格分類與迴歸模型

    - [線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)
    - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt)
  - [表格預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt)（僅限批次推論）

  ## 從 BigQuery ML 模型取得推論

  您可以透過兩種方式從 BigQuery ML 模型取得推論：
  - 直接向 BigQuery ML 中的模型請求批次推論。
  - 直接向 Model Registry 註冊模型，無須從 BigQuery ML 匯出模型或將其匯入 Model Registry。

  ## 後續步驟

  - 瞭解 [推論的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute)。
