---
title: "方法：ragDataSchemas.delete"
original_title: "Method: ragDataSchemas.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/delete"
lastmod: "2026-06-09T17:56:26+00:00"
---

# 方法：ragDataSchemas.delete

**完整名稱**：projects.locations.ragCorpora.ragDataSchemas.delete

刪除 RagDataSchema。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 RagDataSchema 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragDataSchemas/{ragDataSchema}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。