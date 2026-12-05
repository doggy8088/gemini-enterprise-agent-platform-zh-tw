---
title: "方法：projects.locations.publishers.models.fetchPublisherModelConfig"
original_title: "Method: projects.locations.publishers.models.fetchPublisherModelConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/fetchPublisherModelConfig"
lastmod: "2026-12-01T21:37:31+00:00"
---

**完整名稱**：projects.locations.publishers.models.fetchPublisherModelConfig

取得發布者模型的設定。

### 端點

get `https://{service-endpoint}/v1beta1/{name}:fetchPublisherModelConfig`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#rest_endpoints)。

### 路徑參數

`name` `string` 必填。發布者模型的名稱，格式為 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `PublisherModelConfig` 的執行個體。

### IAM 權限

要求在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.fetchPublisherModelConfig`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
