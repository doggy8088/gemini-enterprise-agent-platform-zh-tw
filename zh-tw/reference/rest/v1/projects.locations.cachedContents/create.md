---
title: "建立快取內容"
original_title: "create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/create"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.cachedContents.create

建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。

### 端點

post `https://{service-endpoint}/v1/{parent}/cachedContents`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`parent` `string` 必填。將建立快取內容的父項資源

### 要求主體

要求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#CachedContent`。

### 回應主體

如果成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#CachedContent`。

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。