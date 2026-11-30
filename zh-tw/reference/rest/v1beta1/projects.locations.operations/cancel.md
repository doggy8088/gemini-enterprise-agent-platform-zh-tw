---
title: "方法：operations.cancel"
original_title: "Method: operations.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/cancel"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：operations.cancel

**完整名稱**：projects.locations.operations.cancel

對長時間執行的作業啟動非同步取消。伺服器會盡力取消作業，但不保證成功。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/get#google.longrunning.Operations.GetOperation` 或其他方法，檢查取消是否成功，或作業是否在取消後仍已完成。成功取消後，作業不會被刪除；而是成為一個作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation.FIELDS.error` 值帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status.FIELDS.code` 為 `1`，對應 `code.CANCELLED`。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`name` `string` 要取消的作業資源名稱。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。
