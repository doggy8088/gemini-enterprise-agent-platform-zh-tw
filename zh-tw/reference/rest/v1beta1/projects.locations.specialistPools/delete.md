---
title: "方法：projects.locations.specialistPools.delete"
original_title: "Method: projects.locations.specialistPools.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/delete"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.specialistPools.delete

刪除 SpecialistPool 以及池中所有的 Specialist。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 SpecialistPool 的資源名稱。格式：`projects/{project}/locations/{location}/specialistPools/{specialistPool}`

### 查詢參數

`force` `boolean` 如果設為 true，此 SpecialistPool 中的任何 specialist manager 也會一併刪除。（否則，只有在 SpecialistPool 沒有任何 specialist manager 時，請求才會生效。）

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.specialistPools.delete`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。