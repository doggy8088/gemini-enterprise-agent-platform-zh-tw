---
title: "TimeSeriesDataPoint"
original_title: "TimeSeriesDataPoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint"
lastmod: "2026-09-01T18:06:28+00:00"
---

TensorboardTimeSeries 的一個資料點。
欄位 `wallTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 此資料點由終端使用者產生時的 wall clock 時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為標準，並使用 0、3、6 或 9 位小數位數。「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`step` `string (https://developers.google.com/discovery/v1/type-format format)` 此資料點在執行中的步驟索引。
`value` `Union type` 此時間序列資料點的值。以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位：`scalar` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#Scalar`)`` 純量值。
`tensor` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#TensorboardTensor`)`` 張量值。
`blobs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#TensorboardBlobSequence`)`` Blob 序列值。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "wallTime": string, "step": string, // value "scalar": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#Scalar`) }, "tensor": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#TensorboardTensor`) }, "blobs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#TensorboardBlobSequence`) } // Union type } ``` |

## Scalar

可在純量指標圖表上檢視的一個點。
欄位 `value` `number` 此步驟／時間戳記下該點的值。

| JSON 表示法 |
|---|
| ``` { "value": number } ``` |

## TensorboardTensor

可在張量指標圖表上檢視的一個點。
欄位 `value` `string (https://developers.google.com/discovery/v1/type-format format)` 必要。以下內容的序列化形式：<https://github.com/tensorflow/tensorflow/blob/master/tensorflow/core/framework/tensor.proto>

Base64 編碼的字串。
`versionNumber` `integer` 選填。用於序列化 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint#TensorboardTensor.FIELDS.value` 的 TensorProto 版本編號。

| JSON 表示法 |
|---|
| ``` { "value": string, "versionNumber": integer } ``` |

## TensorboardBlobSequence

可在 Blob 指標圖表上檢視的一個點，但主要只是為了因應重複欄位無法直接用於 `oneof` 欄位而設的包裝訊息。
欄位 `values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TensorboardBlob`)`` 序列中包含的 Blob 清單。

| JSON 表示法 |
|---|
| ``` { "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TensorboardBlob`) } ] } ``` |
