---
title: "方法：projects.locations.datasets.assess"
original_title: "Method: projects.locations.datasets.assess"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**：projects.locations.datasets.assess

依據指定的使用案例，評估資料集的狀態或有效性。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:assess`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。Dataset 資源的名稱。僅用於多模態資料集。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `geminiRequestReadConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig`)`` 選填。資料集的 Gemini 請求讀取設定。
`assessment_config` `Union type` 評估類型。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`tuningValidationAssessmentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#TuningValidationAssessmentConfig`)`` 選填。微調驗證評估的設定。
`tuningResourceUsageAssessmentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#TuningResourceUsageAssessmentConfig`)`` 選填。微調資源用量評估的設定。
`batchPredictionValidationAssessmentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#BatchPredictionValidationAssessmentConfig`)`` 選填。批次預測驗證評估的設定。
`batchPredictionResourceUsageAssessmentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#BatchPredictionResourceUsageAssessmentConfig`)`` 選填。批次預測資源用量評估的設定。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

## TuningValidationAssessmentConfig

微調驗證評估的設定。
欄位 `modelName` `string` 必填。用於微調的模型名稱。
`datasetUsage` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#DatasetUsage`)`` 必填。資料集的用途（例如訓練／驗證）。

| JSON 表示法 |
|---|
| ``` { "modelName": string, "datasetUsage": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess#DatasetUsage`) } ``` |

## DatasetUsage

資料集的用途（例如訓練／驗證）。

| 列舉 ||
|---|---|
| `DATASET_USAGE_UNSPECIFIED` | 預設值。此值未使用。 |
| `SFT_TRAINING` | 監督式微調訓練資料集。 |
| `SFT_VALIDATION` | 監督式微調驗證資料集。 |

## TuningResourceUsageAssessmentConfig

微調資源用量評估的設定。
欄位 `modelName` `string` 必填。用於微調的模型名稱。

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## BatchPredictionValidationAssessmentConfig

批次預測驗證評估的設定。
欄位 `modelName` `string` 必填。用於批次預測的模型名稱。

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## BatchPredictionResourceUsageAssessmentConfig

批次預測資源用量評估的設定。
欄位 `modelName` `string` 必填。用於批次預測的模型名稱。

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |
