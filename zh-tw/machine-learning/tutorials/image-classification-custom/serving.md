---
title: "透過自訂圖片分類模型提供預測"
original_title: "Serving"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁將逐步說明如何透過圖片分類模型提供預測，並在網頁應用程式中查看這些預測。
本教學課程包含以下幾個頁面：

<br />

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)

2. [訓練自訂圖片分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training)

3. 透過自訂圖片分類模型提供預測。

4. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt)

本教學課程的每一頁都假設您已完成前面幾頁的指示。
本文件的其餘部分假設您使用的是在學習[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom)時建立的 Cloud Shell 環境。如果您原本的 Cloud Shell 工作階段已關閉，可以依照下列步驟回到該環境：

<br />

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
2. 在 Cloud Shell 工作階段中，執行下列指令：

   ```bash
   cd hello-custom-sample
   ```

## 建立端點

若要透過上一頁教學課程中訓練的 ML 模型取得線上預測，請建立 Agent Platform「端點」。端點會透過一或多個模型提供線上預測。

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Models** 頁面。

   [前往 Models](https://console.cloud.google.com/agent-platform/models)
2. 找到您在[本教學課程的上一個步驟](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/training)中訓練的模型資料列 (`hello_custom`)，然後按一下模型名稱，開啟模型詳細資料頁面。

3. 在 **Deploy \& test** 分頁中，按一下 **Deploy to endpoint**，開啟
   **Deploy to endpoint** 窗格。

4. 在 **Define your endpoint** 步驟中，為端點新增一些基本資訊：

   1. 選取 **Create new endpoint**。

   2. 在 **Endpoint name** 欄位中，輸入 `hello_custom`。

   3. 在 **Model settings** 專區中，確認您看到模型名稱，該模型也稱為 `hello_custom`。請指定下列模型設定：

      1. 在 **Traffic split** 欄位中，輸入 `100`。Agent Platform
         支援將端點的流量分配給多個模型，但本教學課程不使用這項功能。

      2. 在 **Minimum number of compute nodes** 欄位中，輸入 `1`。

      3. 在 **Machine type** 下拉式清單中，從
         **Standard** 專區選取 **n1-standard-2**。

      4. 按一下 **Done**。

   4. 在 **Logging** 專區中，確認兩種預測記錄類型皆已啟用。

   按一下 **Continue**。
5. 在 **Endpoint details** 步驟中，確認端點將部署至
   `us-central1 (Iowa)`。

   請勿勾選 **Use a customer-managed encryption key (CMEK)** 核取方塊。
   本教學課程不使用 [CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。
6. 按一下 **Deploy**，建立端點並將模型部署至端點。

幾分鐘後，便會出現在 **Endpoints** 表格中新端點的旁邊。同時，您也會收到一封電子郵件，指出您已成功建立端點並將模型部署至端點。

## 部署 Cloud Run function

您可以將請求傳送至 Agent Platform API 的 REST 介面，從剛建立的 Agent Platform 端點取得預測。不過，只有具備 [`aiplatform.endpoints.predict`
權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control)的主體才能傳送線上預測請求。您無法將端點設為公開，讓任何人（例如透過網頁應用程式）傳送請求。

在本節中，請將程式碼部署至 [Cloud Run functions](https://docs.cloud.google.com/functions/docs.md.txt)，以處理未經驗證的請求。您在閱讀[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)時下載的範例程式碼，在 `function/` 目錄中包含這個 Cloud Run function 的程式碼。您可以選擇執行下列指令，探索 Cloud Run function 程式碼：

```bash
less function/main.py
```

部署這個 function 有下列用途：

- 您可以將 Cloud Run function 設定為接收未經驗證的請求。此外，function 預設會使用[具備 Editor 角色的服務帳戶](https://docs.cloud.google.com/functions/docs/securing/function-identity)執行，該角色包含從 Agent Platform 端點取得預測所需的 `aiplatform.endpoints.predict` 權限。

- 這個 function 也會對請求執行實用的預先處理。Agent Platform 端點預期預測請求的格式為訓練好的 TensorFlow Keras 圖形第一層的格式：由固定維度的正規化浮點數組成的張量。這個 function 會將圖片的網址做為輸入，並在向 Agent Platform 端點請求預測之前，將圖片預先處理成這種格式。

若要部署 Cloud Run function，請執行下列操作：

1. 在 Google Cloud 控制台的 Agent Platform 專區中，前往
   **Endpoints** 頁面。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints)
2. 找到您在上一節建立的端點 (`hello_custom`) 的資料列。在這個資料列中，按一下 **Sample request**，開啟
   **Sample request** 窗格。

3. 在 **Sample request** 窗格中，找到符合下列模式的殼層程式碼行：

   ```bash
   ENDPOINT_ID="ENDPOINT_ID"
   ```

   <var translate="no">ENDPOINT_ID</var> 是一個數字，用於識別這個特定的端點。

   請複製這行程式碼，並在 Cloud Shell 工作階段中執行，以設定 `ENDPOINT_ID` 變數。
4. 在 Cloud Shell 工作階段中執行下列指令，部署 Cloud Run function：

   ```bash
   gcloud functions deploy classify_flower \
     --region=us-central1 \
     --source=function \
     --runtime=python37 \
     --memory=2048MB \
     --trigger-http \
     --allow-unauthenticated \
     --set-env-vars=ENDPOINT_ID=${ENDPOINT_ID}
   ```

## 部署網頁應用程式以傳送預測請求

最後，請在 Cloud Storage 上代管靜態網頁應用程式，從訓練好的 ML 模型取得預測。網頁應用程式會將請求傳送至 Cloud Run function，由 function 預先處理請求，並從 Agent Platform 端點取得預測。

您下載的範例程式碼中的 `webapp` 目錄包含一個範例網頁應用程式。在 Cloud Shell 工作階段中，執行下列指令，準備並部署網頁應用程式：

1. 設定幾個殼層變數，供後續步驟中的指令使用：

   ```bash
   PROJECT_ID=PROJECT_ID
   BUCKET_NAME=BUCKET_NAME
   ```

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案
     ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。
   - <var translate="no">BUCKET_NAME</var>：您在學習[本教學課程的第一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)時建立的 Cloud Storage 值區名稱。
2. 編輯應用程式，為其提供 Cloud Run function 的觸發網址：

   ```bash
   echo "export const CLOUD_FUNCTION_URL = 'https://us-central1-${PROJECT_ID}.cloudfunctions.net/classify_flower';" \
     > webapp/function-url.js
   ```
3. 將 `webapp` 目錄上傳至您的 Cloud Storage 值區：

   ```bash
   gcloud storage cp webapp gs://${BUCKET_NAME}/ --recursive
   ```
4. 將您剛上傳的網頁應用程式檔案設為[可公開讀取](https://docs.cloud.google.com/storage/docs/access-control/making-data-public)：

   ```bash
   gcloud storage objects update gs://${BUCKET_NAME}/webapp/** --add-acl-grant=entity=allUsers,role=READER
   ```

   > [!NOTE]
   > **注意：**殼層（例如 bash、zsh）有時會嘗試以令人意外的方式展開萬用字元。詳情請參閱 [URI 萬用字元](https://docs.cloud.google.com/storage/docs/wildcards.md.txt#surprising-behavior)。

5. 您現在可以前往下列網址，開啟網頁應用程式並取得預測：

   ```
   https://storage.googleapis.com/BUCKET_NAME/webapp/index.html
   ```

   開啟網頁應用程式，然後按一下一張花卉圖片，即可查看 ML 模型對花卉類型的分類結果。網頁應用程式會將預測結果呈現為花卉類型清單，以及圖片包含每種花卉類型的機率。

   > [!NOTE]
   > **注意：**這個網頁應用程式取得預測的圖片也包含在模型的訓練資料集中。因此，模型看起來可能比實際情況更準確，這是因為[過度擬合](https://developers.google.com/machine-learning/glossary#overfitting)所致。

在以下螢幕截圖中，網頁應用程式已取得一項預測，正在傳送另一項預測請求。
![網頁應用程式包含四張已標示的花卉圖片，其中一張下方顯示預測標籤的機率，另一張下方則顯示載入列。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/webapp-screenshot.png)

## 後續步驟

請前往[本教學課程的最後一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt)，清理您建立的資源。
