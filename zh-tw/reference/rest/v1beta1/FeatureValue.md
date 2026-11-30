---
title: "FeatureValue"
original_title: "FeatureValue"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue"
lastmod: "2026-09-01T18:06:28+00:00"
---

特徵的值。
欄位 `metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#Metadata`)`` 特徵值的 metadata。
`value` `Union type` 特徵的值。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `boolValue` `boolean` 布林類型的特徵值。
`doubleValue` `number` Double 類型的特徵值。
`int64Value` `string (https://developers.google.com/discovery/v1/type-format format)` Int64 特徵值。
`stringValue` `string` 字串特徵值。
`boolArrayValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#BoolArray`)`` 布林類型特徵值的清單。
`doubleArrayValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#DoubleArray`)`` Double 類型特徵值的清單。
`int64ArrayValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#Int64Array`)`` Int64 類型特徵值的清單。
`stringArrayValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StringArray`)`` 字串類型特徵值的清單。
`bytesValue` `string (https://developers.google.com/discovery/v1/type-format format)` Bytes 特徵值。

Base64 編碼的字串。
`structValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StructValue`)`` Struct 類型的特徵值。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#Metadata`) }, // value "boolValue": boolean, "doubleValue": number, "int64Value": string, "stringValue": string, "boolArrayValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#BoolArray`) }, "doubleArrayValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#DoubleArray`) }, "int64ArrayValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#Int64Array`) }, "stringArrayValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StringArray`) }, "bytesValue": string, "structValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StructValue`) } // Union type } ``` |

## BoolArray

布林值的清單。
欄位 `values[]` `boolean` 布林值的清單。

| JSON 表示法 |
|---|
| ``` { "values": [ boolean ] } ``` |

## DoubleArray

Double 值的清單。
欄位 `values[]` `number` Double 值的清單。

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

## Int64Array

Int64 值的清單。
欄位 `values[]` `string (https://developers.google.com/discovery/v1/type-format format)` Int64 值的清單。

| JSON 表示法 |
|---|
| ``` { "values": [ string ] } ``` |

## StringArray

字串值的清單。
欄位 `values[]` `string` 字串值的清單。

| JSON 表示法 |
|---|
| ``` { "values": [ string ] } ``` |

## StructValue

Struct（或 object）類型的特徵值。
欄位 `values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StructFieldValue`)`` 欄位值的清單。

| JSON 表示法 |
|---|
| ``` { "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue#StructFieldValue`) } ] } ``` |

## StructFieldValue

Struct（或 object）類型特徵值的一個欄位。
欄位 `name` `string` struct 特徵中欄位的名稱。
`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 此欄位的值。

| JSON 表示法 |
|---|
| ``` { "name": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) } } ``` |

## Metadata

特徵值的 metadata。
欄位 `generateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 特徵產生的時間戳記。一般由使用者在特徵擷取時提供。如果未提供，feature store 會在資料擷取至 feature store 時使用系統時間戳記。

舊版 feature Store：若為串流擷取，時間以天為單位對齊，不得早於五年前（1825 天），也不得晚於未來一年（366 天）。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "generateTime": string } ``` |