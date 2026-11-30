---
title: "方法：projects.locations.customJobs.create"
original_title: "Method: projects.locations.customJobs.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.customJobs.create

建立自訂作業。建立的自訂作業會立即嘗試執行。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/customJobs`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。要在其中建立自訂作業的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 要求主體

要求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob`。

### 回應主體

如果成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs#CustomJob`。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.customJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
