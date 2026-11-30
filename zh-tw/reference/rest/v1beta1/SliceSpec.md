---
title: "SliceSpec"
original_title: "SliceSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec"
lastmod: "2026-09-01T18:06:28+00:00"
---

指定資料應如何切片的規格。
欄位 `configs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#SliceConfig`))`` 此 SliceSpec 的對應設定。鍵是特徵的名稱。預設情況下，鍵會以 "instance" 作為字典前置詞，以符合 Vertex Batch Predictions 輸出格式。

| JSON 表示法 |
|---|
| ``` { "configs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#SliceConfig`) }, ... } } ``` |

## SliceConfig

包含此 SliceSpec 設定的規格訊息。當 `kind` 選為 `value` 和／或 `range` 時，只會計算一個切片。當 `allValues` 存在時，會針對 `config` 中對應鍵的每個可能標籤／值各計算一個切片。範例如下，資料集中特徵 zip_code 的值為 12345、23334、88888，特徵 country 的值為 "US"、"Canada"、"Mexico"：

範例 1：

    {
      "zip_code": { "value": { "floatValue": 12345.0 } }
    }

針對資料集中 zip_code 為 12345 的所有資料，產生一個切片。

範例 2：

    {
      "zip_code": { "range": { "low": 12345, "high": 20000 } }
    }

一個切片，包含 zip_code 介於 12345 與 20000 之間的資料。在此範例中，zip_code 為 12345 的資料會包含在此切片中。

範例 3：

    {
      "zip_code": { "range": { "low": 10000, "high": 20000 } },
      "country": { "value": { "stringValue": "US" } }
    }

一個切片，包含 zip_code 介於 10000 與 20000 之間且國家為 "US" 的資料。在此範例中，zip_code 為 12345 且國家為 "US" 的資料會包含在此切片中。

範例 4：

    { "country": {"allValues": { "value": true } } }

會計算三個切片，資料集中每個不重複的國家各一個。

範例 5：

    {
      "country": { "allValues": { "value": true } },
      "zip_code": { "value": { "floatValue": 12345.0 } }
    }

會計算三個切片，資料集中 zip_code 同為 12345 的每個不重複國家各一個。在此範例中，zip_code 為 12345 且國家為 "US" 的資料會在一個切片中，zip_code 為 12345 且國家為 "Canada" 的資料在另一個切片中，zip_code 為 12345 且國家為 "Mexico" 的資料在再另一個切片中，總共 3 個切片。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#Value`)`` 給定特徵的唯一特定值。範例：`{ "value": { "stringValue": "12345" } }`
`range` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#Range`)`` 數值特徵的值範圍。範例：`{"range":{"low":10000.0,"high":50000.0}}` 會將 12345 與 23334 納入切片中。
`allValues` `boolean` 若將 allValues 設為 true，則鍵控特徵的所有可能標籤都會另外計算一個切片。範例：`{"allValues":{"value":true}}`
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // kind "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#Value`) }, "range": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec#Range`) }, "allValues": boolean // Union type } ``` |

## Value

支援字串與浮點數的單一值。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`stringValue` `string` 字串類型。
`floatValue` `number` 浮點數類型。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // kind "stringValue": string, "floatValue": number // Union type } ``` |

## Range

切片的值範圍。`low` 為包含下限，`high` 為不包含上限。
欄位 `low` `number` 範圍的包含下限值。
`high` `number` 範圍的不包含上限值。

| JSON 表示法 |
|---|
| ``` { "low": number, "high": number } ``` |
