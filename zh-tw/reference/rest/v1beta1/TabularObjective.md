---
title: "TabularObjective"
original_title: "TabularObjective"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective"
lastmod: "2026-09-01T18:06:28+00:00"
---

表格監控目標。
欄位 `featureDriftSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#DataDriftSpec`)`` 輸入特徵分佈漂移監控規格。
`predictionOutputDriftSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#DataDriftSpec`)`` 預測輸出分佈漂移監控規格。
`featureAttributionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#FeatureAttributionSpec`)`` 特徵歸因監控規格。

| JSON 表示法 |
|---|
| ``` { "featureDriftSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#DataDriftSpec`) }, "predictionOutputDriftSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#DataDriftSpec`) }, "featureAttributionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#FeatureAttributionSpec`) } } ``` |

## DataDriftSpec

資料漂移監控規格。資料漂移衡量目前資料集與基準資料集之間的分佈距離。典型的使用案例是偵測近期正式環境服務資料集與訓練資料集之間的資料漂移，或是將近期正式環境資料集與先前某個時期的資料集進行比較。
欄位 `features[]` `string` 有意監控的特徵名稱／預測輸出名稱。這些應為監控結構描述中指定的輸入特徵名稱或預測輸出名稱的子集。如果未指定此欄位，將使用監控結構描述中所列的所有特徵／預測輸出。
`categoricalMetricType` `string` 支援的指標類型：\* l_infinity \* jensen_shannon_divergence
`numericMetricType` `string` 支援的指標類型：\* jensen_shannon_divergence
`defaultCategoricalAlertCondition` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`)`` 所有類別特徵的預設警示條件。
`defaultNumericAlertCondition` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`)`` 所有數值特徵的預設警示條件。
`featureAlertConditions` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`))`` 每個特徵的警示條件將覆寫預設警示條件。

| JSON 表示法 |
|---|
| ``` { "features": [ string ], "categoricalMetricType": string, "numericMetricType": string, "defaultCategoricalAlertCondition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) }, "defaultNumericAlertCondition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) }, "featureAlertConditions": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) }, ... } } ``` |

## ModelMonitoringAlertCondition

監控警示觸發條件。
欄位 `condition` `Union type` 警示觸發條件。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`threshold` `number` 將統計值與臨界值進行比較的條件。若值高於臨界值，就會觸發警示。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // condition "threshold": number // Union type } ``` |

## FeatureAttributionSpec

特徵歸因監控規格。
欄位 `features[]` `string` 有意監控的特徵名稱。這些應為監控結構描述中指定的輸入特徵名稱的子集。如果未指定此欄位，將使用監控結構描述中所列的所有特徵。
`defaultAlertCondition` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`)`` 所有特徵的預設警示條件。
`featureAlertConditions` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`))`` 每個特徵的警示條件將覆寫預設警示條件。
`batchExplanationDedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources`)`` 模型監控在批次解釋期間為非 AutoML 模型所使用的資源設定。若未設定，預設會使用 `n1-standard-2` 機器類型。

| JSON 表示法 |
|---|
| ``` { "features": [ string ], "defaultAlertCondition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) }, "featureAlertConditions": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective#ModelMonitoringAlertCondition`) }, ... }, "batchExplanationDedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources`) } } ``` |