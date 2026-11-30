---
title: "方法：operations.delete"
original_title: "Method: operations.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/delete"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：operations.delete

**完整名稱**：projects.locations.operations.delete

刪除長時間執行的作業。此方法表示用戶端對作業結果不再感興趣。此方法不會取消作業。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`name` `string` 要刪除的作業資源名稱。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。
