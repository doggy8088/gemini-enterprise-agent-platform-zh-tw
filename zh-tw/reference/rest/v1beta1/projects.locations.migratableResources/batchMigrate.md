---
title: "方法：projects.locations.migratableResources.batchMigrate"
original_title: "Method: projects.locations.migratableResources.batchMigrate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.migratableResources.batchMigrate

將資源從 ml.googleapis.com、automl.googleapis.com 和 datalabeling.googleapis.com 批次移轉至 Agent Platform。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/migratableResources:batchMigrate`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。移轉資源將位於其中的 Location。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `migrateResourceRequests[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateResourceRequest`)`` 必填。指定要移轉資源的請求訊息。這些資源必須與目的地處於相同的 Location。一次批次最多可移轉 50 個資源。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.migratableResources.migrate`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## MigrateResourceRequest

將一個資源從 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 移轉至 Agent Platform 的設定。
欄位 `request` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `migrateMlEngineModelVersionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateMlEngineModelVersionConfig`)`` 將 ml.googleapis.com 中的版本移轉至 Agent Platform 的 Model 的設定。
`migrateAutomlModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateAutomlModelConfig`)`` 將 automl.googleapis.com 中的 Model 移轉至 Agent Platform 的 Model 的設定。
`migrateAutomlDatasetConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateAutomlDatasetConfig`)`` 將 automl.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。
`migrateDataLabelingDatasetConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateDataLabelingDatasetConfig`)``

> [!WARNING]
> This item is deprecated!

已淘汰：資料標註服務已關閉。將 datalabeling.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // request "migrateMlEngineModelVersionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateMlEngineModelVersionConfig`) }, "migrateAutomlModelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateAutomlModelConfig`) }, "migrateAutomlDatasetConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateAutomlDatasetConfig`) }, "migrateDataLabelingDatasetConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateDataLabelingDatasetConfig`) } // Union type } ``` |

## MigrateMlEngineModelVersionConfig

將 ml.googleapis.com 中的版本移轉至 Agent Platform 的 Model 的設定。
欄位 `endpoint` `string` 必填。此模型版本應移轉來源的 ml.googleapis.com 端點。範例值：

- ml.googleapis.com

- us-centrall-ml.googleapis.com

- europe-west4-ml.googleapis.com

- asia-east1-ml.googleapis.com

`modelVersion` `string` 必填。ML Engine 模型版本的完整資源名稱。格式：`projects/{project}/models/{model}/versions/{version}`。
`modelDisplayName` `string` 必填。模型在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "modelVersion": string, "modelDisplayName": string } ``` |

## MigrateAutomlModelConfig

將 automl.googleapis.com 中的 Model 移轉至 Agent Platform 的 Model 的設定。
欄位 `model` `string` 必填。AutoML Model 的完整資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`。
`modelDisplayName` `string` 選填。模型在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。

| JSON 表示法 |
|---|
| ``` { "model": string, "modelDisplayName": string } ``` |

## MigrateAutomlDatasetConfig

將 automl.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。
欄位 `dataset` `string` 必填。AutoML Dataset 的完整資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`。
`datasetDisplayName` `string` 必填。Dataset 在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。

| JSON 表示法 |
|---|
| ``` { "dataset": string, "datasetDisplayName": string } ``` |

## MigrateDataLabelingDatasetConfig

將 datalabeling.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。
欄位 `dataset` `string` 必填。資料標註 Dataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}`。
`datasetDisplayName` `string` 選填。Dataset 在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。
`migrateDataLabelingAnnotatedDatasetConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateDataLabelingAnnotatedDatasetConfig`)`` 選填。將 datalabeling.googleapis.com 中的 AnnotatedDataset 移轉至 Agent Platform 的 SavedQuery 的設定。指定的 AnnotatedDatasets 必須屬於該資料標註 Dataset。

| JSON 表示法 |
|---|
| ``` { "dataset": string, "datasetDisplayName": string, "migrateDataLabelingAnnotatedDatasetConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.migratableResources/batchMigrate#MigrateDataLabelingAnnotatedDatasetConfig`) } ] } ``` |

## MigrateDataLabelingAnnotatedDatasetConfig

將 datalabeling.googleapis.com 中的 AnnotatedDataset 移轉至 Agent Platform 的 SavedQuery 的設定。
欄位 `annotatedDataset` `string` 必填。資料標註 AnnotatedDataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}/annotatedDatasets/{annotatedDataset}`。

| JSON 表示法 |
|---|
| ``` { "annotatedDataset": string } ``` |
