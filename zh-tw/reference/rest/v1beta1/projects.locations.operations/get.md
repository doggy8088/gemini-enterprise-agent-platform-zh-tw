---
title: "方法：operations.get"
original_title: "Method: operations.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/get"
lastmod: "2026-06-09T17:56:50+00:00"
---

# 方法：operations.get

**完整名稱**：projects.locations.operations.get

取得長時間執行作業的最新狀態。用戶端可以使用此方法，按照 API 服務建議的間隔輪詢作業結果。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 作業資源的名稱。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。