---
title: "方法：projects.locations.featureOnlineStores.featureViews.create"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.create

在指定的 FeatureOnlineStore 中建立新的 FeatureView。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/featureViews`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要建立 FeatureView 的 FeatureOnlineStore 資源名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}`

### 查詢參數

`featureViewId` `string` 必填。 要用於 FeatureView 的 ID，將成為 FeatureView 資源名稱的最後一個組成部分。

此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。第一個字元不能是數字。

此值在 FeatureOnlineStore 內必須是唯一的。
`runSyncImmediately` `boolean` 不可變更。 若設為 true，將立即執行一次隨選同步，無論 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView.FIELDS.sync_config` 是否已設定。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。