---
title: "方法：projects.locations.models.updateExplanationDataset"
original_title: "Method: projects.locations.models.updateExplanationDataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/updateExplanationDataset"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.models.updateExplanationDataset

逐步更新範例模型所使用的資料集。

### 端點

post `https://{service-endpoint}/v1beta1/{model}:updateExplanationDataset`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`model` `string` 必填。 要更新的模型的資源名稱。 格式：`projects/{project}/locations/{location}/models/{model}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `examples` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Examples`)`` 包含資料集位置的範例設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `model` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
