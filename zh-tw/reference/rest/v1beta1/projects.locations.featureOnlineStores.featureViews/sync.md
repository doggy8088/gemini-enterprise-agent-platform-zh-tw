---
title: "方法：projects.locations.featureOnlineStores.featureViews.sync"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.sync"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/sync"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.sync

觸發 FeatureView 的隨選同步。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:sync`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` 必填。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/sync#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.SyncFeatureView` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `featureViewSync` `string` 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}/featureViewSyncs/{featureViewSync}`

| JSON 表示法 |
|---|
| ``` { "featureViewSync": string } ``` |

### IAM 權限

需要 `featureView` 資源具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.sync`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
