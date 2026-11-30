---
title: "方法：projects.locations.metadataStores.contexts.list"
original_title: "Method: projects.locations.metadataStores.contexts.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.list

列出 MetadataStore 中的 Contexts。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/contexts`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出其中 Contexts 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 查詢參數

`pageSize` `integer` 要傳回的 Contexts 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。
`pageToken` `string` 頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/list#google.cloud.aiplatform.v1beta1.MetadataService.ListContexts` 呼叫。提供此 token 以擷取後續頁面。

分頁時，所有其他提供的參數必須與提供頁面 token 的呼叫相符。（否則請求將失敗並傳回 INVALID_ARGUMENT 錯誤。）
`filter` `string` 指定 Contexts 須滿足才能納入結果集的布林條件之篩選器。定義篩選器查詢的語法以 <https://google.aip.dev/160> 為依據。支援的篩選器組如下：

- **attribute filtering**：例如：`display_name = "test"`。支援的欄位包括：`name`、`display_name`、`schema_title`、`create_time` 與 `update_time`。時間欄位（例如 `create_time` 與 `update_time`）的值必須以 RFC-3339 格式指定。例如：`create_time = "2020-11-19T11:30:00-04:00"`。
- **metadata field**：若要依中繼資料欄位篩選，請使用如下的走訪運算：`metadata.<fieldName>.<typeValue>`。例如：`metadata.field_1.number_value = 10.0`。若欄位名稱包含特殊字元（例如冒號），可將其嵌入雙引號內。例如：`metadata."field:1".number_value = 10.0`
- **Parent Child filtering**：若要依父子關係篩選 Contexts，請使用如下的 HAS 運算子：

`
parentContexts:
"projects/<projectNumber>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<contextId>"
childContexts:
"projects/<projectNumber>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<contextId>"
`

上述各支援的篩選器類型可使用邏輯運算子 (`AND` \& `OR`) 組合。允許的最大巢狀運算式深度為 5。

例如：`display_name = "test" AND metadata.field1.bool_value = true`。
`orderBy` `string` 訊息清單的排序方式。指定排序值與排序作業。預設排序順序為遞增。若要指定某欄位的遞減順序，使用者在欄位後方附加「 desc」後綴；例如：「foo desc, bar」。子欄位以 `.` 字元指定，例如 foo.bar。詳情請參閱 <https://google.aip.dev/132#ordering>。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/list#google.cloud.aiplatform.v1beta1.MetadataService.ListContexts` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `contexts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`)`` 從 MetadataStore 擷取的 Contexts。
`nextPageToken` `string` 可傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/list#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若未填入此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "contexts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts#Context`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
