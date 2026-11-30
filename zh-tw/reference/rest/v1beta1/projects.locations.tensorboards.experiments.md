---
title: "REST 資源：projects.locations.tensorboards.experiments"
original_title: "REST Resource: projects.locations.tensorboards.experiments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments"
lastmod: "2026-06-09T17:56:54+00:00"
---

# REST 資源：projects.locations.tensorboards.experiments

## 資源：TensorboardExperiment

TensorboardExperiment 是一組 TensorboardRun，通常是某次訓練作業在 Tensorboard 中執行的結果。
欄位 `name` `string` 僅供輸出。TensorboardExperiment 的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}`
`displayName` `string` 這個 TensorboardExperiment 的使用者提供名稱。
`description` `string` 這個 TensorboardExperiment 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardExperiment 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardExperiment 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 用於整理 TensorboardExperiment 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。與一個 Dataset 相關聯的使用者標籤不得超過 64 個（系統標籤除外）。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 `aiplatform.googleapis.com/` 為前置字元，且不可變更。每個 Dataset 都有下列系統標籤：

- `aiplatform.googleapis.com/dataset_metadata_schema`：僅供輸出。其值為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset.FIELDS.metadata_schema_uri` 的標題。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。
`source` `string` 不可變更。TensorboardExperiment 的來源。例如：自訂訓練作業。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string, "source": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/batchCreate` | 批次建立屬於 TensorboardExperiment 的 TensorboardTimeSeries。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/create` | 建立 TensorboardExperiment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/delete` | 刪除 TensorboardExperiment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/get` | 取得 TensorboardExperiment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/list` | 列出 Location 中的 TensorboardExperiment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/patch` | 更新 TensorboardExperiment。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments/write` | 在多個 TensorboardRun 中寫入多個 TensorboardTimeSeries 的時間序列資料點。 |