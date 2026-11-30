---
title: "方法：projects.modelGardenEula.check"
original_title: "Method: projects.modelGardenEula.check"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.modelGardenEula/check"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.modelGardenEula.check

檢查發布者模型的 EULA 接受狀態。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/modelGardenEula:check`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要求存取指定模型的專案。格式為 `projects/{project}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `publisherModel` `string` 必填。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PublisherModelEulaAcceptance` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。