---
title: "方法：projects.setPublisherModelConfig"
original_title: "Method: projects.setPublisherModelConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects/setPublisherModelConfig"
lastmod: "2026-12-01T21:37:31+00:00"
---

**完整名稱**：projects.setPublisherModelConfig

設定（建立或更新）發布者模型的設定。例如，設定請求／回應記錄設定。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:setPublisherModelConfig`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#rest_endpoints)。

### 路徑參數

`name` `string` 必填。發布者模型的名稱，格式為 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `publisherModelConfig` ``object (`PublisherModelConfig`)`` 必填。發布者模型設定。

`updateMask` ``string (`FieldMask` format)`` 選填。要覆寫的 `publisherModelConfig` 欄位。若為空值，整個設定會遭到取代。若已設定，僅會覆寫列出的欄位，其他欄位維持不變；如此一來，您可以更新單一設定（例如 `inferenceEventLoggingConfig`），而不會清除其同層欄位。

這是以半形逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.setPublisherModelConfig`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
