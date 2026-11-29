---
title: "方法：projects.locations.nasJobs.create"
original_title: "Method: projects.locations.nasJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.nasJobs.create

建立 NasJob

### 端點

post `https://{service-endpoint}/v1/{parent}/nasJobs`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 NasJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJob` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs#NasJob` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.nasJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
