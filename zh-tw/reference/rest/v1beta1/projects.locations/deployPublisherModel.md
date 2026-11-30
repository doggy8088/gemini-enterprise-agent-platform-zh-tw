---
title: "方法：projects.locations.deployPublisherModel"
original_title: "Method: projects.locations.deployPublisherModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deployPublisherModel"
lastmod: "2026-10-22T16:02:37+00:00"
---

> [!WARNING]
> 這個項目已淘汰！

**完整名稱**： projects.locations.deployPublisherModel

部署發布商模型。

### 端點

post `https://{service-endpoint}/v1beta1/{destination}:deployPublisherModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`destination` `string` 必填。 要在其中部署模型的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `model` `string` 必填。 要部署的模型。格式：1. `publishers/{publisher}/models/{publisherModel}@{versionId}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`。 2. Hugging Face 模型 ID，例如 `google/gemma-2-2b-it`。 3. 自訂模型 Google Cloud Storage URI，例如 `gs://bucket`。 4. 自訂模型 zip 檔案，例如 `https://example.com/a.zip`。
`endpointDisplayName` `string` 選填。 使用者指定的端點顯示名稱。若未設定，將使用預設名稱。
`dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 選填。 要用於端點的專用資源。若未設定，將使用預設資源。
`modelDisplayName` `string` 選填。 使用者指定的已上傳模型顯示名稱。若未設定，將使用預設名稱。
`huggingFaceAccessToken` `string` 選填。 用於存取受管制模型之模型成品的 Hugging Face 讀取存取 token。
`acceptEula` `boolean` 選填。 使用者是否接受該模型的最終使用者授權合約（EULA）。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`。

### IAM 權限

在 `destination` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.create`
- `aiplatform.endpoints.deploy`
- `aiplatform.models.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。