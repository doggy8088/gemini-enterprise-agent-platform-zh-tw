---
title: "方法：projects.locations.exampleStores.removeExamples"
original_title: "Method: projects.locations.exampleStores.removeExamples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/removeExamples"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.exampleStores.removeExamples

從 Example Store 移除範例。

### 端點

post `https://{service-endpoint}/v1beta1/{exampleStore}:removeExamples`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`exampleStore` `string` 必填。要從中移除範例的 ExampleStore 資源名稱。格式：`projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `exampleIds[]` `string` 選填。要移除的範例 ID。若同時指定了中繼資料篩選器與範例 ID，系統會將中繼資料篩選器套用至指定的範例，以判斷應移除哪些範例。
`metadata_filter` `Union type` 將用於選取要移除之範例的中繼資料篩選器。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `storedContentsExampleFilter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/StoredContentsExampleFilter`)`` StoredContentsExamples 的中繼資料篩選器。
互斥欄位結束。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/removeExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.RemoveExamples` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `exampleIds[]` `string` 已移除範例的 ID。

| JSON 表示法 |
|---|
| ``` { "exampleIds": [ string ] } ``` |

### IAM 權限

在 `exampleStore` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.exampleStores.writeExample`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
