---
title: "清理"
original_title: "Cleanup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup"
lastmod: "2026-11-20T00:25:30+00:00"
---

清理您為訓練影像分類模型並取得預測結果而建立的 Google Cloud 資源。請依循下列步驟，避免部分資源產生非預期的費用。

本教學課程包含以下幾個頁面：

1. [設定您的專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl.md.txt)

2. [建立影像分類資料集並匯入影像。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)

3. [訓練 AutoML 影像分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)

4. [評估並分析模型效能。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)

5. [將模型部署至端點並傳送預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)

6. 清理您的專案。

每個頁面都假設您已完成本教學課程前幾頁的操作說明。

## 刪除 Gemini Enterprise Agent Platform 資源

本節說明如何取消部署模型，然後刪除下列專案資源：端點、模型、資料集和 Cloud Storage 值區。

### 取消部署模型

刪除模型與端點之前，您必須先取消部署模型。

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往 **Training** 頁面。

   [前往 Training 頁面](https://console.cloud.google.com/agent-platform/training)
2. 選取您訓練好的 AutoML 模型。這會帶您前往 **Evaluate** 分頁。

3. 按一下 **Deploy \& test** 分頁。

4. 找到您的模型。在該模型的資料列中，按一下三個垂直圓點，然後按一下 **Undeploy model**。

5. 在 **Undeploy model** 中，按一下 **Confirm**。

### 刪除端點

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往 **Endpoints** 頁面。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/endpoints)
2. 找到您的端點 `hello_automl_image`。在該資料列中，按一下三個垂直圓點，然後按一下 **Remove endpoint**。

3. 在 **Remove endpoint** 中，按一下 **Confirm**。

### 刪除模型

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往 **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 找到您的模型。在該資料列中，按一下三個垂直圓點，然後按一下 **Delete model**。

3. 在 **Delete model and all of its associated versions** 中，按一下 **Delete**。

### 刪除資料集

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往 **Datasets** 頁面。

   [前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 找到您的資料集。在該資料列中，按一下三個垂直圓點，然後按一下 **Delete dataset**。

3. 在 **Delete dataset** 中，按一下 **Delete**。

## 清理 Cloud Shell 工作階段

Cloud Shell 不會產生費用，且[在一段閒置期間後自動刪除您的主目錄磁碟](https://docs.cloud.google.com/shell/docs/limitations).

## 刪除 Cloud Storage 值區

1. 在 Google Cloud 主控台中，前往 Cloud Storage **Buckets** 頁面。

   [前往 Buckets](https://console.cloud.google.com/storage/browser)
2. 勾選您要刪除的值區核取方塊。
3. 如要刪除值區，請按一下 **Delete**，然後依循相關操作說明。

<br />

## 後續步驟

- 如要瞭解在 Gemini Enterprise Agent Platform 上訓練 ML 模型的其他方式，請嘗試其他[Gemini Enterprise Agent Platform 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials.md.txt)。

- 閱讀[Gemini Enterprise Agent Platform 運作方式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning).