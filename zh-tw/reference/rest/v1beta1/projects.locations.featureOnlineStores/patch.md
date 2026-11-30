---
title: "方法：projects.locations.featureOnlineStores.patch"
original_title: "Method: projects.locations.featureOnlineStores.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/patch"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.patch

更新單一 FeatureOnlineStore 的參數。

### 端點

patch `https://{service-endpoint}/v1beta1/{featureOnlineStore.name}`   
`PATCH https://{service-endpoint}/v1beta1/{featureOnlineStore.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureOnlineStore.name` `string` 識別碼。FeatureOnlineStore 的名稱。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 欄位遮罩用於指定更新時要在 FeatureOnlineStore 資源中覆寫的欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若某個欄位在遮罩中，就會被覆寫。若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。將 updateMask 設為 `*` 可覆寫所有欄位。

可更新的欄位：

- `labels`
- `description`
- `bigtable`
- `bigtable.auto_scaling`
- `bigtable.enable_multi_region_replica`

這是以完整欄位名稱組成的逗號分隔清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores#FeatureOnlineStore` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureOnlineStores.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
