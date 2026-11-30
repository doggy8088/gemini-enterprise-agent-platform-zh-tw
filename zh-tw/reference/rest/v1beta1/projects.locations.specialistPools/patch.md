---
title: "方法：projects.locations.specialistPools.patch"
original_title: "Method: projects.locations.specialistPools.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/patch"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.specialistPools.patch

更新 SpecialistPool。

### 端點

patch `https://{service-endpoint}/v1beta1/{specialistPool.name}`   
`PATCH https://{service-endpoint}/v1beta1/{specialistPool.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`specialistPool.name` `string` 必填。SpecialistPool 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩會套用至此資源。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools#SpecialistPool` 的執行個體。

### 回應主體

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.specialistPools.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。