---
title: "方法：projects.locations.migratableResources.search"
original_title: "Method: projects.locations.migratableResources.search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.migratableResources.search

搜尋 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 中所有可移轉至 Agent Platform 指定 Location 的資源。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/migratableResources:search`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中搜尋可移轉資源的 Location。這是資源可移轉前往的 Agent Platform Location，而非資源的原始 Location。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `pageSize` `integer` 標準頁面大小。預設值與最大值為 100。
`pageToken` `string` 標準頁面 token。
`filter` `string` 搜尋的篩選器。您可以使用下列類型的篩選器：

- 資源類型篩選器。下列字串會篩選特定類型的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MigratableResource`：
  - `mlEngineModelVersion:*`
  - `automlModel:*`
  - `automlDataset:*`
  - `dataLabelingDataset:*`
- 「是否已移轉」篩選器。下列字串會篩選已移轉或尚未移轉的資源：
  - `lastMigrateTime:*` 會篩選已移轉的資源。
  - `NOT lastMigrateTime:*` 會篩選尚未移轉的資源。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#google.cloud.aiplatform.v1beta1.MigrationService.SearchMigratableResources` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `migratableResources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MigratableResource`)`` 所有可移轉至請求中指定 Location 的可移轉資源。
`nextPageToken` `string` 標準下一頁 token。即使仍有後續頁面，migratableResources 在 SearchMigratableResourcesRequest 中也可能未填滿 pageSize。

| JSON 表示法 |
|---|
| ``` { "migratableResources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MigratableResource`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.migratableResources.search`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## MigratableResource

代表一個存在於 automl.googleapis.com、datalabeling.googleapis.com 或 ml.googleapis.com 的資源。
欄位 `lastMigrateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。上次針對此 MigratableResource 的移轉嘗試開始的時間。若此 MigratableResource 上沒有移轉嘗試，則不會設定。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`lastUpdateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 MigratableResource 上次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`resource` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `mlEngineModelVersion` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MlEngineModelVersion`)`` 僅供輸出。代表 ml.googleapis.com 中的一個版本。
`automlModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#AutomlModel`)`` 僅供輸出。代表 automl.googleapis.com 中的一個 Model。
`automlDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#AutomlDataset`)`` 僅供輸出。代表 automl.googleapis.com 中的一個 Dataset。
`dataLabelingDataset
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#DataLabelingDataset`)``

> [!WARNING]
> This item is deprecated!

僅供輸出。已淘汰：資料標註 Dataset 的移轉已不再支援。代表 datalabeling.googleapis.com 中的一個 Dataset。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "lastMigrateTime": string, "lastUpdateTime": string, // resource "mlEngineModelVersion": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#MlEngineModelVersion`) }, "automlModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#AutomlModel`) }, "automlDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#AutomlDataset`) }, "dataLabelingDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#DataLabelingDataset`) } // Union type } ``` |

## MlEngineModelVersion

代表 ml.googleapis.com 中的一個模型版本。
欄位 `endpoint` `string` 此模型版本目前所在的 ml.googleapis.com 端點。範例值：

- ml.googleapis.com
- us-centrall-ml.googleapis.com
- europe-west4-ml.googleapis.com
- asia-east1-ml.googleapis.com
`version` `string` ML Engine 模型版本的完整資源名稱。格式：`projects/{project}/models/{model}/versions/{version}`。

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "version": string } ``` |

## AutomlModel

代表 automl.googleapis.com 中的一個 Model。
欄位 `model` `string` AutoML Model 的完整資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`。
`modelDisplayName` `string` Model 在 automl.googleapis.com 中的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "model": string, "modelDisplayName": string } ``` |

## AutomlDataset

代表 automl.googleapis.com 中的一個 Dataset。
欄位 `dataset` `string` AutoML Dataset 的完整資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`。
`datasetDisplayName` `string` Dataset 在 automl.googleapis.com 中的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "dataset": string, "datasetDisplayName": string } ``` |

## DataLabelingDataset

代表 datalabeling.googleapis.com 中的一個 Dataset。
欄位 `dataset` `string` 資料標註 Dataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}`。
`datasetDisplayName` `string` Dataset 在 datalabeling.googleapis.com 中的顯示名稱。
`dataLabelingAnnotatedDatasets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#DataLabelingAnnotatedDataset`)`` 屬於該資料標註 Dataset 的 datalabeling.googleapis.com 中的可移轉 AnnotatedDataset。

| JSON 表示法 |
|---|
| ``` { "dataset": string, "datasetDisplayName": string, "dataLabelingAnnotatedDatasets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/search#DataLabelingAnnotatedDataset`) } ] } ``` |

## DataLabelingAnnotatedDataset

代表 datalabeling.googleapis.com 中的一個 AnnotatedDataset。
欄位 `annotatedDataset` `string` 資料標註 AnnotatedDataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}/annotatedDatasets/{annotatedDataset}`。
`annotatedDatasetDisplayName` `string` AnnotatedDataset 在 datalabeling.googleapis.com 中的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "annotatedDataset": string, "annotatedDatasetDisplayName": string } ``` |
