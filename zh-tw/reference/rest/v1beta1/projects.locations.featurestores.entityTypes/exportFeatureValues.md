---
title: "方法：projects.locations.featurestores.entityTypes.exportFeatureValues"
original_title: "Method: projects.locations.featurestores.entityTypes.exportFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/exportFeatureValues"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.exportFeatureValues

匯出目標 EntityType 所有實體的特徵值。

### 端點

post `https://{service-endpoint}/v1beta1/{entityType}:exportFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType` `string` 必填。要匯出特徵值的 EntityType 的資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `destination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValueDestination`)`` 必填。指定目的地位置與格式。
`featureSelector` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`)`` 必填。選取要匯出其值的 Feature。
`settings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DestinationFeatureSetting`)`` 每項特徵的匯出設定。
`mode` `Union type` 必填。匯出 Feature 值的模式。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`snapshotExport` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/exportFeatureValues#SnapshotExport`)`` 匯出 EntityType 所有實體在某個時間範圍內的最新特徵值。
`fullExport` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/exportFeatureValues#FullExport`)`` 匯出 EntityType 所有實體在某個時間範圍內的所有歷史值
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `entityType` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.exportFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## SnapshotExport

描述匯出 EntityType 所有實體在 \[startTime, snapshotTime\] 之間的最新特徵值。
欄位 `snapshotTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 匯出截至此時間戳記的特徵值。如果未設定，則擷取截至目前的值。如果提供 timestamp，其精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 排除特徵產生時間戳記早於此時間戳記的特徵值。如果未設定，則擷取保留在 feature Store 中的最舊值。如果提供 timestamp，其精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "snapshotTime": string, "startTime": string } ``` |

## FullExport

描述匯出 EntityType 所有實體在 \[startTime, endTime\] 之間的所有歷史特徵值。
欄位 `startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 排除特徵產生時間戳記早於此時間戳記的特徵值。如果未設定，則擷取保留在 feature Store 中的最舊值。如果提供 timestamp，其精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 匯出截至此時間戳記的特徵值。如果未設定，則擷取截至目前的值。如果提供 timestamp，其精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "startTime": string, "endTime": string } ``` |
