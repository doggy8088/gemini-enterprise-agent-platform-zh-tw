---
title: "DeleteFeatureValuesResponse"
original_title: "DeleteFeatureValuesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeleteFeatureValuesResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreService.DeleteFeatureValues` 的回應訊息。
欄位 `response` `Union type` 依據請求中指定的刪除選項而定的回應。以下為互斥欄位清單。在回應中，這些欄位最多只會有一個被設定：`selectEntity` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeleteFeatureValuesResponse#SelectEntity`)`` 針對指定要刪除之實體的請求的回應
`selectTimeRangeAndFeature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeleteFeatureValuesResponse#SelectTimeRangeAndFeature`)`` 針對指定時間範圍與特徵的請求的回應
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // response "selectEntity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeleteFeatureValuesResponse#SelectEntity`) }, "selectTimeRangeAndFeature": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeleteFeatureValuesResponse#SelectTimeRangeAndFeature`) } // Union type } ``` |

## SelectEntity

如果請求使用 SelectEntity 選項時的回應訊息。
欄位 `offlineStorageDeletedEntityRowCount` `string (https://developers.google.com/discovery/v1/type-format format)` 離線儲存空間中已刪除的實體資料列數量。每個資料列對應一個實體 ID 與一個時間戳記的組合。一個實體 ID 在離線儲存空間中可以有多個資料列。
`onlineStorageDeletedEntityCount` `string (https://developers.google.com/discovery/v1/type-format format)` 線上儲存空間中已刪除的實體數量。每個實體 ID 對應一個實體。

| JSON 表示法 |
|---|
| ``` { "offlineStorageDeletedEntityRowCount": string, "onlineStorageDeletedEntityCount": string } ``` |

## SelectTimeRangeAndFeature

如果請求使用 SelectTimeRangeAndFeature 選項時的回應訊息。
欄位 `impactedFeatureCount` `string (https://developers.google.com/discovery/v1/type-format format)` 受到影響的特徵或資料欄數量。這個數量與請求中的特徵數量相同。
`offlineStorageModifiedEntityRowCount` `string (https://developers.google.com/discovery/v1/type-format format)` 離線儲存空間中已修改的實體資料列數量。每個資料列對應一個實體 ID 與一個時間戳記的組合。一個實體 ID 在離線儲存空間中可以有多個資料列。在每個資料列中，只會刪除請求中指定的特徵。
`onlineStorageModifiedEntityCount` `string (https://developers.google.com/discovery/v1/type-format format)` 線上儲存空間中已修改的實體數量。每個實體 ID 對應一個實體。在每個實體中，只會刪除請求中指定的特徵。

| JSON 表示法 |
|---|
| ``` { "impactedFeatureCount": string, "offlineStorageModifiedEntityRowCount": string, "onlineStorageModifiedEntityCount": string } ``` |
