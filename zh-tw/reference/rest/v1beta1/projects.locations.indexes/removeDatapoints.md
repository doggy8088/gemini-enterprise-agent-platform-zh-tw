---
title: "方法：projects.locations.indexes.removeDatapoints"
original_title: "Method: projects.locations.indexes.removeDatapoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/removeDatapoints"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.indexes.removeDatapoints

從 Index 移除 Datapoint。

### 端點

post `https://{service-endpoint}/v1beta1/{index}:removeDatapoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`index` `string` 必填。要更新的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `datapointIds[]` `string` 要刪除的 datapoint ID 清單。

### 回應主體

若成功，回應主體為空。

### IAM 權限

需要對 `index` 資源具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.update`

如需詳細資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
