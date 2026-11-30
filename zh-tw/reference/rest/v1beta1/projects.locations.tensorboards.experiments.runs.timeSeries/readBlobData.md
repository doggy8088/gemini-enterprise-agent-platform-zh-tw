---
title: "方法：projects.locations.tensorboards.experiments.runs.timeSeries.readBlobData"
original_title: "Method: projects.locations.tensorboards.experiments.runs.timeSeries.readBlobData"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/readBlobData"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.timeSeries.readBlobData

取得 TensorboardBlobs 的位元組。如此一來，使用者不需取得 Cloud Storage 存取權限，即可讀取儲存在消費者專案 Cloud Storage 值區中的 blob 資料。

### 端點

get `https://{service-endpoint}/v1beta1/{timeSeries}:readBlobData`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`timeSeries` `string` 必填。要列出 Blobs 的 TensorboardTimeSeries 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### 查詢參數

`blobIds[]` `string` 要讀取的 blob ID。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/readBlobData#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardBlobData` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `blobs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TensorboardBlob`)`` 包含 blob 位元組的 blob 訊息。

| JSON 表示法 |
|---|
| ``` { "blobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TensorboardBlob`) } ] } ``` |

### IAM 權限

在 `timeSeries` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardTimeSeries.read`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。