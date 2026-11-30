---
title: "方法：projects.locations.specialistPools.get"
original_title: "Method: projects.locations.specialistPools.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/get"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.specialistPools.get

取得 SpecialistPool。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。SpecialistPool 資源的名稱。格式為 `projects/{project}/locations/{location}/specialistPools/{specialistPool}`。

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools#SpecialistPool` 的執行個體。

### IAM 權限

在 `name` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.specialistPools.get`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。