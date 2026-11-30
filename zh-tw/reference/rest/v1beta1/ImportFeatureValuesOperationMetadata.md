---
title: "ImportFeatureValuesOperationMetadata"
original_title: "ImportFeatureValuesOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ImportFeatureValuesOperationMetadata"
lastmod: "2026-06-09T17:56:36+00:00"
---

# ImportFeatureValuesOperationMetadata

匯入特徵值的作業詳細資訊。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` Featurestore 匯入特徵值的作業中繼資料。
`importedEntityCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此作業已匯入的實體數量。
`importedFeatureValueCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此作業已匯入的特徵值數量。
`sourceUris[]` `string` 匯入特徵值的來源 URI。
`invalidRowCount` `string (https://developers.google.com/discovery/v1/type-format format)` 輸入來源中未匯入的資料列數，原因可能是以下任一情況：\* 沒有任何 featureValues。\* entityId 為 null。\* 時間戳記為 null。\* 無法剖析（適用於 CSV 來源）。
`timestampOutsideRetentionRowsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 因時間戳記超出保留範圍而未擷取的資料列數。
`blockingOperationIds[]` `string (https://developers.google.com/discovery/v1/type-format format)` 在單一 EntityType 下執行且正在阻擋此作業的 ImportFeatureValues 作業清單。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "importedEntityCount": string, "importedFeatureValueCount": string, "sourceUris": [ string ], "invalidRowCount": string, "timestampOutsideRetentionRowsCount": string, "blockingOperationIds": [ string ] } ``` |