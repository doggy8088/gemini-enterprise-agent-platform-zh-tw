---
title: "方法：projects.locations.featureOnlineStores.featureViews.generateFetchAccessToken"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.generateFetchAccessToken"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/generateFetchAccessToken"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.generateFetchAccessToken

為指定特徵檢視產生存取 token 的 RPC。同一 FeatureOnlineStore 之下的 FeatureView 共用相同的存取 token。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:generateFetchAccessToken`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/generateFetchAccessToken#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.GenerateFetchAccessToken` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `accessToken` `string` OAuth 2.0 存取 token。
`expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` token 過期時間。一定會設定此欄位。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "accessToken": string, "expireTime": string } ``` |

### IAM 權限

在 `featureView` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.fetchFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
