---
title: "長時間執行作業"
original_title: "Long-running operations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations"
lastmod: "2026-11-20T00:25:09+00:00"
---

對於某些 API 呼叫，Gemini Enterprise Agent Platform 會傳回作業名稱。這些 API 呼叫會啟動需要時間才能完成的作業，稱為*長時間執行作業*。例如，建立資料集、刪除端點或匯出模型，全都是長時間執行作業。您可以搭配作業名稱使用輔助方法，取得長時間執行作業的狀態或取消該作業，如下列各節所述。

> [!NOTE]
> **注意：** 如果您使用 Google Cloud 主控台，主控台會顯示作業狀態，並在作業完成時自動更新狀態。

## 取得作業狀態

如要取得作業狀態，請使用您請求長時間執行作業時，回應中所包含的作業名稱。例如，當您建立資料集時，Agent Platform 會傳回類似下列的作業名稱：

`projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID`

您可以定期輪詢該作業，以便知道作業何時完成。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">OPERATION_NAME</var>：啟動長時間執行作業時傳回的作業名稱，例如 `projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID`


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳號。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME" | Select-Object -Expand Content
```

在輸出中，`metadata` 物件包含特定於請求類型的資訊。`done` 欄位表示作業是否已完成。如果作業已完成，`response` 物件會包含作業的結果。

```
{
  "name": "projects/123456789012/locations/us-central1/datasets/1234567890123456789/operations/1223344556677889900",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-12T16:00:44.686500Z",
      "updateTime": "2020-10-12T16:01:06.115081Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.Dataset",
    "name": "projects/123456789012/locations/us-central1/datasets/1234567890123456789",
    "displayName": "image_dataset",
    "metadataSchemaUri": "gs://google-cloud-aiplatform/schema/dataset/metadata/image_1.0.0.yaml",
    "labels": {
      "aiplatform.googleapis.com/dataset_metadata_schema": "IMAGE"
    },
    "metadata": {
      "dataItemSchemaUri": "gs://google-cloud-aiplatform/schema/dataset/dataitem/image_1.0.0.yaml"
    }
  }
}
```

<br />

## 取消作業

您可以取消長時間執行作業，以便在作業完成之前將其停止。當您成功取消作業時，該作業不會被刪除；該作業會以錯誤代碼 `1` 與 `CANCELLED` 訊息停止。請注意，取消不保證一定成功。

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">OPERATION_NAME</var>：啟動長時間執行作業時傳回的作業名稱，例如 `projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID`


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME:cancel
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳號。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME:cancel"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/OPERATION_NAME:cancel" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空白回應。

<br />
