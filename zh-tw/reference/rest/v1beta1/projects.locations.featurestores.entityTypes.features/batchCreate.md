---
title: "方法：projects.locations.featurestores.entityTypes.features.batchCreate"
original_title: "Method: projects.locations.featurestores.entityTypes.features.batchCreate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/batchCreate"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.features.batchCreate

在指定的 EntityType 中批次建立特徵。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/features:batchCreate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立這批特徵的 EntityType／FeatureGroup 資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` `projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `requests[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/batchCreate#CreateFeatureRequest`)`` 必填。指定要建立的特徵的請求訊息。所有特徵都必須建立在同一個父層 EntityType／FeatureGroup 之下。每個子請求訊息中的 `parent` 欄位可以省略。如果子請求中設定了 `parent`，則其值必須與此請求訊息中的 `parent` 值相符。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
