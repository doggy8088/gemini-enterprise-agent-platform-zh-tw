---
title: "管理資料集版本"
original_title: "Manage Dataset Versions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/manage-dataset-versions"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **Note:** 這項功能僅適用於圖片資料集，且只能透過 Gemini Enterprise Agent Platform REST API 存取。它是為需要以程式化方式管理版本，以利譜系追蹤與重現性的進階使用者所設計。

Gemini Enterprise Agent Platform 可讓您為資料集建立版本。這項功能有助於重現性、追溯性與資料集譜系管理。

您可以為圖片資料集建立版本。當您建立資料集版本時，如果尚不存在，Agent Platform 會建立一個 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt) 資料集。該 BigQuery 資料集會儲存與 Gemini Enterprise Agent Platform 資料集相關聯的所有版本。

當您還原某個版本時，會覆寫相關聯的資料集。在還原作業結束之前，該資料集會暫時無法供其他請求使用。

## 建立資料集版本

您可以使用 Agent Platform API 建立資料集版本。請依照對應分頁中的步驟操作：

### REST

### 取得資料集的 ID

如要建立版本，您必須知道資料集的數字 ID。如果您知道資料集的顯示名稱但不知道 ID，請展開下列區段，瞭解如何使用 API 取得 ID：

#### 從顯示名稱取得 `Dataset` 的 ID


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

或者，您也可以從 Google Cloud 主控台取得資料集的 ID：前往 Agent Platform **Datasets** 頁面，在 **ID** 欄中找到該數字。

[前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：資料集版本儲存的區域。例如 `us-central`。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  。

- <var translate="no">DATASET_ID</var>：資料集的數字 ID。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions"
```

#### PowerShell

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetVersionOperationMetadata",
    "genericMetadata": {
      "createTime": "2021-02-17T00:54:58.827429Z",
      "updateTime": "2021-02-17T00:54:58.827429Z"
    },
  }
}
```


有些請求會啟動需要一段時間才能完成的長時間執行作業。這些請求會傳回作業名稱，您可以使用該名稱查看作業狀態或取消作業。Agent Platform 提供輔助方法，可用來對長時間執行作業進行呼叫。如要進一步瞭解，請參閱[使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 還原資料集版本

您可以使用 Agent Platform API 還原資料集版本。請依照對應分頁中的步驟操作：

### REST

### 取得資料集版本的 ID

如要還原版本，您必須知道該版本的數字 ID。您可以使用 API 列出所有資料集版本：

#### 列出 `Dataset` 的 `DatasetVersion`


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：資料集版本儲存的區域。例如 `us-central`。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  。

- <var translate="no">DATASET_ID</var>：資料集的數字 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions" | Select-Object -Expand Content
```

下列範例回應已以 `...` 截斷，以突顯您可以找到資料集版本 ID 的位置：該 ID 就是取代 <var translate="no">DATASET_VERSION_ID</var> 的數字。

```
{
  "datasetVersions": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID",
      ...
    }
  ]
}
```


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：資料集版本儲存的區域。例如 `us-central`。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  。

- <var translate="no">DATASET_ID</var>：資料集的數字 ID。

- <var translate="no">DATASET_VERSION_ID</var>：資料集版本的數字 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** Ensure you have set the [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) environment variable to the path for your service account private key file.


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID/datasetVersions/DATASET_VERSION_ID:restore" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.RestoreDatasetVersionOperationMetadata",
    "genericMetadata": {
      "createTime": "2021-02-17T00:54:58.827429Z",
      "updateTime": "2021-02-17T00:54:58.827429Z"
    },
  }
}
```


有些請求會啟動需要一段時間才能完成的長時間執行作業。這些請求會傳回作業名稱，您可以使用該名稱查看作業狀態或取消作業。Agent Platform 提供輔助方法，可用來對長時間執行作業進行呼叫。如要進一步瞭解，請參閱[使用長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 後續步驟

進一步瞭解[在 Agent Platform 中使用資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets)。
