---
title: "方法：projects.locations.exampleStores.fetchExamples"
original_title: "Method: projects.locations.exampleStores.fetchExamples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.exampleStores.fetchExamples

從 Example Store 取得範例。

### 端點

post `https://{service-endpoint}/v1beta1/{exampleStore}:fetchExamples`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`exampleStore` `string` 必填。要從中擷取範例的 ExampleStore 資源名稱。格式：`projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `pageSize` `integer` 選填。要傳回的範例數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 100 個範例。
`pageToken` `string` 選填。前一次 list \[ExampleStoreService.FetchExamplesResponse\]\[\] 呼叫所傳回的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#body.FetchExamplesResponse.FIELDS.next_page_token` 值。
`exampleIds[]` `string` 選填。要擷取的範例 ID。若同時指定中繼資料篩選條件與範例 ID，則會同時套用 ID 與中繼資料篩選。
`metadata_filter` `Union type` 要套用至擷取作業的範例類型專屬篩選條件。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`storedContentsExampleFilter` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/StoredContentsExampleFilter`)`` StoredContentsExamples 的中繼資料篩選條件。
互斥欄位清單結束。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.FetchExamples` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：
欄位 `examples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` 符合中繼資料篩選條件的 Example Store 範例。
`nextPageToken` `string` 可傳送為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples#body.request_body.FIELDS.page_token` 以擷取下一頁的 token。若無此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "examples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `exampleStore` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.exampleStores.readExample`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
