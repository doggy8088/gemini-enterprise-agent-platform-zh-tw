---
title: "資料集"
original_title: "Dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用 Google Cloud 主控台建立影像分類資料集。建立資料集後，使用指向公開 Cloud Storage 值區中圖片的 CSV 檔案，將這些圖片匯入資料集。

本教學包含以下幾個頁面：

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl.md.txt)

2. 建立影像分類資料集並匯入圖片。

3. [訓練 AutoML 影像分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)

4. [評估並分析模型效能。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)

5. [將模型部署至端點並傳送預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)

6. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)

每個頁面都假設您已完成本教學前面頁面的操作說明。

## 圖片資料輸入檔案

> [!IMPORTANT]
> **重點**：單一資料集可用於多個目標。本教學著重於*影像分類*（為圖片加上標籤），但相同的資料也可用於其他目標，例如*物件偵測*（物件識別與標記）。

本教學使用的圖片檔案來自這篇 [Tensorflow 部落格文章](https://cloud.google.com/blog/products/gcp/how-to-classify-images-with-tensorflow-using-google-cloud-machine-learning-and-cloud-dataflow)中使用的花卉資料集。這些輸入圖片存放在公開的 Cloud Storage 值區中。這個可公開存取的值區也包含一個供資料匯入使用的 CSV 檔案。這個檔案有兩個資料欄：第一欄列出圖片在 Cloud Storage 中的 URI，第二欄則是圖片的標籤。以下是一些範例資料列：

`gs://cloud-samples-data/ai-platform/flowers/flowers.csv`:

    gs://cloud-samples-data/ai-platform/flowers/daisy/10559679065_50d2b16f6d.jpg,daisy
    gs://cloud-samples-data/ai-platform/flowers/dandelion/10828951106_c3cd47983f.jpg,dandelion
    gs://cloud-samples-data/ai-platform/flowers/roses/14312910041_b747240d56_n.jpg,roses
    gs://cloud-samples-data/ai-platform/flowers/sunflowers/127192624_afa3d9cb84.jpg,sunflowers
    gs://cloud-samples-data/ai-platform/flowers/tulips/13979098645_50b9eebc02_n.jpg,tulips

## 建立影像分類資料集並匯入資料

前往 [Google Cloud 主控台](https://console.cloud.google.com/agent-platform/)，開始建立資料集並訓練影像分類模型。

系統提示時，請務必選取您用於 Cloud Storage 值區的專案。

1. 在「Get started with Gemini Enterprise Agent Platform」頁面中，按一下
   **Create dataset**。

   ![Agent Platform dashboard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/create-dataset.png)
2. 為這個資料集指定名稱（選用）。

3. 在「Select a data type and objective」區段的「Image」分頁中，選擇
   **Image classification (Single-label)**
   圓形按鈕選項。在「Region」下拉式選單中選取 **US Central**。

   ![New dataset window](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/create-dataset-objective.png)
4. 選取 **Create** 以建立空白資料集。選取 **Create** 後，
   會進入資料匯入視窗。

5. 選取 **Select
   import files from Cloud Storage**，並指定含有圖片位置與標籤資料之 CSV 檔案的 Cloud Storage URI。在這個快速入門導覽中，CSV 檔案位於
   `gs://cloud-samples-data/ai-platform/flowers/flowers.csv`。將下列內容複製並貼到「Import file path」欄位中：

   -

     ```
     cloud-samples-data/ai-platform/flowers/flowers.csv
     ```

   ![Select file import window](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/select-import-file.png)
6. 按一下 **Continue** 開始匯入圖片。匯入程序需要
   幾分鐘。完成後，畫面會進入下一個頁面，顯示資料集中已識別的所有圖片，包括已標記與未標記的圖片。

   > [!IMPORTANT]
   > 使用指定的花卉資料集時，您會看到數個警告快訊。這是刻意安排的，目的是向您展示使用自己的資料時可能會遇到的錯誤訊息。

   <br />

## 後續步驟

按照[本教學的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)，開始
AutoML 模型訓練工作。
