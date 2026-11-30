---
title: "方法：sessions.patch"
original_title: "Method: sessions.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/patch"
lastmod: "2026-06-09T17:57:02+00:00"
---

# 方法：sessions.patch

**完整名稱**：projects.locations.reasoningEngines.sessions.patch

更新指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session`。

### 端點

patch `https://{service-endpoint}/v1beta1/{session.name}`   
`PATCH https://{service-endpoint}/v1beta1/{session.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`session.name` `string` 識別碼。工作階段的資源名稱。格式：'projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}'。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。欄位遮罩用於控制要更新的欄位。若未提供遮罩，系統會更新所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session` 的執行個體。