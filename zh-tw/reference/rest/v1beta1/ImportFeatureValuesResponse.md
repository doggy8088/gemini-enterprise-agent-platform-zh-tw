---
title: "ImportFeatureValuesResponse"
original_title: "ImportFeatureValuesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ImportFeatureValuesResponse"
lastmod: "2026-06-09T17:56:45+00:00"
---

# ImportFeatureValuesResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreService.ImportFeatureValues` 的回應訊息。
欄位 `importedEntityCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此作業已匯入的實體數量。
`importedFeatureValueCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此作業已匯入的特徵值數量。
`invalidRowCount` `string (https://developers.google.com/discovery/v1/type-format format)` 輸入來源中未匯入的資料列數，原因可能是以下任一情況：\* 沒有任何 featureValues。\* entityId 為 null。\* 時間戳記為 null。\* 無法剖析（適用於 CSV 來源）。
`timestampOutsideRetentionRowsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 因特徵時間戳記超出保留範圍而未擷取的資料列數。

| JSON 表示法 |
|---|
| ``` { "importedEntityCount": string, "importedFeatureValueCount": string, "invalidRowCount": string, "timestampOutsideRetentionRowsCount": string } ``` |