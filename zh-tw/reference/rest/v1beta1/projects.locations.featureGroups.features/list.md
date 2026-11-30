---
title: "方法：projects.locations.featureGroups.features.list"
original_title: "Method: projects.locations.featureGroups.features.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featureGroups.features.list

列出指定 FeatureGroup 中的特徵。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/features`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出特徵的 Location 資源名稱。以 entityType 為父層時的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` 以 featureGroup 為父層時的格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 查詢參數

`filter` `string` 列出符合篩選運算式的特徵。支援下列篩選器：

- `valueType`：支援 `=` 與 `!=` 比較。
- `createTime`：支援 `=`、`!=`、`\<`、`\>`、`\>=` 與 `\<=` 比較。值必須採用 RFC 3339 格式。
- `updateTime`：支援 `=`、`!=`、`\<`、`\>`、`\>=` 與 `\<=` 比較。值必須採用 RFC 3339 格式。
- `labels`：支援鍵值相等比較，也支援檢查鍵是否存在。

範例：

- `valueType = DOUBLE` --\> 類型為 DOUBLE 的特徵。
- `createTime > \"2020-01-31T15:30:00.000000Z\" OR
  updateTime > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立或更新的 EntityType。
- `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 與 (env: prod) 標籤的特徵。
- `labels.env: *` --\> 任何具有以 'env' 為鍵的標籤的特徵。
`pageSize` `integer` 要傳回的特徵數量上限。服務傳回的數量可能會少於此值。如果未指定，最多會傳回 1000 個特徵。最大值為 1000；任何大於 1000 的值都會被強制設為 1000。
`pageToken` `string` 頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeatures` 呼叫或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatures` 呼叫。請提供此 token 以擷取下一頁。

進行分頁時，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeatures` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatures` 的所有其他參數，都必須與提供頁面 token 的那次呼叫相符。
`orderBy` `string` 要排序的欄位清單，以逗號分隔，依遞增順序排序。在欄位名稱後加上 "desc" 表示遞減排序。支援的欄位：

- `featureId`
- `valueType`（FeatureRegistry 特徵不支援）
- `createTime`
- `updateTime`
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`latestStatsCount` `integer` 僅適用於 Agent Platform 特徵存放區（舊版）。如果設定此值，則為回應中每個特徵傳回最新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#body.QUERY_PARAMETERS.latest_stats_count` 統計資料。有效值為 \[0, 10\]。如果統計資料的數量小於 \< `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#body.QUERY_PARAMETERS.latest_stats_count`，則傳回所有現有的統計資料。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ListFeaturesResponse` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
