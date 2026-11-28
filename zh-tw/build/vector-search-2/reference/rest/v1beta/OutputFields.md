---
title: "OutputFields"
original_title: "OutputFields"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields"
lastmod: "2026-06-09T17:56:40+00:00"
---

# OutputFields

定義 DataObject 中資料的輸出欄位結構。

| JSON 表示法 |
|---|
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| 欄位 ||
|---|---|
| `dataFields[]` | `string` 選填。要納入輸出結果的資料欄位。 |
| `vectorFields[]` | `string` 選填。要納入輸出結果的向量欄位。 |
| `metadataFields[]` | `string` 選填。要納入輸出結果的 DataObject 中繼資料欄位。 |
