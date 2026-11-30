---
title: "方法：projects.locations.reasoningEngines.feedbackEntries.updateFeedbackContext"
original_title: "Method: projects.locations.reasoningEngines.feedbackEntries.updateFeedbackContext"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/updateFeedbackContext"
lastmod: "2026-07-07T08:59:22+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.feedbackEntries.updateFeedbackContext

更新與 FeedbackEntry 相關聯的 FeedbackContext。

只有 updateMask 中指定的欄位會被修改。若遮罩為空，所有可變更欄位都會以請求中提供的值取代。

### 端點

patch `https://{service-endpoint}/v1beta1/{feedbackContext.name}`   
`PATCH https://{service-endpoint}/v1beta1/{feedbackContext.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`feedbackContext.name` `string` 識別碼。資源名稱。於建立時由伺服器指派。

格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/feedbackEntries/{feedbackEntry}/feedbackContext`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。控管要更新哪些欄位的欄位遮罩。若未設定或為空，FeedbackContext 的所有可變更欄位都會以 feedbackContext 的值取代。

這是以逗號分隔的欄位完整名稱清單。範例："user.displayName,photo"。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeedbackContext` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。