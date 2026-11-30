---
title: "方法：projects.locations.models.evaluations/import"
original_title: "Method: projects.locations.models.evaluations/import"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations/import"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.models.evaluations.import

匯入外部產生的 ModelEvaluation。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/evaluations:import`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。父系模型資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `modelEvaluation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluation`)`` 必填。要匯入的 ModelEvaluation 資源。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluation` 的執行個體。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelEvaluations.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
