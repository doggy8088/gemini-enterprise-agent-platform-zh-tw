---
title: "方法：projects.locations.featureOnlineStores.featureViews.streamingFetchFeatureValues"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.streamingFetchFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.streamingFetchFeatureValues

雙向串流 RPC，可擷取 FeatureView 之下的特徵值。請求與回應之間不一定是一對一的對應關係，回應可能會亂序傳回，以降低延遲。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:streamingFetchFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `dataKeys[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` `dataFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataFormat`)`` 指定回應資料格式。若未設定，將使用 keyvalue 格式。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.StreamingFetchFeatureValues` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 回應狀態。如果狀態為 OK，則 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues#body.StreamingFetchFeatureValuesResponse.FIELDS.data` 將會填入資料。否則 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues#body.StreamingFetchFeatureValuesResponse.FIELDS.data_keys_with_error` 將會填入適當的資料鍵。此錯誤僅適用於所列的資料鍵，串流將保持開啟，以供後續的 \[FeatureOnlineStoreService.StreamingFetchFeatureValuesRequest\]\[\] 請求使用。
`data[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse`)`` `dataKeysWithError[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)``

| JSON 表示法 |
|---|
| ``` { "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "data": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse`) } ], "dataKeysWithError": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`) } ] } ``` |

### IAM 權限

需要 `featureView` 資源具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.fetchFeatureValues`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
