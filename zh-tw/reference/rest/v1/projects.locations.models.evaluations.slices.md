---
title: "資源：ModelEvaluationSlice"
original_title: "Resource: ModelEvaluationSlice"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：ModelEvaluationSlice

透過比較 Model 在一部分測試資料上的預測與 ground truth 標註所計算出的一組指標。
欄位 `name` `string` 僅供輸出。ModelEvaluationSlice 的資源名稱。
`slice` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Slice`)`` 僅供輸出。用於評估 Model 的測試資料切分。
`metricsSchemaUri` `string` 僅供輸出。指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明此 ModelEvaluationSlice 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#ModelEvaluationSlice.FIELDS.metrics`。結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。
`metrics` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。Model 的切分評估指標。指標的結構描述儲存於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#ModelEvaluationSlice.FIELDS.metrics_schema_uri`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelEvaluationSlice 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`modelExplanation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelExplanation`)`` 僅供輸出。此 ModelEvaluation 所使用資料上，Model 預測輸出的彙總解釋指標。僅在 Model 接受附解釋的評估時才會填入此欄位，且僅適用於表格 Model。

| JSON 表示法 |
|---|
| ``` { "name": string, "slice": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Slice`) }, "metricsSchemaUri": string, "metrics": value, "createTime": string, "modelExplanation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelExplanation`) } } ``` |

## Slice

切分的定義。
欄位 `dimension` `string` 僅供輸出。切分的維度。眾所周知的維度如下：\* `annotationSpec`：此切分針對具備 ground truth 或預測，且其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.annotationSpecs#AnnotationSpec.FIELDS.display_name` 等於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Slice.FIELDS.value` 的測試資料。\* `slice`：此切分為由其 SliceSpec 定義的使用者自訂切分。
`value` `string` 僅供輸出。此切分中維度的值。
`sliceSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#SliceSpec`)`` 僅供輸出。資料切分方式的規格。

| JSON 表示法 |
|---|
| ``` { "dimension": string, "value": string, "sliceSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#SliceSpec`) } } ``` |

## SliceSpec

資料切分方式的規格。
欄位 `configs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#SliceConfig`))`` 此 SliceSpec 的對應設定。鍵為特徵的名稱。根據預設，鍵會以 "instance" 作為字典前綴，適用於 Vertex 批次預測輸出格式。

| JSON 表示法 |
|---|
| ``` { "configs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#SliceConfig`) }, ... } } ``` |

## SliceConfig

包含此 SliceSpec 設定的規格訊息。當 `kind` 選為 `value` 及／或 `range` 時，僅會計算單一切分。當 `allValues` 存在時，會針對 `config` 中對應鍵的每個可能標籤／值，分別計算一個切分。範例如下，資料集中特徵 zip_code 的值為 12345、23334、88888，特徵 country 的值為 "US"、"Canada"、"Mexico"：

範例 1：

    {
      "zip_code": { "value": { "floatValue": 12345.0 } }
    }

針對資料集中任何 zip_code 為 12345 的資料，計算單一切分。

範例 2：

    {
      "zip_code": { "range": { "low": 12345, "high": 20000 } }
    }

包含 zip_code 介於 12345 與 20000 之間的資料的單一切分。在此範例中，zip_code 為 12345 的資料將位於此切分中。

範例 3：

    {
      "zip_code": { "range": { "low": 10000, "high": 20000 } },
      "country": { "value": { "stringValue": "US" } }
    }

包含 zip_code 介於 10000 與 20000 之間，且國家為 "US" 的資料的單一切分。在此範例中，zip_code 為 12345 且國家為 "US" 的資料將位於此切分中。

範例 4：

    { "country": {"allValues": { "value": true } } }

將計算三個切分，資料集中每個不重複的國家各一個。

範例 5：

    {
      "country": { "allValues": { "value": true } },
      "zip_code": { "value": { "floatValue": 12345.0 } }
    }

將計算三個切分，資料集中每個不重複的國家各一個，且 zip_code 亦為 12345。在此範例中，zip_code 為 12345 且國家為 "US" 的資料位於一個切分中，zip_code 為 12345 且國家為 "Canada" 的資料位於另一個切分中，zip_code 為 12345 且國家為 "Mexico" 的資料位於另一個切分中，共計 3 個切分。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Value`)`` 給定特徵的唯一特定值。範例：`{ "value": { "stringValue": "12345" } }`
`range` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Range`)`` 數值特徵的值範圍。範例：`{"range":{"low":10000.0,"high":50000.0}}` 將在切分中納入 12345 與 23334。
`allValues` `boolean` 若 allValues 設為 true，則會針對鍵控特徵的所有可能標籤，計算另一個切分。範例：`{"allValues":{"value":true}}`
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // kind "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Value`) }, "range": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices#Range`) }, "allValues": boolean // Union type } ``` |

## Value

支援字串與浮點數的單一值。
欄位 `kind` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`stringValue` `string` 字串類型。
`floatValue` `number` 浮點數類型。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // kind "stringValue": string, "floatValue": number // Union type } ``` |

## Range

切分的值範圍。`low` 為包含下限，`high` 為不含上限。
欄位 `low` `number` 範圍的包含下限值。
`high` `number` 範圍的不含上限值。

| JSON 表示法 |
|---|
| ``` { "low": number, "high": number } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices/batchImport` | 匯入外部產生的 EvaluatedAnnotations 清單。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices/get` | 取得 ModelEvaluationSlice。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.slices/list` | 列出 ModelEvaluation 中的 ModelEvaluationSlices。 |
