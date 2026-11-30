---
title: "ListFeaturesResponse"
original_title: "ListFeaturesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ListFeaturesResponse"
lastmod: "2026-06-09T17:56:32+00:00"
---

# ListFeaturesResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes.features/list#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeatures` 的回應訊息。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatures` 的回應訊息。
欄位 `features[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature`)`` 符合請求的特徵。
`nextPageToken` `string` 一個 token，可做為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features/list#body.QUERY_PARAMETERS.page_token` 傳送以擷取下一頁。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "features": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature`) } ], "nextPageToken": string } ``` |
