---
title: "方法：projects.locations.exampleStores.upsertExamples"
original_title: "Method: projects.locations.exampleStores.upsertExamples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.exampleStores.upsertExamples

在 Example Store 中建立或更新範例。

### 端點

post `https://{service-endpoint}/v1beta1/{exampleStore}:upsertExamples`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`exampleStore` `string` 必填。要加入或更新範例的 ExampleStore 資源名稱。格式：`projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `examples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` 必填。要建立／更新的範例清單。
`overwrite` `boolean` 選填。指出範例若已存在是否可被覆寫的旗標。若為 False（預設值）且範例已存在，則不會更新該範例。若範例尚不存在，此設定不會影響行為。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.UpsertExamples` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `results[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples#UpsertResult`)`` 建立／更新的結果清單。可能是成功建立／更新的範例，也可能是附有錯誤訊息的狀態。

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples#UpsertResult`) } ] } ``` |

### IAM 權限

在 `exampleStore` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.exampleStores.writeExample`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## UpsertResult

建立／更新單一範例的結果。
欄位 `result` `Union type` 建立／更新單一範例的結果。可能是成功建立／更新的範例，也可能是附有錯誤訊息的狀態。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `example` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` 成功建立／更新的範例。
`status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 未成功建立／更新之範例的錯誤訊息。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // result "example": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`) }, "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } // Union type } ``` |
