---
title: "REST 資源：projects.locations.models.evaluations.slices"
original_title: "REST Resource: projects.locations.models.evaluations.slices"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices"
lastmod: "2026-06-09T17:57:29+00:00"
---

# REST 資源：projects.locations.models.evaluations.slices

## 資源：ModelEvaluationSlice

透過比較 Model 在一部分測試資料上的預測與 ground truth 標註所計算出的一組指標。
欄位 `name` `string` 僅供輸出。ModelEvaluationSlice 的資源名稱。
`slice` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#Slice`)`` 僅供輸出。用於評估 Model 的測試資料切分。
`metricsSchemaUri` `string` 僅供輸出。指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明此 ModelEvaluationSlice 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#ModelEvaluationSlice.FIELDS.metrics`。結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。
`metrics` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。Model 的切分評估指標。指標的結構描述儲存於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#ModelEvaluationSlice.FIELDS.metrics_schema_uri`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelEvaluationSlice 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`modelExplanation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation`)`` 僅供輸出。此 ModelEvaluation 所使用資料上，Model 預測輸出的彙總解釋指標。僅在 Model 接受附解釋的評估時才會填入此欄位，且僅適用於表格 Model。

| JSON 表示法 |
|---|
| ``` { "name": string, "slice": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#Slice`) }, "metricsSchemaUri": string, "metrics": value, "createTime": string, "modelExplanation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation`) } } ``` |

## Slice

切分的定義。
欄位 `dimension` `string` 僅供輸出。切分的維度。眾所周知的維度如下：\* `annotationSpec`：此切分針對具備 ground truth 或預測，且其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.annotationSpecs#AnnotationSpec.FIELDS.display_name` 等於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices#Slice.FIELDS.value` 的測試資料。\* `slice`：此切分為由其 SliceSpec 定義的使用者自訂切分。
`value` `string` 僅供輸出。此切分中維度的值。
`sliceSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec`)`` 僅供輸出。資料切分方式的規格。

| JSON 表示法 |
|---|
| ``` { "dimension": string, "value": string, "sliceSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SliceSpec`) } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport` | 匯入外部產生的 EvaluatedAnnotations 清單。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/get` | 取得 ModelEvaluationSlice。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list` | 列出 ModelEvaluation 中的 ModelEvaluationSlices。 |
