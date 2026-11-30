---
title: "FeatureViewDataKey"
original_title: "FeatureViewDataKey"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey"
lastmod: "2026-09-01T18:06:28+00:00"
---

特徵檢視的查詢鍵。
欄位 `key_oneof` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`key` `string` 用於查詢的字串鍵。
`compositeKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey#CompositeKey`)`` 實際的實體 ID 將由此結構組成。此定義應與 FeatureView 規格中定義 ID 的方式一致。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // key_oneof "key": string, "compositeKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey#CompositeKey`) } // Union type } ``` |

## CompositeKey

由數個部分（資料欄）組成的 ID。
欄位 `parts[]` `string` 用於建構實體 ID 的部分。應與 FeatureView 中定義的相同 ID 資料欄、依相同順序對應。

| JSON 表示法 |
|---|
| ``` { "parts": [ string ] } ``` |