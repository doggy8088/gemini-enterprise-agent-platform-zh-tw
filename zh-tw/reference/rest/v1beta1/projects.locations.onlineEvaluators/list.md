---
title: "方法：projects.locations.onlineEvaluators.list"
original_title: "Method: projects.locations.onlineEvaluators.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.onlineEvaluators.list

列出指定專案與位置的 OnlineEvaluator。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/onlineEvaluators`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出的 OnlineEvaluator 的父項資源。格式：projects/{project}/locations/{location}.

### 查詢參數

`pageSize` `integer` 選填。要傳回的 OnlineEvaluator 數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 100 個 OnlineEvaluator。最大值為 100；超過 100 的值會強制調整為 100。依據 aip.dev/158。
`pageToken` `string` 選填。用來識別伺服器應傳回的結果頁面的 token。依據 aip.dev/158。
`filter` `string` 選填。標準清單篩選器。支援的欄位：\* `createTime` \* `updateTime` \* `agentResource` 範例：`createTime>"2026-01-01T00:00:00-04:00"`，其中時間戳記採用 RFC 3339 格式）依據 aip.dev/160。
`orderBy` `string` 選填。要排序的欄位清單，以逗號分隔。預設排序為遞增。在欄位名稱後加上 "desc" 可使用遞減排序。支援的欄位：\* `createTime` \* `updateTime`

範例：`createTime desc`。依據 aip.dev/132。

### 請求主體

請求主體必須為空。

### 回應主體

onlineEvaluators.list 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `onlineEvaluators[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#OnlineEvaluator`)`` 符合請求的 OnlineEvaluator 清單。
`nextPageToken` `string` 用來擷取下一頁的 token。缺少此欄位表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "onlineEvaluators": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#OnlineEvaluator`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.onlineEvaluators.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
