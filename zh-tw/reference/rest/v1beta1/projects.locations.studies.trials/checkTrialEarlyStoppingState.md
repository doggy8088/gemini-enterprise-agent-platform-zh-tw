---
title: "方法：projects.locations.studies.trials.checkTrialEarlyStoppingState"
original_title: "Method: projects.locations.studies.trials.checkTrialEarlyStoppingState"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/checkTrialEarlyStoppingState"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.studies.trials.checkTrialEarlyStoppingState

檢查 Trial 是否應停止。會傳回長時間執行作業。作業成功時，其中會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CheckTrialEarlyStoppingStateResponse`。

### 端點

post `https://{service-endpoint}/v1beta1/{trialName}:checkTrialEarlyStoppingState`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`trialName` `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `trialName` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trials.get`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。