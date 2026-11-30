---
title: "方法：projects.locations.featurestores.entityTypes.features.create"
original_title: "Method: projects.locations.featurestores.entityTypes.features.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.features.create

在指定的 EntityType 中建立新的特徵。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/features`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立特徵的 EntityType 或 FeatureGroup 資源名稱。以 entityType 為父層時的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` 以 featureGroup 為父層時的格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 查詢參數

`featureId` `string` 必填。要用於此特徵的 ID，此 ID 將成為特徵資源名稱的最後一個組成部分。

此值最多可為 128 個字元，有效字元為 `[a-z0-9_]`。第一個字元不能是數字。

此值在 EntityType／FeatureGroup 內必須是唯一的。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
