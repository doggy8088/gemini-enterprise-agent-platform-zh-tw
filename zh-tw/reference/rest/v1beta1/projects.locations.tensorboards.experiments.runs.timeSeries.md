---
title: "REST 資源：projects.locations.tensorboards.experiments.runs.timeSeries"
original_title: "REST Resource: projects.locations.tensorboards.experiments.runs.timeSeries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries"
lastmod: "2026-06-09T17:56:26+00:00"
---

# REST 資源：projects.locations.tensorboards.experiments.runs.timeSeries

## 資源：TensorboardTimeSeries

TensorboardTimeSeries 會對應至訓練執行中產生的 times series
欄位 `name` `string` 僅供輸出。TensorboardTimeSeries 的名稱。
`displayName` `string` 必填。使用者提供的此 TensorboardTimeSeries 名稱。此值在屬於相同 TensorboardRun 資源（父項資源）的所有 TensorboardTimeSeries 資源中應為唯一。
`description` `string` 此 TensorboardTimeSeries 的說明。
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`)`` 必填。不可變更。TensorboardTimeSeries 值的類型。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardTimeSeries 建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardTimeSeries 上次更新的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 用於執行一致的 read-modify-write 更新。如果未設定，則會執行盲目的 "overwrite" 更新。
`pluginName` `string` 不可變更。此時間序列所屬外掛程式的名稱。例如 Scalar、Tensor、blob
`pluginData` `string (https://developers.google.com/discovery/v1/type-format format)` 目前外掛程式的資料，大小上限為 65KB。

Base64 編碼的字串。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#Metadata`)`` 僅供輸出。此 TensorboardTimeSeries 的 Scalar、Tensor 或 blob 中繼資料。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`), "createTime": string, "updateTime": string, "etag": string, "pluginName": string, "pluginData": string, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#Metadata`) } } ``` |

## ValueType

表示 TensorboardTimeSeries 值類型的列舉。

| 列舉 ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | 值類型未指定。 |
| `SCALAR` | 用於 TensorboardTimeSeries 為純量清單的情況。例如模型在各個週期／時間的準確率。 |
| `TENSOR` | 用於 TensorboardTimeSeries 為張量清單的情況。例如模型中某層權重在各個週期／時間的直方圖。 |
| `BLOB_SEQUENCE` | 用於 TensorboardTimeSeries 為 blob 序列清單的情況。例如各個週期／時間帶有標籤的樣本圖片集合。 |

## Metadata

描述 TensorboardTimeSeries 的中繼資料。
欄位 `maxStep` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。TensorboardTimeSeries 內所有資料點的最大步驟索引。
`maxWallTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TensorboardTimeSeries 內所有資料點的最大 wall clock 時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`maxBlobSequenceLength` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此時間序列中所有資料點的最大 blob 序列長度（blob 數量），前提是其 ValueType 為 BLOB_SEQUENCE。

| JSON 表示法 |
|---|
| ``` { "maxStep": string, "maxWallTime": string, "maxBlobSequenceLength": string } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/create` | 建立 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/delete` | 刪除 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries` | 匯出 TensorboardTimeSeries 的資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/get` | 取得 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list` | 列出某個位置中的 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/patch` | 更新 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/read` | 讀取 TensorboardTimeSeries 的資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/readBlobData` | 取得 TensorboardBlob 的位元組。 |