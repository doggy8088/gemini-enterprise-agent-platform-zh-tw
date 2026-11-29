---
title: "清理專案"
original_title: "Cleanup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁將逐步說明如何清理您為了訓練圖片分類模型並提供預測而建立的 Google Cloud 資源。
本教學課程包含以下幾個頁面：

<br />

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)

2. [訓練自訂圖片分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training)

3. [透過自訂圖片分類模型提供預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving)

4. 清理專案。

本教學課程的每一頁都假設您已完成前面幾頁的指示。
本文件的其餘部分假設您使用的是在學習[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom)時建立的 Cloud Shell 環境。如果您原本的 Cloud Shell 工作階段已關閉，可以依照下列步驟回到該環境：

<br />

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
2. 在 Cloud Shell 工作階段中，執行下列指令：

   ```bash
   cd hello-custom-sample
   ```

## 刪除 Agent Platform 資源

本節說明如何刪除您為本教學課程建立的所有 Agent Platform 資源。

### 從端點取消部署模型

本節說明如何從端點取消部署模型。您可以將這個動作視為將模型與端點解除連結的方式。

您必須先完成本節，才能[刪除端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup#delete-endpoint)或[刪除模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt#delete-model)。

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Endpoints** 頁面。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints)
2. 按一下 `hello_custom`，前往端點詳細資料頁面。

3. 在您模型的資料列 (`hello_custom`) 上，按一下 **Undeploy model**。

4. 在 **Undeploy model from endpoint** 對話方塊中，按一下 **Undeploy**。

### 刪除端點

刪除端點之前，您必須[從端點取消部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup#undeploy-model)。刪除端點後，您在最多 7 天內無法重複使用該端點名稱。

從端點取消部署模型後，請依照下列步驟刪除端點：

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Endpoints** 頁面。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints)
2. 再次找到您的端點 `hello_custom` 的 the 列。在該列上，按一下
   **View more**，然後按一下 **Remove endpoint**。

3. 在 **Remove endpoint** 對話方塊中，按一下 **Confirm**。

### 刪除模型

在執行本節之前，您必須[從端點取消部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup#undeploy-model)。完成後，請依照下列步驟刪除模型：

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Models** 頁面。

   [前往 Models](https://console.cloud.google.com/agent-platform/models)
2. 找到您的模型 `hello_custom` 的 the 列。在該列上，按一下 **View
   more**，然後
   按一下 **Delete model**。

3. 在 **Delete model** 對話方塊中，按一下 **Delete**。

### 刪除自訂訓練管線與工作

您的訓練管線與自訂工作只是先前訓練過程的記錄。如果您想刪除自訂工作，請依照下列步驟操作：

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 找到您的訓練管線 `hello_custom` 的 the 列。在該列上，
   按一下 **View more**，然後按一下 **Delete training
   pipeline**。

3. 在 **Delete training job** 對話方塊中，按一下 **Delete**。

4. 若要前往 **Custom jobs** 頁面，請在 Google Cloud 控制台中按一下 **Custom job**，或按一下下列連結：

   [前往 Custom jobs](https://console.cloud.google.com/agent-platform/training/custom-jobs)
5. 找到您的自訂工作 `hello_custom-custom-job` 的 the 列。在該列上，
   按一下 **View more**，然後按一下 **Delete custom job**。

6. 在 **Delete training job** 對話方塊中，按一下 **Delete**。

## 清理 Cloud Shell 工作階段

Cloud Shell 不會產生任何費用，而且會[在一段閒置期間後自動刪除您的主目錄磁碟](https://docs.cloud.google.com/shell/docs/limitations)。不過，如果您打算在不久的將來將 Cloud Shell 用於其他用途，建議您手動移除為本教學課程建立的檔案。

在 Cloud Shell 工作階段中，執行下列指令：

```bash
cd ..
rm -rf hello-custom-sample
```

## 刪除 Cloud Storage 值區

在 Cloud Shell 工作階段中，執行下列指令：

```bash
gcloud storage rm gs://BUCKET_NAME --recursive --continue-on-error
```

請將 <var translate="no">BUCKET_NAME</var> 替換為您在閱讀[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom)時建立的 Cloud Storage 值區名稱。

## 刪除 Cloud Run function

在 Cloud Shell 工作階段中，執行下列指令：

```bash
gcloud functions delete classify_flower --region=us-central1 --quiet
```

## 後續步驟

- 若要瞭解在 Agent Platform 上訓練 ML 模型的其他方式，請試用其他 [Agent Platform 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials.md.txt)。

- 閱讀 [Agent Platform 運作方式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning)。
