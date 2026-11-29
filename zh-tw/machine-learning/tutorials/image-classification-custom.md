---
title: "設定專案與環境"
original_title: "Image classification custom"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁將逐步說明如何設定 Google Cloud 專案以使用 Gemini Enterprise Agent Platform，並下載用於訓練的 TensorFlow 程式碼。您還會下載用於取得預測的網頁應用程式程式碼。
本教學課程包含以下幾個頁面：

<br />

1. 設定專案與環境。

2. [訓練自訂圖片分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training)

3. [透過自訂圖片分類模型提供預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving)

4. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt)

本教學課程的每一頁都假設您已完成前面幾頁的指示。

## 開始之前

在本教學課程中，請使用 Google Cloud 控制台與 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) 與 Google Cloud 互動。或者，您也可以改用已安裝 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt) 的其他 Bash 殼層，而不使用 Cloud Shell。

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部會啟動 [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段，並顯示命令列提示。Cloud Shell 是已安裝 Google Cloud CLI 的殼層環境，且已為您目前的專案設定好值。工作階段初始化可能需要幾秒鐘。
2. 如果 Cloud Shell 的提示中沒有顯示
   `(PROJECT_ID)$`
   （其中 <var translate="no">PROJECT_ID</var> 會替換為您的 Google Cloud 專案 ID），請執行下列指令，將 Cloud Shell 設定為使用您的專案：

   ```bash
   gcloud config set project PROJECT_ID
   ```

## 建立 Cloud Storage 值區

建立一個位於 `us-central1` 區域的區域性 [Cloud Storage](https://docs.cloud.google.com/storage/docs.md.txt) 值區，供本教學課程其餘部分使用。在學習本教學課程的過程中，您會將這個值區用於多種用途：

- 存放訓練程式碼，供 Agent Platform 在自訂訓練工作中使用。
- 存放自訂訓練工作輸出的模型構件。
- 代管可從 Agent Platform 端點取得預測的網頁應用程式。

若要建立 Cloud Storage 值區，請在 Cloud Shell 工作階段中執行下列指令：

```bash
gcloud storage buckets create gs://BUCKET_NAME --project=PROJECT_ID --location=us-central1
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">BUCKET_NAME</var>：您為值區選擇的名稱。例如 `hello_custom_PROJECT_ID`。瞭解[值區名稱的規定](https://docs.cloud.google.com/storage/docs/buckets#naming)。

## 下載範例程式碼

下載範例程式碼，供本教學課程其餘部分使用。

```bash
gcloud storage cp gs://cloud-samples-data/ai-platform/hello-custom/hello-custom-sample-v1.tar.gz - | tar -xzv
```

若要選擇性查看範例程式碼檔案，請執行下列指令：

```bash
ls -lpR hello-custom-sample
```

`hello-custom-sample` 目錄包含四個項目：

- `trainer/`：用於訓練花卉分類模型的 TensorFlow Keras 程式碼目錄。

- `setup.py`：設定檔，用於將 `trainer/` 目錄封裝成 Agent Platform 可使用的 Python 來源發佈版本。

- `function/`：Python 程式碼目錄，適用於可接收並預先處理來自網頁瀏覽器的預測請求、將請求傳送至 Agent Platform、處理預測回應並傳回瀏覽器的 [Cloud Run function](https://docs.cloud.google.com/functions/docs.md.txt)。

- `webapp/`：包含可從 Agent Platform 取得花卉分類預測的網頁應用程式程式碼與標記的目錄。

## 後續步驟

請前往[本教學課程的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training.md.txt)，在 Agent Platform 上執行自訂訓練工作。
