---
title: "方法：projects.locations.models.patch"
original_title: "Method: projects.locations.models.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.models.patch

更新模型。

### 端點

patch `https://{service-endpoint}/v1beta1/{model.name}`   
`PATCH https://{service-endpoint}/v1beta1/{model.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`model.name` `string` 識別碼。模型的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於該資源。如需 `FieldMask` 定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。

這是以半形逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
