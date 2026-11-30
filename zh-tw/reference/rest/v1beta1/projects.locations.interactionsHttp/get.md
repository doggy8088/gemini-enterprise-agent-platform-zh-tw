---
title: "方法：projects.locations.interactionsHttp.get"
original_title: "Method: projects.locations.interactionsHttp.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/get"
lastmod: "2026-09-26T03:40:45+00:00"
---

**完整名稱**：projects.locations.interactionsHttp.get

根據其 `Interaction.id` 擷取單一互動的完整詳細資料。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要擷取的互動名稱。格式：interactions/{interaction}

### 查詢參數

`stream` `boolean` 若為 true，以 Server-Sent events 串流互動事件。
`lastEventId` `string` 若設定，從事件 ID 所標記事件之後的區塊繼續互動串流。僅可在 `stream` 為 true 時使用。
`includeInput
(deprecated)` `boolean` 若為 true，會在回應中包含輸入。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應是一般 HTTP 回應，其格式由方法定義。
