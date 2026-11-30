---
title: "方法：projects.locations.indexes.patch"
original_title: "Method: projects.locations.indexes.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/patch"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.indexes.patch

更新 Index。

### 端點

patch `https://{service-endpoint}/v1beta1/{index.name}`   
`PATCH https://{service-endpoint}/v1beta1/{index.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`index.name` `string` 僅供輸出。Index 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 套用於資源的更新遮罩。有關 `FieldMask` 的定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。

這是以半形逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要對 `name` 資源具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.update`

如需詳細資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
