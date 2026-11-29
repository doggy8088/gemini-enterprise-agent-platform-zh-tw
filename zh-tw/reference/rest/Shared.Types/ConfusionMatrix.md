---
title: "ConfusionMatrix"
original_title: "ConfusionMatrix"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix"
lastmod: "2026-06-09T17:56:40+00:00"
---

# ConfusionMatrix

欄位 `annotationSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix#AnnotationSpecRef`)`` 混淆矩陣中使用的 AnnotationSpec。

對於 AutoML 文字擷取，系統會在最後加入一個特殊的負向 AnnotationSpec，其 `id` 為空且 `displayName` 為 "NULL"。
`rows[]` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 混淆矩陣中的列。列數等於 `annotationSpecs` 的大小。`rows[i][j]` 是指 ground truth 為 `annotationSpecs[i]`、且被評估的模型預測為 `annotationSpecs[j]` 的 DataItem 數量。

對於文字擷取，當 `annotationSpecs[i]` 是 `annotationSpecs` 中的最後一個元素，亦即特殊的負向 AnnotationSpec 時，`rows[i][j]` 是指 `annoatationSpec[j]` 的預測實體數量，這些實體未被標註為任何 ground truth AnnotationSpec。當 annotationSpecs\[j\] 是特殊的負向 AnnotationSpec 時，`rows[i][j]` 是指 ground truth 為 `annotationSpec[i]`、但未被模型預測為實體的實體數量。最後一個儲存格的值，亦即 i == j 且 `annotationSpec[i]` 為特殊的負向 AnnotationSpec 時的 `row[i][j]`，恆為 0。

| JSON representation |
|---|
| ``` { "annotationSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ConfusionMatrix#AnnotationSpecRef`) } ], "rows": [ array ] } ``` |

## AnnotationSpecRef

欄位 `id` `string` AnnotationSpec 的 id。
`displayName` `string` AnnotationSpec 的顯示名稱。

| JSON representation |
|---|
| ``` { "id": string, "displayName": string } ``` |
