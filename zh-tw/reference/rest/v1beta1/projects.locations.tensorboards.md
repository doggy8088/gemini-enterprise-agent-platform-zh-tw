---
title: "REST 資源：projects.locations.tensorboards"
original_title: "REST Resource: projects.locations.tensorboards"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards"
lastmod: "2026-06-09T17:56:22+00:00"
---

# REST 資源：projects.locations.tensorboards

## 資源：Tensorboard

Tensorboard 是一種實體資料庫，用來儲存使用者的訓練指標。每個 Google Cloud 專案的每個區域都會提供一個預設 Tensorboard。如有需要，使用者也可以在專案中建立額外的 Tensorboard。
欄位 `name` `string` 僅供輸出。Tensorboard 的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`
`displayName` `string` 必填。這個 Tensorboard 的使用者提供名稱。
`description` `string` 這個 Tensorboard 的說明。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` Tensorboard 的客戶自管加密金鑰規格。如果已設定，此 Tensorboard 及其所有子資源都會由此金鑰保護。
`blobStoragePathPrefix` `string` 僅供輸出。用來儲存 Blob 資料的消費者專案 Cloud Storage 路徑前置字元，可以是值區或目錄。結尾不含「/」。
`runCount` `integer` 僅供輸出。此 Tensorboard 中儲存的執行次數。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Tensorboard 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Tensorboard 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 用於整理 Tensorboard 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。與一個 Tensorboard 相關聯的使用者標籤不得超過 64 個（系統標籤除外）。

如需標籤的更多資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以「aiplatform.googleapis.com/」為前置字元，且不可變更。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。
`isDefault` `boolean` 用於指出 TensorBoard 執行個體是否為預設執行個體。每個專案 \& 區域最多只能有一個預設 TensorBoard 執行個體。建立預設 TensorBoard 執行個體，以及將現有 TensorBoard 執行個體更新為預設執行個體時，會將所有其他 TensorBoard 執行個體（如有）標示為非預設。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "blobStoragePathPrefix": string, "runCount": integer, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "etag": string, "isDefault": boolean, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/batchRead` | 讀取多個 TensorboardTimeSeries 的資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/create` | 建立 Tensorboard。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/delete` | 刪除 Tensorboard。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/get` | 取得 Tensorboard。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list` | 列出 Location 中的 Tensorboard。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/patch` | 更新 Tensorboard。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readSize` | 傳回指定 TensorBoard 執行個體的儲存空間大小。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage` | 傳回指定 TensorBoard 執行個體的每月活躍使用者清單。 |