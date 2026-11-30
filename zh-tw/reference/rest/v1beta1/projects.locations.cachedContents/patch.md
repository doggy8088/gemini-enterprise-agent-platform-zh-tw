---
title: "方法：projects.locations.cachedContents.patch"
original_title: "Method: projects.locations.cachedContents.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.cachedContents.patch

更新快取內容設定。

### 端點

patch `https://{service-endpoint}/v1beta1/{cachedContent.name}`   
`PATCH https://{service-endpoint}/v1beta1/{cachedContent.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`cachedContent.name` `string` 不可變更。識別碼。快取內容的伺服器產生資源名稱 格式：projects/{project}/locations/{location}/cachedContents/{cachedContent}

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。要更新的欄位清單。

這是以完整欄位名稱組成的逗號分隔清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent` 執行個體。

### 回應主體

如果成功，回應主體包含一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#CachedContent` 執行個體。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.cachedContents.update`

如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
