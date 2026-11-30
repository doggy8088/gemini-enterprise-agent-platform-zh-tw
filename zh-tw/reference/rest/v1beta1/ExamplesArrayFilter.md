---
title: "ExamplesArrayFilter"
original_title: "ExamplesArrayFilter"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter"
lastmod: "2026-06-09T17:56:22+00:00"
---

# ExamplesArrayFilter

篩選範例的陣列中繼資料欄位。陣列欄位是指單一範例對應多個值的中繼資料。
欄位 `values[]` `string` 必填。用於篩選範例的值。
`arrayOperator` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter#ArrayOperator`)`` 必填。篩選時要使用的運算子邏輯。

| JSON 表示法 |
|---|
| ``` { "values": [ string ], "arrayOperator": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter#ArrayOperator`) } ``` |

## ArrayOperator

篩選時要使用的邏輯。

| 列舉 ||
|---|---|
| `ARRAY_OPERATOR_UNSPECIFIED` | 未指定。不應使用這個值。 |
| `CONTAINS_ANY` | 範例中的中繼資料陣列欄位必須包含至少一個值。 |
| `CONTAINS_ALL` | 範例中的中繼資料陣列欄位必須包含所有值。 |
