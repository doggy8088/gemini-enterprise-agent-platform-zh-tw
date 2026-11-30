---
title: "方法：projects.locations.reasoningEngines.feedbackEntries.getFeedbackContext"
original_title: "Method: projects.locations.reasoningEngines.feedbackEntries.getFeedbackContext"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/getFeedbackContext"
lastmod: "2026-07-07T08:59:22+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.feedbackEntries.getFeedbackContext

擷取與 FeedbackEntry 相關聯的 FeedbackContext。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`name` `string` 必填。要擷取的 FeedbackContext 資源名稱。

格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/feedbackEntries/{feedbackEntry}/feedbackContext`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeedbackContext` 的執行個體。