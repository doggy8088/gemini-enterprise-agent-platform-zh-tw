---
title: "擷取特徵值"
original_title: "fetchFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.fetchFeatureValues

擷取 FeatureView 之下的特徵值。

### 端點

post `https://{service-endpoint}/v1/{featureView}:fetchFeatureValues`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)其中之一。

### 路徑參數

`featureView` `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 要求主體

要求主體包含下列結構的資料：
欄位 `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FeatureViewDataKey`)`` 選填。要擷取特徵值的請求鍵。
`dataFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#FeatureViewDataFormat`)`` 選填。回應資料格式。若未設定，將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#FeatureViewDataFormat.ENUM_VALUES.KEY_VALUE`。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/FetchFeatureValuesResponse` 的執行個體。

### IAM 權限

需要在 `featureView` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.fetchFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## FeatureViewDataFormat

特徵檢視中的資料格式。

| Enums ||
|---|---|
| `FEATURE_VIEW_DATA_FORMAT_UNSPECIFIED` | 未設定。將視為鍵值格式。 |
| `KEY_VALUE` | 以鍵值格式傳回回應資料。 |
| `PROTO_STRUCT` | 以 proto Struct 格式傳回回應資料。 |
