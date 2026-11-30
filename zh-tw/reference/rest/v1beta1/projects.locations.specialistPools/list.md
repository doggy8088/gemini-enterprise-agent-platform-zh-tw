---
title: "方法：projects.locations.specialistPools.list"
original_title: "Method: projects.locations.specialistPools.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.specialistPools.list

列出某個 Location 中的 SpecialistPool。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/specialistPools`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。SpecialistPool 父項資源的名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。通常可從上一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list#google.cloud.aiplatform.v1beta1.SpecialistPoolService.ListSpecialistPools` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list#body.ListSpecialistPoolsResponse.FIELDS.next_page_token` 取得。如果為空，傳回第一頁。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。FieldMask 代表一組

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list#google.cloud.aiplatform.v1beta1.SpecialistPoolService.ListSpecialistPools` 的回應訊息。

如果成功，回應主體會包含具有以下結構的資料：
欄位 `specialistPools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools#SpecialistPool`)`` 符合請求中指定篩選條件的 SpecialistPool 清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON representation |
|---|
| ``` { "specialistPools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools#SpecialistPool`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.specialistPools.list`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。