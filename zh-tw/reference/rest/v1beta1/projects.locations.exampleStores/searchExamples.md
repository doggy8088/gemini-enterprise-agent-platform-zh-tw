---
title: "方法：projects.locations.exampleStores.searchExamples"
original_title: "Method: projects.locations.exampleStores.searchExamples"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.exampleStores.searchExamples

依指定的選取條件搜尋相似的範例。

### 端點

post `https://{service-endpoint}/v1beta1/{exampleStore}:searchExamples`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`exampleStore` `string` 必填。要從中擷取範例的 ExampleStore 資源名稱。格式：`projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `topK` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。要傳回的相似範例數量。
`parameters` `Union type` 搜尋相似範例的參數。包括相似度搜尋要使用的值，以及應套用至搜尋的篩選器。篩選器會限制哪些範例會被視為相似度搜尋的候選範例。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `storedContentsExampleParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#StoredContentsExampleParameters`)`` 要搜尋的 StoredContentsExamples 參數。
互斥欄位結束。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#google.cloud.aiplatform.v1beta1.ExampleStoreService.SearchExamples` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `results[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#SimilarExample`)`` 搜尋相似範例的結果。

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#SimilarExample`) } ] } ``` |

### IAM 權限

在 `exampleStore` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.exampleStores.readExample`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## StoredContentsExampleParameters

將用於搜尋 StoredContentsExamples 的中繼資料篩選器。若未指定某個欄位，則不會對該欄位套用篩選
欄位 `functionNames` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`)`` 選填。用於篩選的函式名稱。
`query` `Union type` 用於擷取相似 StoredContentsExamples 的查詢。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `searchKey` `string` 用於擷取的確切搜尋鍵。
`contentSearchKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#ContentSearchKey`)`` 用於產生擷取用搜尋鍵的對話記錄。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "functionNames": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`) }, // query "searchKey": string, "contentSearchKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples#ContentSearchKey`) } // Union type } ``` |

## ContentSearchKey

用於產生擷取用搜尋鍵的對話記錄。
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。用於產生搜尋鍵的對話。
`searchKeyGenerationMethod` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`)`` 必填。產生搜尋鍵的方法。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "searchKeyGenerationMethod": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`) } } ``` |

## SimilarExample

相似範例的結果。
欄位 `example` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`)`` 與所搜尋查詢相似的範例。
`similarityScore` `number` 此範例的相似度分數。

| JSON 表示法 |
|---|
| ``` { "example": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example`) }, "similarityScore": number } ``` |
