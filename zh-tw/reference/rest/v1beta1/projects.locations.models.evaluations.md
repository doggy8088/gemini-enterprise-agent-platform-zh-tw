---
title: "REST 資源：projects.locations.models.evaluations"
original_title: "REST Resource: projects.locations.models.evaluations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations"
lastmod: "2026-06-09T17:56:36+00:00"
---

# REST 資源：projects.locations.models.evaluations

## 資源：ModelEvaluation

透過比較 Model 在所有測試資料上的預測與測試資料的標註所計算出的一組指標。
欄位 `name` `string` 僅供輸出。ModelEvaluation 的資源名稱。
`displayName` `string` ModelEvaluation 的顯示名稱。
`metricsSchemaUri` `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明此 ModelEvaluation 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluation.FIELDS.metrics`。結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。
`metrics` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` Model 的評估指標。指標的結構描述儲存於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluation.FIELDS.metrics_schema_uri`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelEvaluation 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`sliceDimensions[]` `string` ModelEvaluationSlices 的所有可能 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#Slice.FIELDS.dimension`。這些維度可用作 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list#google.cloud.aiplatform.v1beta1.ModelService.ListModelEvaluationSlices` 請求的篩選條件，形式為 `slice.dimension = <dimension>`。
`modelExplanation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation`)`` 此 ModelEvaluation 所使用資料上，Model 預測輸出的彙總解釋指標。僅在 Model 接受附解釋的評估時才會填入此欄位，且僅適用於 AutoML 表格 Model。
`explanationSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluationExplanationSpec`)`` 描述用於解釋受評估資料上預測值的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec` 值。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` ModelEvaluation 的中繼資料。對於從 Managed Pipeline 上傳的 ModelEvaluation，metadata 包含結構化值，其鍵為 "pipelineJobId"、"evaluation_dataset_type"、"evaluation_dataset_path"、"row_based_metrics_path"。
`biasConfigs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#BiasConfig`)`` 指定偏差偵測的設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "metricsSchemaUri": string, "metrics": value, "createTime": string, "sliceDimensions": [ string ], "modelExplanation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation`) }, "explanationSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#ModelEvaluationExplanationSpec`) } ], "metadata": value, "biasConfigs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations#BiasConfig`) } } ``` |

## ModelEvaluationExplanationSpec

欄位 `explanationType` `string` 解釋類型。

對於 AutoML 影像分類模型，可能的值如下：

- `image-integrated-gradients`
- `image-xrai`
`explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`)`` 解釋規格詳細資料。

| JSON 表示法 |
|---|
| ``` { "explanationType": string, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`) } } ``` |

## BiasConfig

偏差偵測的設定。
欄位 `biasSlices` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec`)`` 指定應如何為偏差切分資料。其中包含一份切分清單，最多兩個切分。資料的第一個切分將為 slice_a。清單中的第二個切分（slice_b）將與第一個切分比較。若僅提供單一切分，則 slice_a 將與 "not slice_a" 比較。以下是資料集中特徵 "education" 的值為 "low"、"medium"、"high" 的範例：

範例 1：

    biasSlices = [{'education': 'low'}]

提供單一切分。在此情況下，slice_a 是 "education" 等於 "low" 的資料集合，slice_b 是 "education" 等於 "medium" 或 "high" 的資料集合。

範例 2：

    biasSlices = [{'education': 'low'},
                   {'education': 'high'}]

提供兩個切分。在此情況下，slice_a 是 "education" 等於 "low" 的資料集合，slice_b 是 "education" 等於 "high" 的資料集合。
`labels[]` `string` 目標欄位上的正向標籤選取。

| JSON 表示法 |
|---|
| ``` { "biasSlices": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec`) }, "labels": [ string ] } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations/get` | 取得 ModelEvaluation。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations/import` | 匯入外部產生的 ModelEvaluation。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations/list` | 列出 Model 中的 ModelEvaluations。 |
