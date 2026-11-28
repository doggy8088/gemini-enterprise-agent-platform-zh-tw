---
title: "匯出中繼資料與註解"
original_title: "Export Metadata Annotations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/export-metadata-annotations"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 可讓您匯出 `Dataset` 資源的中繼資料與註解集。如果您想保留特定一批註解變更、新增或刪除的記錄，這項功能會很有用。

當您匯出 `Dataset` 時，Agent Platform 會建立一或多個包含 `Dataset` 中繼資料與註解的 [JSON Lines](https://jsonlines.org/) 檔案，並將這些 JSON Lines 檔案儲存到您指定的 Cloud Storage 目錄。

您可以匯出圖片 `Dataset` 資源，但無法匯出表格 `Dataset` 資源。

匯出 `Dataset` 不會為 `Dataset` 所依據的圖片資料建立額外副本。匯出程序建立的 JSON Lines 檔案會包含您在[將資料匯入 `Dataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/create-dataset#import-data) 時所指定、資料的原始 Cloud Storage URI。

## 使用 Google Cloud 主控台或 API 匯出 `Dataset`

您可以使用 Google Cloud 主控台或 Agent Platform API 匯出 `Dataset`。請依照對應分頁中的步驟操作：

### Console

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Datasets** 頁面。

   [前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 在 **Region** 下拉式清單中，選取 `Dataset` 儲存的位置。

3. 找到 `Dataset` 所在的列。您可以匯出所有[註解集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set.md.txt)的中繼資料與註解，或只匯出特定註解集的中繼資料與註解：

   - **如果您要匯出 `Dataset` 所有註解集的中繼資料與註解，**請按一下 **View more**，然後按一下 **Export dataset**。

     這會指示 Agent Platform 為每個註解集各建立一組 JSON Lines 檔案。
   - **如果您要匯出特定註解集的中繼資料與註解，**請執行下列操作：

     1. 按一下 **Expand node**，顯示 `Dataset` 每個註解集所在的列。

     2. 在您要匯出的註解集所在的列中，按一下 **View more**，然後按一下 **Export annotation set**。

     這會指示 Agent Platform 為您指定的註解集建立一組 JSON Lines 檔案。
4. 在 **Export data** 對話方塊中，輸入您要 Agent Platform 儲存匯出 JSON Lines 檔案的 Cloud Storage 目錄。按一下 **Export**。

### REST

### 取得 `Dataset` 的 ID

如要匯出 `Dataset`，您必須知道 `Dataset` 的數字 ID。如果您知道 `Dataset` 的顯示名稱但不知道 ID，請展開下列區段，瞭解如何使用 API 取得 ID：

#### 從顯示名稱取得 Dataset 的 ID


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：`Dataset` 儲存的位置。例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  。

- <var translate="no">DATASET_DISPLAY_NAME</var>：`Dataset` 的顯示名稱。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME"
```

#### PowerShell

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets?filter=displayName=DATASET_DISPLAY_NAME" | Select-Object -Expand Content
```

下列範例回應已以 `...` 截斷，以突顯您可以找到 `Dataset` ID 的位置：該 ID 就是取代 <var translate="no">DATASET_ID</var> 的數字。

```
{
  "datasets": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID",
      "displayName": "DATASET_DISPLAY_NAME",
      ...
    }
  ]
}
```

或者，您也可以從 Google Cloud 主控台取得 `Dataset` 的 ID：前往 Agent Platform **Datasets** 頁面，在 **ID** 欄中找到該數字。

[前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)

### 匯出一或多個註解集


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：`Dataset` 儲存的位置。例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  。

- <var translate="no">DATASET_ID</var>：`Dataset` 的數字 ID。

- <var translate="no">EXPORT_DIRECTORY</var>：您要 Agent Platform 儲存匯出 JSON Lines 檔案之目錄的 Cloud Storage URI（以 `gs://` 開頭）。該目錄必須位於您有權存取的 Cloud Storage 值區中，但目錄本身不需預先存在。

