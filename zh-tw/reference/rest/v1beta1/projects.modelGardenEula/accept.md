---
title: "方法：projects.modelGardenEula.accept"
original_title: "Method: projects.modelGardenEula.accept"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.modelGardenEula/accept"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.modelGardenEula.accept

接受發布者模型的 EULA 接受狀態。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/modelGardenEula:accept`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。為具名模型請求存取權的專案。格式：`projects/{project}`。

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `publisherModel` `string` 必填。PublisherModel 資源的名稱。格式：`publishers/{publisher}/models/{publisherModel}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PublisherModelEulaAcceptance` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。