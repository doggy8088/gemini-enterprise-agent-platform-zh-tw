---
title: "方法：projects.locations.indexEndpoints.deployIndex"
original_title: "Method: projects.locations.indexEndpoints.deployIndex"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/deployIndex"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.indexEndpoints.deployIndex

將 Index 部署至此 IndexEndpoint，並在其中建立 DeployedIndex。

### 端點

post `https://{service-endpoint}/v1beta1/{indexEndpoint}:deployIndex`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`indexEndpoint` `string` 必填。要用來部署 Index 的 IndexEndpoint 資源名稱。格式：`projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `deployedIndex` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndex`)`` 必填。要在 IndexEndpoint 內建立的 DeployedIndex。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `indexEndpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexEndpoints.deploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
