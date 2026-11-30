---
title: "方法：projects.locations.featurestores.entityTypes.features.patch"
original_title: "Method: projects.locations.featurestores.entityTypes.features.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/patch"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.features.patch

更新單一特徵的參數。

### 端點

patch `https://{service-endpoint}/v1beta1/{feature.name}`   
`PATCH https://{service-endpoint}/v1beta1/{feature.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`feature.name` `string` 不可變更。特徵的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{featureGroup}/features/{feature}`

最後一部分 feature 由用戶端指派。特徵最長可達 64 個字元，且只能由 ASCII 拉丁字母 A-Z 與 a-z、底線 (_)，以及以字母開頭的 ASCII 數字 0-9 組成。該值在指定的實體類型下是唯一的。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 欄位遮罩用於指定要在更新中覆寫的 Features 資源欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若欄位位於遮罩中，就會被覆寫。若使用者未提供遮罩，則只會覆寫請求中存在的非空白欄位。將 updateMask 設為 `*` 以覆寫所有欄位。

可更新的欄位：

- `description`
- `labels`
- `disableMonitoring`（FeatureRegistryService 特徵不支援）
- `pointOfContact`（FeaturestoreService FeatureStore 不支援）

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
