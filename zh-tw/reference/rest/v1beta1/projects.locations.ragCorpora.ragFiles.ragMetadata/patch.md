---
title: "方法：ragMetadata.patch"
original_title: "Method: ragMetadata.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/patch"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 方法：ragMetadata.patch

**完整名稱**：projects.locations.ragCorpora.ragFiles.ragMetadata.patch

更新 RagMetadata。

### 端點

patch `https://{service-endpoint}/v1beta1/{ragMetadata.name}`   
`PATCH https://{service-endpoint}/v1beta1/{ragMetadata.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`ragMetadata.name` `string` 識別碼。 RagMetadata 的資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}/ragMetadata/{ragMetadata}`

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata` 的執行個體。
