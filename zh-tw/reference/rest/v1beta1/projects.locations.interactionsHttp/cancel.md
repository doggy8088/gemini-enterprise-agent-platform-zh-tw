---
title: "方法：projects.locations.interactionsHttp.cancel"
original_title: "Method: projects.locations.interactionsHttp.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/cancel"
lastmod: "2026-09-26T03:40:45+00:00"
---

**完整名稱**：projects.locations.interactionsHttp.cancel

依 ID 取消互動。此方法僅適用於仍在執行中的背景互動。

### 端點

post `https://{service-endpoint}/v1beta1/{name}/cancel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消的互動名稱。格式：`interactions/{interaction}`.

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應是一般 HTTP 回應，其格式由方法定義。
