---
title: "Value"
original_title: "Value"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value"
lastmod: "2026-09-01T18:06:28+00:00"
---

`value` 代表動態型別值，可以是 null、數字、字串、布林值、遞迴結構值或值清單。value 的產生者應設定其中一種變體。未設定任何變體表示發生錯誤。
欄位 `kind` `Union type` 值的種類。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `nullValue` `null` 代表 null 值。
`numberValue` `number` 代表 double 值。
`stringValue` `string` 代表字串值。
`boolValue` `boolean` 代表布林值。
`structValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`)`` 代表結構化值。
`listValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value#ListValue`)`` 代表重複的 `value`。
`contentValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content`)`` 代表複合內容（文字、圖片等）。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // kind "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Struct`) }, "listValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value#ListValue`) }, "contentValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Content`) } // Union type } ``` |

## ListValue

`ListValue` 是重複值欄位的包裝。
欄位 `values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`)`` 動態型別值的重複欄位。

| JSON 表示法 |
|---|
| ``` { "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Value`) } ] } ``` |