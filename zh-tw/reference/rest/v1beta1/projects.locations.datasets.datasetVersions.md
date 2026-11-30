---
title: "REST 資源：projects.locations.datasets.datasetVersions"
original_title: "REST Resource: projects.locations.datasets.datasetVersions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions"
lastmod: "2026-06-09T17:57:07+00:00"
---

# REST 資源：projects.locations.datasets.datasetVersions

## 資源：DatasetVersion

描述資料集版本。
欄位 `name` `string` 僅供輸出。識別碼。DatasetVersion 的資源名稱。格式： `projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{datasetVersion}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。這個 DatasetVersion 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`.
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。這個 DatasetVersion 上次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`.
`etag` `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，就會進行盲目的「overwrite」更新。
`bigQueryDatasetName` `string` 僅供輸出。相關聯的 BigQuery 資料集名稱。
`displayName` `string` DatasetVersion 的使用者定義名稱。名稱最多可為 128 個字元，且可由任何 UTF-8 字元組成。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。僅供輸出。關於 DatasetVersion 的額外資訊。
`modelReference` `string` 僅供輸出。資料集版本上次使用的公開基礎模型的參照。僅針對提示資料集版本設定。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "bigQueryDatasetName": string, "displayName": string, "metadata": value, "modelReference": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/create` | 從資料集建立一個版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/delete` | 刪除資料集版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/get` | 取得資料集版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/list` | 列出資料集中的 DatasetVersion。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/patch` | 更新 DatasetVersion。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/restore` | 還原資料集版本。 |