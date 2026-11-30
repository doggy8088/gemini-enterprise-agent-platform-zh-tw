---
title: "方法：projects.locations.datasets.datasetVersions.restore"
original_title: "Method: projects.locations.datasets.datasetVersions.restore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/restore"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.datasets.datasetVersions.restore

還原資料集版本。

### 端點

get `https://{service-endpoint}/v1beta1/{name}:restore`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。DatasetVersion 資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{datasetVersion}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasetVersions.restore`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。