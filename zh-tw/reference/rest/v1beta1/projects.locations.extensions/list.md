---
title: "方法：projects.locations.extensions.list"
original_title: "Method: projects.locations.extensions.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.extensions.list

列出指定位置中的擴充功能。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/extensions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出擴充功能的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。標準清單篩選器。支援的欄位： \* `displayName` \* `createTime` \* `updateTime`

更多詳細資料，請參閱 [AIP-160](https://google.aip.dev/160)。
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。
`orderBy` `string` 選填。要排序的欄位清單，以逗號分隔，依遞增順序排序。在欄位名稱後加上 "desc" 可使用遞減排序。支援的欄位： \* `displayName` \* `createTime` \* `updateTime`

範例：`displayName, createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/list#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.ListExtensions` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `extensions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#Extension`)`` 所要求頁面中的 Extension 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "extensions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#Extension`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.extensions.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).