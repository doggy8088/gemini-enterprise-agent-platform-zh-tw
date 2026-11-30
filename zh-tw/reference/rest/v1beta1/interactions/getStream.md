---
title: "方法：interactions.getStream"
original_title: "Method: interactions.getStream"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/interactions/getStream"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：interactions.getStream

完整型別的 proto，為 interactions.getPoll 的串流版本，會傳回 Interaction proto。

### 端點

get `https://{service-endpoint}/v1beta1/{name}:stream`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要擷取的互動名稱。格式：interactions/{interaction}

### 查詢參數

`stream` `boolean` 如果為 true，會以 Server-Sent events 串流互動事件。
`lastEventId` `string` 如果已設定，會從事件 ID 所標示事件之後的區塊繼續互動串流。僅可在 `stream` 為 true 時使用。
`includeInput
(deprecated)` `boolean` 如果為 true，會在回應中包含輸入。

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一串 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InteractionStreamingEvent` 執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.interactions.get`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。