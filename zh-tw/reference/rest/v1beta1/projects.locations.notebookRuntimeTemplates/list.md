---
title: "方法：projects.locations.notebookRuntimeTemplates.list"
original_title: "Method: projects.locations.notebookRuntimeTemplates.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.notebookRuntimeTemplates.list

列出指定位置中的 NotebookRuntimeTemplate。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/notebookRuntimeTemplates`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 NotebookRuntimeTemplate 的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `notebookRuntimeTemplate` 支援 = 與 !=。`notebookRuntimeTemplate` 代表 NotebookRuntimeTemplate 識別碼，即 NotebookRuntimeTemplate `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate.FIELDS.name` 的最後一個區段。
- `displayName` 支援 = 與 !=
- `labels` 支援一般對應函式，說明如下：
  - `labels.key=value` - 鍵：值相等
  - \`labels.key:\* or labels:key - 鍵存在性
  - 包含空格的鍵必須加上引號。`labels."a key"`。
- `notebookRuntimeType` 支援 = 與 !=。notebookRuntimeType 列舉：\[USER_DEFINED, ONE_CLICK\]。
- `machineType` 支援 = 與 !=.
- `acceleratorType` 支援 = 與 !=.

部分範例：

- `notebookRuntimeTemplate=notebookRuntimeTemplate123`
- `displayName="myDisplayName"`
- `labels.myKey="myValue"`
- `notebookRuntimeType=USER_DEFINED`
- `machineType=e2-standard-4`
- `acceleratorType=NVIDIA_TESLA_T4`
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單分頁 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/list#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimeTemplates` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/list#body.ListNotebookRuntimeTemplatesResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 選填。要排序的欄位清單（以逗號分隔），依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

範例：`displayName, createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/list#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimeTemplates` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `notebookRuntimeTemplates[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate`)`` 所請求頁面中的 NotebookRuntimeTemplate 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。傳送至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "notebookRuntimeTemplates": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimeTemplates.list`

如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。