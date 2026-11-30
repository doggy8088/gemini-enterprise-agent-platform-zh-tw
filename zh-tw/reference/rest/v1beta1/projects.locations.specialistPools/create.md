---
title: "方法：projects.locations.specialistPools.create"
original_title: "Method: projects.locations.specialistPools.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.specialistPools.create

建立 SpecialistPool。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/specialistPools`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。新建 SpecialistPool 的父項專案名稱。格式為 `projects/{project}/locations/{location}`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools#SpecialistPool` 的執行個體。

### 回應主體

如果成功，回應主體會包含新建的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.specialistPools.create`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。