---
title: "方法：projects.locations.models.listCheckpoints"
original_title: "Method: projects.locations.models.listCheckpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.models.listCheckpoints

列出指定模型版本的檢查點。

### 端點

get `https://{service-endpoint}/v1beta1/{name}:listCheckpoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要列出檢查點的模型版本名稱。`projects/{project}/locations/{location}/models/{model}@{version}` 範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本 ID 或別名，將使用最新版本。

### 查詢參數

`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersionCheckpoints` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#body.ListModelVersionCheckpointsResponse.FIELDS.next_page_token` 取得。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersionCheckpoints` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `checkpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#ModelVersionCheckpoint`)`` 模型版本檢查點清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/listCheckpoints#ModelVersionCheckpoint`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ModelVersionCheckpoint

> [!WARNING]
> This item is deprecated!

描述機器學習模型版本的檢查點。
欄位 `checkpointId` `string` 檢查點的 ID。
`epoch` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。
`step` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 step。

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string } ``` |
