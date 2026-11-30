---
title: "方法：projects.locations.notebookRuntimes.list"
original_title: "Method: projects.locations.notebookRuntimes.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.notebookRuntimes.list

列出 Location 中的 NotebookRuntimes。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/notebookRuntimes`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 NotebookRuntimes 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`filter` `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。

- `notebookRuntime` 支援 = 與 !=。`notebookRuntime` 代表 NotebookRuntime ID，亦即 NotebookRuntime 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes#NotebookRuntime.FIELDS.name` 最後一個區段。
- `displayName` 支援 =、!= 與 regex。
- `notebookRuntimeTemplate` 支援 = 與 !=。`notebookRuntimeTemplate` 代表 NotebookRuntimeTemplate ID，亦即 NotebookRuntimeTemplate 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate.FIELDS.name` 最後一個區段。
- `healthState` 支援 = 與 !=。healthState 列舉：\[HEALTHY, UNHEALTHY, HEALTH_STATE_UNSPECIFIED\]。
- `runtimeState` 支援 = 與 !=。runtimeState 列舉：\[RUNTIME_STATE_UNSPECIFIED, RUNNING, BEING_STARTED, BEING_STOPPED, STOPPED, BEING_UPGRADED, ERROR, INVALID\]。
- `runtimeUser` 支援 = 與 !=。
- API 版本僅供 UI 使用：`uiState` 支援 = 與 !=。uiState 列舉：\[UI_RESOURCE_STATE_UNSPECIFIED, UI_RESOURCE_STATE_BEING_CREATED, UI_RESOURCE_STATE_ACTIVE, UI_RESOURCE_STATE_BEING_DELETED, UI_RESOURCE_STATE_CREATION_FAILED\]。
- `notebookRuntimeType` 支援 = 與 !=。notebookRuntimeType 列舉：\[USER_DEFINED, ONE_CLICK\]。
- `machineType` 支援 = 與 !=。
- `acceleratorType` 支援 = 與 !=。

部分範例如下：

- `notebookRuntime="notebookRuntime123"`
- `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"`
- `notebookRuntimeTemplate="notebookRuntimeTemplate321"`
- `healthState=HEALTHY`
- `runtimeState=RUNNING`
- `runtimeUser="test@google.com"`
- `uiState=UI_RESOURCE_STATE_BEING_DELETED`
- `notebookRuntimeType=USER_DEFINED`
- `machineType=e2-standard-4`
- `acceleratorType=NVIDIA_TESLA_T4`
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/list#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimes` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/list#body.ListNotebookRuntimesResponse.FIELDS.next_page_token` 取得。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`orderBy` `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 表示遞減排序。支援的欄位：

- `displayName`
- `createTime`
- `updateTime`

範例：`displayName, createTime desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/list#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimes` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `notebookRuntimes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes#NotebookRuntime`)`` 所要求頁面中的 NotebookRuntimes 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "notebookRuntimes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes#NotebookRuntime`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimes.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
