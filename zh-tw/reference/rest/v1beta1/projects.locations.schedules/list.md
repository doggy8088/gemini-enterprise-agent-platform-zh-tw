---
title: "方法：projects.locations.schedules.list"
original_title: "Method: projects.locations.schedules.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.schedules.list

列出某個位置中的 Schedule。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/schedules`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 Schedule 的位置的資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的 Schedule。支援下列欄位：

- `displayName`：支援 `=`、`!=` 比較和 `:` 萬用字元。
- `state`：支援 `=` 和 `!=` 比較。
- `request`：支援檢查是否存在。（例如 `createPipelineJobRequest:*` --\> Schedule 具有 createPipelineJobRequest）。
- `createTime`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。值必須採用 RFC 3339 格式。
- `startTime`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。值必須採用 RFC 3339 格式。
- `endTime`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較和 `:*` 存在檢查。值必須採用 RFC 3339 格式。
- `nextRunTime`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。值必須採用 RFC 3339 格式。

篩選運算式可使用邏輯運算子（`NOT`、`AND` \& `OR`）組合。定義篩選運算式的語法依據 <https://google.aip.dev/160>。

範例：

- `state="ACTIVE" AND displayName:"my_schedule_*"`
- `NOT displayName="my_schedule"`
- `createTime>"2021-05-18T00:00:00Z"`
- `endTime>"2021-05-18T00:00:00Z" OR NOT endTime:*`
- `createPipelineJobRequest:*`
`pageSize` `integer` 標準清單頁面大小。若未指定，預設為 100。
`pageToken` `string` 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list#google.cloud.aiplatform.v1beta1.ScheduleService.ListSchedules` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list#body.ListSchedulesResponse.FIELDS.next_page_token` 取得。
`orderBy` `string` 以逗號分隔的排序欄位清單。預設排序順序為遞增順序。在欄位名稱後加上 "desc" 可改為遞減排序。您可以提供多個 orderBy 欄位。

例如，使用 "createTime desc, endTime" 會依建立時間遞減排序結果；若有多個排程具有相同的建立時間，則依結束時間遞增排序。

若未指定 orderBy，預設會依 createTime 遞減排序。

支援的欄位：

- `createTime`
- `startTime`
- `endTime`
- `nextRunTime`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list#google.cloud.aiplatform.v1beta1.ScheduleService.ListSchedules` 的回應訊息

若成功，回應主體包含具有下列結構的資料：
欄位 `schedules[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule`)`` 所要求頁面中的 Schedule 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "schedules": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.schedules.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
