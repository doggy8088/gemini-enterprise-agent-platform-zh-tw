---
title: "方法：projects.locations.metadataStores.contexts.delete"
original_title: "Method: projects.locations.metadataStores.contexts.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/delete"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.delete

刪除已儲存的 Context。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`

### 查詢參數

`force` `boolean` 強制刪除語意目前尚未定義。使用者不應使用此欄位。
`etag` `string` 選填。要刪除的 Context 的 etag。若提供此值，必須與伺服器的 etag 相符。否則，請求將失敗並傳回 FAILED_PRECONDITION。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
