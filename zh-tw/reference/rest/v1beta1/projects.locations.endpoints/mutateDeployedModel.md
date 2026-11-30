---
title: "方法：projects.locations.endpoints.mutateDeployedModel"
original_title: "Method: projects.locations.endpoints.mutateDeployedModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/mutateDeployedModel"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.endpoints.mutateDeployedModel

更新現有的已部署模型。可更新的欄位包括 `minReplicaCount`、`maxReplicaCount`、`requiredReplicaCount`、`autoscalingMetricSpecs`、`disableContainerLogging`（僅限 v1）與 `enableContainerLogging`（僅限 v1beta1）。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint}:mutateDeployedModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint` `string` 必填。要在其中變更 DeployedModel 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `deployedModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`)`` 必填。要在 Endpoint 內變更的 DeployedModel。僅可變更下列欄位：

- `minReplicaCount`，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`
- `maxReplicaCount`，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`
- `requiredReplicaCount`，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.autoscaling_metric_specs`
- `disableContainerLogging`（僅限 v1）
- `enableContainerLogging`（僅限 v1beta1）
- `scaleToZeroSpec`，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`（僅限 v1beta1）
- `initialReplicaCount`，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`（僅限 v1beta1）
`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩套用至資源。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `endpoint` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.deploy`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
