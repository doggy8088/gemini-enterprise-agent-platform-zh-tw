---
title: "ReadFeatureValuesResponse"
original_title: "ReadFeatureValuesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/readFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreOnlineServingService.ReadFeatureValues` 的回應訊息。
欄位 `header` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#Header`)`` 回應標頭。
`entityView` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#EntityView`)`` 具有特徵值的實體檢視。如果已請求所有特徵的值，這可能是 Featurestore 中的實體；如果只請求了部分特徵的值，則是 Featurestore 中實體的投影。

| JSON 表示法 |
|---|
| ``` { "header": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#Header`) }, "entityView": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#EntityView`) } } ``` |

## Header

含有已請求之 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/readFeatureValues#body.PATH_PARAMETERS.entity_type` 與 Features 的中繼資料的回應標頭。
欄位 `entityType` `string` 來自 `ReadFeatureValuesRequest` 的 EntityType 資源名稱。值格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`。
`featureDescriptors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#FeatureDescriptor`)`` 特徵中繼資料清單，對應於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#EntityView.FIELDS.data` 的每一筆資料。

| JSON 表示法 |
|---|
| ``` { "entityType": string, "featureDescriptors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#FeatureDescriptor`) } ] } ``` |

## FeatureDescriptor

已請求特徵的中繼資料。
欄位 `id` `string` 特徵 ID。

| JSON 表示法 |
|---|
| ``` { "id": string } ``` |

## EntityView

具有特徵值的實體檢視。
欄位 `entityId` `string` 已請求實體的 ID。
`data[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#Data`)`` 每一筆資料會保存一個已請求特徵的 k 個已請求值。如果已請求的特徵不存在任何值，對應的儲存格會是空的。其大小與順序和標頭 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#FIELDS.header` 中的特徵相同。

| JSON 表示法 |
|---|
| ``` { "entityId": string, "data": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#Data`) } ] } ``` |

## Data

用來保存請求中某個特徵的值（隨時間先後連續）之容器。
欄位 `data` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 如果請求的是單一值，則為特徵值。
`values` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#FeatureValueList`)`` 如果請求的是隨時間先後連續的值，則為特徵值清單。如果請求的值數量大於現有特徵值的數量，不存在的值會被省略，而不會以空白形式回傳。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // data "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) }, "values": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse#FeatureValueList`) } // Union type } ``` |

## FeatureValueList

值清單的容器。
欄位 `values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 特徵值清單。所有值應為相同的資料類型。

| JSON 表示法 |
|---|
| ``` { "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) } ] } ``` |
