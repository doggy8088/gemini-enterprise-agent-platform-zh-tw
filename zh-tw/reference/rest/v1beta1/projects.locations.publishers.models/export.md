---
title: "方法：models.export"
original_title: "Method: models.export"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/export"
lastmod: "2026-06-09T17:56:22+00:00"
---

# 方法：models.export

**完整名稱**：projects.locations.publishers.models.export

將發布者模型匯出至使用者提供的 Google Cloud Storage 儲存桶。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/{name}:export`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要匯出模型權重的 Location。格式：`projects/{project}/locations/{location}`
`name` `string` 必填。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}@{versionId}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`

### 請求主體

請求主體包含下列結構的資料：
欄位 `destination` ``object (`GcsDestination`)`` 必填。要將模型權重匯出至的目標。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
