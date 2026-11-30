---
title: "方法：projects.locations.featureOnlineStores.featureViews.fetchFeatureValues"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.fetchFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.fetchFeatureValues

擷取 FeatureView 之下的特徵值。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:fetchFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` 選填。要擷取特徵值的請求鍵。
`dataFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataFormat`)`` 選填。回應資料格式。若未設定，將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataFormat#ENUM_VALUES.KEY_VALUE`。
`format
(deprecated)` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#Format`)`` 指定回應資料格式。若未設定，將使用鍵值格式。已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#body.request_body.FIELDS.data_format`。
`entity_id` `Union type` 要擷取特徵值的實體 ID。已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#body.request_body.FIELDS.data_key`。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`id
(deprecated)` `string` 簡單 ID。整個字串將按原樣使用，以識別要擷取特徵值的實體。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse` 的執行個體。

### IAM 權限

在 `featureView` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.fetchFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## Format

> [!WARNING]
> This item is deprecated!

回應資料的格式。

| 列舉 ||
|---|---|
| `FORMAT_UNSPECIFIED` | 未設定。將視為鍵值格式。 |
| `KEY_VALUE` | 以鍵值格式傳回回應資料。 |
| `PROTO_STRUCT` | 以 proto Struct 格式傳回回應資料。 |
