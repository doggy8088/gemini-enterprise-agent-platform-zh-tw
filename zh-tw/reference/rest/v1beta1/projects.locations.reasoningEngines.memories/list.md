---
title: "方法：projects.locations.reasoningEngines.memories.list"
original_title: "Method: projects.locations.reasoningEngines.memories.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.list

列出記憶。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/memories`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出其下記憶的 ReasoningEngine 資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 查詢參數

`filter` `string` 選填。標準清單篩選條件。更多詳細資訊，請參閱 [AIP-160](https://google.aip.dev/160)。

支援的欄位：\* `scope`（以 JSON 字串表示，僅支援相等比對）\* `topics`（例如 `topics.custom_memory_topic_label: "example topic" OR
topics.managed_memory_topic: USER_PREFERENCES`）
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。
`orderBy` `string` 選填。標準清單排序字串。若未指定，預設順序為 `createTime desc`。若有指定，所提供欄位的預設排序順序為遞增。

更多詳細資訊，請參閱 [AIP-132](https://google.aip.dev/132)。

支援的欄位：\* `createTime` \* `updateTime`

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ListMemoriesResponse` 執行個體。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.memories.list`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。