---
title: "方法：projects.locations.publishers.models.setPublisherModelConfig"
original_title: "Method: projects.locations.publishers.models.setPublisherModelConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/setPublisherModelConfig"
lastmod: "2026-12-01T21:37:31+00:00"
---

**完整名稱**：projects.locations.publishers.models.setPublisherModelConfig

設定（建立或更新）發布者模型的設定。例如，設定請求／回應記錄設定。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:setPublisherModelConfig`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#rest_endpoints)。

### 路徑參數

`name` `string` 必填。發布者模型的名稱，格式為 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `publisherModelConfig` ``object (`PublisherModelConfig`)`` 必填。發布者模型設定。
`updateMask` ``string (`FieldMask` 格式)`` 選填。要覆寫的 `publisherModelConfig` 欄位。若為空值，系統會取代整個設定。若已設定，則只會覆寫列出的欄位，其他欄位維持不變；如此一來，您可以更新單一設定（例如 `inferenceEventLoggingConfig`），而不會清除其同層欄位。

這是一份以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.setPublisherModelConfig`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
