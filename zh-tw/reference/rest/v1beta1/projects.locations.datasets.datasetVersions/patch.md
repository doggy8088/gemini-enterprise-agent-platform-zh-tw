---
title: "方法：datasetVersions.patch"
original_title: "Method: datasetVersions.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/patch"
lastmod: "2026-06-09T17:56:26+00:00"
---

# 方法：datasetVersions.patch

**完整名稱**：projects.locations.datasets.datasetVersions.patch

更新 DatasetVersion。

### 端點

patch `https://{service-endpoint}/v1beta1/{datasetVersion.name}`   
`PATCH https://{service-endpoint}/v1beta1/{datasetVersion.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`datasetVersion.name` `string` 僅供輸出。識別碼。DatasetVersion 的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{datasetVersion}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於此資源。如需 `FieldMask` 的定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`. 可更新的欄位：

- `displayName`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`.

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions#DatasetVersion` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions#DatasetVersion` 的執行個體。