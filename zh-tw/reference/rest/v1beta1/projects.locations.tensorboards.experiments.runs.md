---
title: "REST 資源：projects.locations.tensorboards.experiments.runs"
original_title: "REST Resource: projects.locations.tensorboards.experiments.runs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.tensorboards.experiments.runs

## 資源：TensorboardRun

TensorboardRun 對應至使用一組給定超參數值、模型定義、資料集等的訓練作業的特定執行
欄位 `name` `string` 僅供輸出。TensorboardRun 的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`
`displayName` `string` 必填。這個 TensorboardRun 的使用者提供名稱。此值在屬於同一個父項 TensorboardExperiment 的所有 TensorboardRun 中必須是唯一的。
`description` `string` 這個 TensorboardRun 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardRun 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 TensorboardRun 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 用於整理 TensorboardRun 的使用者定義中繼資料標籤。

此欄位將用於在 Tensorboard UI 中篩選及視覺化 Run。例如，Agent Platform 訓練作業可以為該作業內建立的所有 Run 設定標籤 aiplatform.googleapis.com/trainingJobId=xxxxx。終端使用者可以為 Jupyter 筆記本中產生的所有 Run 設定標籤 experimentId=xxxxx。這些 Run 可以依標籤值分組，並在 Tensorboard UI 中一起視覺化。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。與一個 TensorboardRun 相關聯的使用者標籤不得超過 64 個（系統標籤除外）。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以「aiplatform.googleapis.com/」為前置字元，且不可變更。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/batchCreate` | 批次建立 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/create` | 建立 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/delete` | 刪除 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/get` | 取得 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/list` | 列出 Location 中的 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/patch` | 更新 TensorboardRun。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/write` | 將時間序列資料點寫入 TensorboardRun 下的多個 TensorboardTimeSeries。 |