- <var translate="no">FILTER</var>：決定要匯出哪些[註解集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set)的篩選字串。

  - **如果您要匯出 `Dataset` 所有註解集的中繼資料與註解，**請將 <var translate="no">FILTER</var> 替換為空字串（或完全省略請求主體中的 `annotationsFilter` 欄位）。這會指示 Agent Platform 為每個註解集各建立一組 JSON Lines 檔案。

  - **如果您要匯出特定註解集的中繼資料與註解，**請將 <var translate="no">FILTER</var> 替換為下列內容：

        labels.aiplatform.googleapis.com/annotation_set_name=ANNOTATION_SET_ID

    這會指示 Agent Platform 為數字 ID 為 <var translate="no">ANNOTATION_SET_ID</var> 的註解集建立一組 JSON Lines 檔案。

    如要找出您想指定的註解集數字 ID，請在 Google Cloud 主控台中查看該註解集，並在 URL 中尋找 `annotationSetId` 後面的值。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:export
```


請求 JSON 主體：

```
{
  "exportConfig": {
    "gcsDestination": {
      "outputUriPrefix": "EXPORT_DIRECTORY"
    },
    "annotationsFilter": "FILTER"
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:export"
```

#### PowerShell

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:export" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.ExportDataOperationMetadata",
    "genericMetadata": {
      "createTime": "2021-02-17T00:54:58.827429Z",
      "updateTime": "2021-02-17T00:54:58.827429Z"
    },
    "gcsOutputDirectory": "EXPORT_DIRECTORY/export-data-DATASET_DISPLAY_NAME-2021-02-17T00:54:58.734772Z"
  }
}
```


有些請求會啟動需要一段時間才能完成的長時間執行作業。這些請求會傳回作業名稱，您可以使用該名稱查看作業狀態或取消作業。Agent Platform 提供輔助方法，可用來對長時間執行作業進行呼叫。如要進一步瞭解，請參閱[使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 匯出檔案說明

在您於上一節指定的匯出目錄中，Agent Platform 會建立一個新目錄，名稱為 `Dataset` 的顯示名稱加上時間戳記；例如 `export-data-DATASET_DISPLAY_NAME-2021-02-17T00:54:58.734772Z`。在這個目錄中，您可以找到您匯出的每個註解集各有一個子目錄。

每個註解集都有一或多個 JSON Lines 檔案。每個 JSON Lines 檔案的每一列都代表註解集中的一個資料項目。每個資料項目可能包含您將資料匯入 Agent Platform 時指定的中繼資料與註解，以及您在匯入資料後新增的中繼資料與註解。例如，如果您在 Google Cloud 主控台中為 `Dataset` [新增了標籤或註解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console)，這些資訊也會包含在匯出的檔案中。

如果您匯出多個註解集，相同的資料項目可能會出現在多個 JSON Lines 檔案中。例如，如果您匯出含有多個註解集的圖片 `Dataset`，某個 JSON Lines 檔案可能包含帶有單一標籤分類註解的資料項目；另一個屬於不同註解集的 JSON Lines 檔案可能包含同一個資料項目，但帶的是物件偵測註解。

匯出檔案的格式與您可用來[將資料匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/create-dataset.md.txt#import-data) 的 JSON Lines 匯入檔案格式相同。此格式取決於資料類型（圖片或表格）與目標（例如物件追蹤、實體擷取或分類）。例如，如果您匯出用於單一標籤圖片分類的註解集，則每個 JSON Lines 檔案的每一行都會依照 [`gs://google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml` schema 檔案](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml) 的格式編排，如[準備圖片資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt)所述。

> [!NOTE]
> **Note:** 如果您匯出的資料集*沒有*任何註解，在嘗試為特定目標匯入資料之前，請先確認匯出所建立的欄位。例如，如果您匯出沒有註解的圖片資料集，匯出的 JSON Lines 檔案會包含一個空的 `classificationAnnotations` 陣列。此欄位僅適用於特定目標及其對應的 YAML schema 檔案。如要進一步瞭解，請參閱[準備訓練資料頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt)。

## 後續步驟

- 瞭解如何[使用 Google Cloud 主控台標記資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console.md.txt)。
- 進一步瞭解[在 Agent Platform 中使用資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview)。
