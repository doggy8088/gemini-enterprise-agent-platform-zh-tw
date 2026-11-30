---
title: "方法：projects.locations.publishers.models.setPublisherModelConfig"
original_title: "Method: projects.locations.publishers.models.setPublisherModelConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/setPublisherModelConfig"
lastmod: "2026-07-15T04:32:36+00:00"
---

**完整名稱**：projects.locations.publishers.models.setPublisherModelConfig

設定（建立或更新）發布者模型的設定。例如，設定請求／回應記錄設定。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:setPublisherModelConfig`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。發布者模型的名稱，格式為 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `publisherModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PublisherModelConfig`)`` 必填。發布者模型設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
