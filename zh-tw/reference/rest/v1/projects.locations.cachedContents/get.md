---
title: "取得快取內容"
original_title: "get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents/get"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.cachedContents.get

取得快取內容設定

### 端點

get `https://{service-endpoint}/v1/{name}`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`name` `string` 必填。參照快取內容的資源名稱

### 要求主體

要求主體必須為空。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents#CachedContent`。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。