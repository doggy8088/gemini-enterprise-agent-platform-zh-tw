---
title: "FetchFeatureValuesResponse"
original_title: "FetchFeatureValuesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.FetchFeatureValues` 的回應訊息。
欄位 `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` 與此回應相關聯的資料鍵。僅會在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.StreamingFetchFeatureValues` RPC 中填入。
`format` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`keyValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePairList`)`` 鍵值格式的特徵值。
`protoStruct` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` proto Struct 格式的特徵值。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "dataKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`) }, // format "keyValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePairList`) }, "protoStruct": { object } // Union type } ``` |

## FeatureNameValuePairList

以鍵（特徵名稱）與（特徵）值配對格式呈現的回應結構。
欄位 `features[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePair`)`` 特徵名稱與值的清單。

| JSON 表示法 |
|---|
| ``` { "features": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FetchFeatureValuesResponse#FeatureNameValuePair`) } ] } ``` |

## FeatureNameValuePair

特徵名稱 \& 值配對。
欄位 `name` `string` 特徵簡稱。
`data` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 特徵值。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, // data "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) } // Union type } ``` |