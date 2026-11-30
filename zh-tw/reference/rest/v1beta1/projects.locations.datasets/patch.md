---
title: "方法：projects.locations.datasets.patch"
original_title: "Method: projects.locations.datasets.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/patch"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.datasets.patch

更新 Dataset。

### 端點

patch `https://{service-endpoint}/v1beta1/{dataset.name}`   
`PATCH https://{service-endpoint}/v1beta1/{dataset.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`dataset.name` `string` 僅供輸出。識別碼。Dataset 的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於此資源。如需 `FieldMask` 的定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。可更新的欄位：

- `displayName`
- `description`
- `labels`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
