---
title: "方法：projects.locations.reasoningEngines.memories.retrieveProfiles"
original_title: "Method: projects.locations.reasoningEngines.memories.retrieveProfiles"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieveProfiles"
lastmod: "2026-07-31T18:03:29+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.memories.retrieveProfiles

擷取個人檔案。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/memories:retrieveProfiles`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`parent` `string` 必填。要從中擷取個人檔案的 ReasoningEngine 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `scope` `map (key: string, value: string)` 必填。要擷取的個人檔案的範圍。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveProfilesResponse` 的執行個體。