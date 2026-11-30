---
title: "方法：projects.publishers.models.enableModel"
original_title: "Method: projects.publishers.models.enableModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.publishers.models/enableModel"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.publishers.models.enableModel

若符合先決條件（例如已完成問卷調查與同意書，或擁有有效的 Private Offer），即可為專案啟用模型。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/{name}:enableModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要求存取指定模型的專案。格式：`projects/{project}`
`name` `string` 必填。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `service
(deprecated)` `string` 選填。此 ID 會將 Marketplace 資訊清單連結至底層 Agent Platform 模型端點。格式：`services/{serviceId}` 格式：`services/{serviceId}`

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.publishers.models/enableModel#google.cloud.aiplatform.v1beta1.ModelGardenService.EnableModel` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `publisherEndpoint` `string` 僅供輸出。專案啟用目標的發布者端點。格式：`projects/{project}/locations/{location}/publishers/{publisher}/models/{publisherModel}`
`enablementState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.publishers.models/enableModel#EnablementState`)`` 僅供輸出。模型啟用的結果。

| JSON 表示法 |
|---|
| ``` { "publisherEndpoint": string, "enablementState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.publishers.models/enableModel#EnablementState`) } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## EnablementState

models.enable 回應的狀態。

| 列舉 ||
|---|---|
| `ENABLEMENT_STATE_UNSPECIFIED` | PublisherModel 的啟用狀態不明確。API 會預設採用此值。 |
| `ENABLEMENT_STATE_SUCCEEDED` | PublisherModel 已成功啟用。 |
| `ENABLEMENT_STATE_FAILED` | PublisherModel 啟用失敗 |