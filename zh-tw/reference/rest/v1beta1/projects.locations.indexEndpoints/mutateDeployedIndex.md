---
title: "方法：projects.locations.indexEndpoints.mutateDeployedIndex"
original_title: "Method: projects.locations.indexEndpoints.mutateDeployedIndex"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/mutateDeployedIndex"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.indexEndpoints.mutateDeployedIndex

更新 IndexEndpoint 下現有的 DeployedIndex。

### 端點

post `https://{service-endpoint}/v1beta1/{indexEndpoint}:mutateDeployedIndex`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`indexEndpoint` `string` 必填。要將 Index 部署至其中的 IndexEndpoint 資源名稱。格式：`projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。更新遮罩適用於該資源。支援的路徑為 `automaticResources`、`dedicatedResources`、`enableAccessLogging` 與 `deployedIndexAuthConfig`。若省略，服務會對所有欄位執行完整更新。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints#DeployedIndex` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `indexEndpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexEndpoints.deploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
