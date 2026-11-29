---
title: "表格 BigQuery 預測"
original_title: "Tabular BQ Prediction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction"
lastmod: "2026-11-20T17:27:02+00:00"
---

> [!NOTE]
> 本教學需 30 至 60 分鐘完成。

<br />

本教學是一份從頭到尾的指南，說明如何使用
Agent Platform SDK for Python 建立自訂訓練模型。您將在筆記本 (IPYNB) 檔案中執行程式碼，該檔案使用 Docker 容器來訓練並建立模型。本教學適合剛接觸 Gemini Enterprise Agent Platform、且熟悉筆記本、Python 與機器學習 (ML) 工作流程的資料科學家。

流程一開始會使用 Google Cloud 控制台建立包含您工作內容的專案。在專案中，您可以使用 Vertex AI Workbench
建立 Jupyter 筆記本。筆記本環境是您執行程式碼的地方，程式碼會下載並準備資料集，然後使用該資料集建立並訓練模型。在教學結束時，訓練好的模型會產生預測結果。

本教學的目標是逐步引導您完成建立預測所需的所有步驟，耗時不到一小時。使用的資料集相對較小，因此訓練模型不需要很長時間。完成後，您可以將所學應用到更大的資料集。資料集越大，預測就越準確。

## 教學步驟

1. [必要條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt) - 建立您的 Google Cloud
   帳戶與專案。

2. [建立筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook) -
   建立並準備 Jupyter 筆記本及其環境。您可以使用筆記本執行程式碼，以建立資料集、建立並訓練模型，以及產生預測結果。

3. [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-dataset.md.txt) - 下載公開的
   BigQuery 資料集，然後用它建立 Gemini Enterprise Agent Platform 表格資料集。該資料集包含您用來訓練模型的資料。

4. [建立訓練指令碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-training-script.md.txt) - 建立
   一個 Python 指令碼，將其傳遞給訓練工作。指令碼會在訓練工作訓練並建立模型時執行。

5. [訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/train-and-deploy-model.md.txt) - 使用表格
   資料集訓練並部署模型。您可以使用模型建立預測結果。

6. [進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/make-prediction.md.txt) - 使用模型建立
   預測結果。本節也會逐步引導您刪除在執行本教學時建立的資源，以免產生不必要的費用。

## 您的成果

本教學將逐步說明如何使用 Agent Platform SDK for Python 完成下列事項：

- 建立 Cloud Storage 值區以儲存資料集
- 預處理訓練用資料
- 使用處理後的資料在 BigQuery 中建立資料集
- 使用 BigQuery 資料集建立 Gemini Enterprise Agent Platform 表格資料集
- 建立並訓練自訂訓練模型
- 將自訂訓練模型部署至端點
- 產生預測結果
- 取消部署模型
- 刪除本教學中建立的所有資源，以免產生進一步費用

## 計費資源

本教學會使用與 Gemini Enterprise Agent Platform、BigQuery 和 Cloud Storage Google Cloud 服務相關的計費資源。如果您是 Google Cloud 的新使用者，或許可以免費使用其中一項或多項服務。Gemini Enterprise Agent Platform 為新客戶提供 300 美元的免費抵免額，Cloud Storage 和 BigQuery 則有[免費方案](https://cloud.google.com/free)。詳情請參閱下列內容：

- [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 與 [免費雲端功能與試用方案](https://cloud.google.com/free/docs/free-cloud-features#free-trial)
- [BigQuery 定價](https://cloud.google.com/bigquery/pricing) 與 [BigQuery 免費方案用量](https://cloud.google.com/free/docs/free-cloud-features#bigquery)
- [Cloud Storage 定價](https://cloud.google.com/storage/pricing) 與 [Cloud Storage 免費方案用量](https://cloud.google.com/free/docs/free-cloud-features#storage)
- [Google Cloud 定價計算機](https://cloud.google.com/products/calculator)

為避免產生進一步費用，本教學的最後一個步驟會逐步引導您移除所建立的所有計費 Google Cloud 資源。
