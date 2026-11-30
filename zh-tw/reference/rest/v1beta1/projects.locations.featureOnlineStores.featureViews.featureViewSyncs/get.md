---
title: "方法：projects.locations.featureOnlineStores.featureViews.featureViewSyncs.get"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.featureViewSyncs.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/get"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.featureViewSyncs.get

取得單一 FeatureViewSync 的詳細資料。

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。 FeatureViewSync 資源的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}/featureViewSyncs/{featureViewSync}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs#FeatureViewSync` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViewSyncs.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。