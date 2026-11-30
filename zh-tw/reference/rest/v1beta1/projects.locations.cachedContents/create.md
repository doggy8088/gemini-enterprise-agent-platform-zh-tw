---
title: "方法：projects.locations.cachedContents.create"
original_title: "Method: projects.locations.cachedContents.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.cachedContents.create

建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/cachedContents`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。將建立快取內容的父項資源

### 請求主體

請求主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent` 執行個體。

### 回應主體

如果成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent` 執行個體。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.create`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。