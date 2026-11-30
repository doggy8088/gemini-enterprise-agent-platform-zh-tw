---
title: "方法：projects.locations.cachedContents.get"
original_title: "Method: projects.locations.cachedContents.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/get"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.cachedContents.get

取得快取內容設定

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。參照快取內容的資源名稱

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent` 執行個體。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.get`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。