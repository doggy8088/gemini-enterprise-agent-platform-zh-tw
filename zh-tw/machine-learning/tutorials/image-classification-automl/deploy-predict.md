---
title: "部署與預測"
original_title: "Deploy Predict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict"
lastmod: "2026-11-20T00:25:30+00:00"
---

AutoML 影像分類模型訓練完成後，使用 Google Cloud 主控台建立端點，並將模型部署至該端點。模型部署至這個新端點後，將圖片傳送給模型以進行標籤預測。

本教學包含以下幾個頁面：

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl.md.txt)

2. [建立影像分類資料集並匯入圖片。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)

3. [訓練 AutoML 影像分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)

4. [評估並分析模型效能。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)

5. 將模型部署至端點並傳送預測。

6. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)

每個頁面都假設您已完成本教學前面頁面的操作說明。

## 將模型部署至端點

在「Models」頁面中存取已訓練的模型，將其部署至新的或現有的端點：

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往
   **Training** 頁面。

   [前往 Training 頁面](https://console.cloud.google.com/agent-platform/training)
2. 選取已訓練的 AutoML 模型。畫面會進入 **Evaluate** 分頁，
   您可以在其中查看模型效能指標。

3. 選擇 **Deploy \& test** 分頁。

4. 按一下 **Deploy to endpoint**。

5. 選擇 **Create new
   endpoint** ，將端點名稱設定為 `hello_automl_image`，然後按一下
   **Continue**。

6. 在 **Model settings** 中，接受 **Traffic split** 的
   **100%** ，在 **Number of compute nodes** 中輸入 **1**，然後按一下 **Done**。

7. 按一下 **Deploy**，將模型部署至新的端點。

建立端點並將 AutoML 模型部署至新端點需要幾分鐘的時間。

## 傳送預測給模型

端點建立程序完成後，您可以在 Google Cloud 主控台中傳送單一圖片註解（預測）請求。

1. 前往同一個 **Deploy \& test** 分頁中的「Test your model」區段，也就是您在上一個步驟中用來建立端點的分頁
   （**Models \> <var translate="no">your_model</var> \> Deploy \& test**）。

2. 按一下 **Upload image**，選擇本機儲存的圖片進行預測，
   並查看其預測標籤。

   ![Image prediction in UI](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/model-predict.png) *圖片來源*：[Siming Ye, Unsplash](https://unsplash.com/photos/qE-_sYxOMa8)（*如 UI 檢視畫面所示*）。

## 後續步驟

按照[本教學的最後一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)，清理
您已建立的資源。
