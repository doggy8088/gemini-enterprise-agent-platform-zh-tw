---
title: "方法：projects.locations.cachedContents.list"
original_title: "Method: projects.locations.cachedContents.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.cachedContents.list

列出專案中的快取內容

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/cachedContents`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。擁有這組快取內容的父項。

### 查詢參數

`pageSize` `integer` 選填。要傳回的快取內容數量上限。服務傳回的數量可能少於此值。如果未指定，將傳回預設（低於上限）的項目數量。最大值為 1000；超過 1000 的值會被強制設為 1000。
`pageToken` `string` 選填。從先前的 `cachedContents.list` 呼叫收到的頁面 token。提供此 token 可擷取後續頁面。

分頁時，提供給 `cachedContents.list` 的所有其他參數，必須與提供頁面 token 的那次呼叫一致。

### 請求主體

請求主體必須為空。

### 回應主體

回應包含 CachedContents 清單。

如果成功，回應主體包含下列結構的資料：
欄位 `cachedContents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent`)`` 快取內容清單。
`nextPageToken` `string` 可做為 `pageToken` 傳送以擷取下一頁的 token。如果省略這個欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "cachedContents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.list`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。