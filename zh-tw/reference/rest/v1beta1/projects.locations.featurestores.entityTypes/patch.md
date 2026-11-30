---
title: "方法：projects.locations.featurestores.entityTypes.patch"
original_title: "Method: projects.locations.featurestores.entityTypes.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.patch

更新單一 EntityType 的參數。

### 端點

patch `https://{service-endpoint}/v1beta1/{entityType.name}`   
`PATCH https://{service-endpoint}/v1beta1/{entityType.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType.name` `string` 不可變更。EntityType 的名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

最後一部分 entityType 由用戶端指派。entityType 最多可為 64 個字元，僅可包含 ASCII 拉丁字母 A-Z 和 a-z、底線 (_)，以及開頭為字母的 ASCII 數字 0-9。在同一個 featurestore 中，此值是唯一的。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 欄位遮罩用於指定更新時要覆寫 EntityType 資源中的哪些欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若欄位位於遮罩中，就會被覆寫。若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。將 updateMask 設為 `*` 可覆寫所有欄位。

可更新的欄位：

- `description`
- `labels`
- `monitoringConfig.snapshot_analysis.disabled`
- `monitoringConfig.snapshot_analysis.monitoring_interval_days`
- `monitoringConfig.snapshot_analysis.staleness_days`
- `monitoringConfig.import_features_analysis.state`
- `monitoringConfig.import_features_analysis.anomaly_detection_baseline`
- `monitoringConfig.numerical_threshold_config.value`
- `monitoringConfig.categorical_threshold_config.value`
- `offlineStorageTtlDays`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes#EntityType` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes#EntityType` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
