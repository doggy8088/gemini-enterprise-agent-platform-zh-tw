---
title: "方法：projects.locations.cachedContents.delete"
original_title: "Method: projects.locations.cachedContents.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/delete"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.cachedContents.delete

刪除快取內容

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。參照快取內容的資源名稱

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體為空的 JSON 物件。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.delete`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。