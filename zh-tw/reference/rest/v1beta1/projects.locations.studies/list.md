---
title: "方法：projects.locations.studies.list"
original_title: "Method: projects.locations.studies.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.studies.list

列出與相關專案關聯的區域中的所有研究。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/studies`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出研究來源的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageToken` `string` 選填。用來要求下一頁結果的頁面 token。若未指定，則沒有後續頁面。
`pageSize` `integer` 選填。每「頁」結果最多傳回的研究數量。若未指定，服務會選擇適當的預設值。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies/list#google.cloud.aiplatform.v1beta1.VizierService.ListStudies` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `studies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies#Study`)`` 與專案相關聯的研究。
`nextPageToken` `string` 將此 token 作為後續呼叫的請求 `pageToken` 欄位傳遞。若省略此欄位，則沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "studies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies#Study`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.studies.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。