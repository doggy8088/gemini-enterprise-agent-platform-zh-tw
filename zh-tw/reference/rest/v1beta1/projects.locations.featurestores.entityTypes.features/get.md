---
title: "方法：projects.locations.featurestores.entityTypes.features.get"
original_title: "Method: projects.locations.featurestores.entityTypes.features.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/get"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.features.get

取得單一特徵的詳細資料。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。特徵資源的名稱。以 entityType 為父項的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` 以 featureGroup 為父項的格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 查詢參數

`featureStatsAndAnomalySpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAndAnomalySpec`)`` 僅適用於 Agent Platform feature Store。若已設定，會根據此規格擷取由 FeatureMonitors 產生的 FeatureStatsAndAnomaly。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
