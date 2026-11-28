---
title: "SearchHint"
original_title: "SearchHint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint"
lastmod: "2026-09-19T04:16:41+00:00"
---

代表提供給搜尋索引引擎的提示。

| JSON 表示法 |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "knnHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#KnnHint`) }, "indexHint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#IndexHint`) } // End of mutually exclusive fields. } ``` |

| 欄位 ||
|---|---|
| 要使用的索引類型。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： ||
| `knnHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#KnnHint`)`` 選填。若有設定，搜尋將使用系統預設的 K 近鄰（KNN）索引引擎。 |
| `indexHint` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#IndexHint`)`` 選填。指定搜尋應使用特定的索引。 |
| 互斥欄位清單結束。 ||

## KnnHint

此類型沒有欄位。
若搜尋應明確在系統預設的 K 近鄰（KNN）索引引擎上執行，就會使用 KnnHint。

## IndexHint

用於指定搜尋所用索引的訊息。

| JSON 表示法 |
|---|
| ``` { "name": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "denseScannParams": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#DenseScannParams`) } // End of mutually exclusive fields. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。搜尋所用索引的資源名稱。該索引必須位於相同的專案、位置與集合中。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
| 索引的參數。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： ||
| `denseScannParams` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint#DenseScannParams`)`` 選填。Dense ScaNN 參數。 |
| 互斥欄位清單結束。 ||

## DenseScannParams

Dense ScaNN 的參數。

| JSON 表示法 |
|---|
| ``` { "targetRecall": number } ``` |

| 欄位 ||
|---|---|
| `targetRecall` | `number` 選填。搜尋的目標召回率。必須是範圍 \[0, 1\] 內的 double 值。搜尋會以達成此召回率水準為目標，但不保證一定達成。 |
