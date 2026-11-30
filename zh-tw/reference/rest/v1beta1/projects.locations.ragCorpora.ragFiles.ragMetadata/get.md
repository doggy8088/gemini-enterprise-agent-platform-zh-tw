---
title: "方法：ragMetadata.get"
original_title: "Method: ragMetadata.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/get"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：ragMetadata.get

**完整名稱**：projects.locations.ragCorpora.ragFiles.ragMetadata.get

取得 RagMetadata。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`name` `string` 必填。 RagMetadata 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}/ragMetadata/{ragMetadata}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata` 的執行個體。
