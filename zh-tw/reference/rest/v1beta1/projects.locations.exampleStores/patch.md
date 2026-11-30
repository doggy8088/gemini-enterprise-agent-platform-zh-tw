---
title: "方法：projects.locations.exampleStores.patch"
original_title: "Method: projects.locations.exampleStores.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/patch"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.exampleStores.patch

更新 ExampleStore。

### 端點

patch `https://{service-endpoint}/v1beta1/{exampleStore.name}`   
`PATCH https://{service-endpoint}/v1beta1/{exampleStore.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`exampleStore.name` `string` 識別碼。ExampleStore 的資源名稱。這是唯一識別碼。格式：projects/{project}/locations/{location}/exampleStores/{exampleStore}

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要更新哪些欄位的遮罩。支援的欄位：

- `displayName`
- `description`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores#ExampleStore` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.exampleStores.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
