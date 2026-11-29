---
title: "取得特徵檢視"
original_title: "get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/get"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.get

取得單一 FeatureView 的詳細資料。

### 端點

get `https://{service-endpoint}/v1/{name}`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`name` `string` 必填。FeatureView 資源的名稱。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 要求主體

要求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews#FeatureView` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
