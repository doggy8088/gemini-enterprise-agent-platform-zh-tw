---
title: "方法：projects.locations.onlineEvaluators.patch"
original_title: "Method: projects.locations.onlineEvaluators.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/patch"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.onlineEvaluators.patch

更新 OnlineEvaluator 的欄位。

### 端點

patch `https://{service-endpoint}/v1beta1/{onlineEvaluator.name}`   
`PATCH https://{service-endpoint}/v1beta1/{onlineEvaluator.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`onlineEvaluator.name` `string` 識別碼。OnlineEvaluator 的資源名稱。格式：projects/{project}/locations/{location}/onlineEvaluators/{id}。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。欄位遮罩用於控制要更新哪些欄位。若未提供遮罩，系統會更新所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#OnlineEvaluator` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.onlineEvaluators.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
