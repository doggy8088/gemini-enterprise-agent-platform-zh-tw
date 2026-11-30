---
title: "方法：reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport"
original_title: "Method: reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.models.evaluations.slices.batchImport

匯入外部產生的 EvaluatedAnnotations 清單。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:batchImport`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。父系 ModelEvaluationSlice 資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}/slices/{slice}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `evaluatedAnnotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation`)`` 必填。要匯入的 EvaluatedAnnotation 資源。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#google.cloud.aiplatform.v1beta1.ModelService.BatchImportEvaluatedAnnotations` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `importedEvaluatedAnnotationsCount` `integer` 僅供輸出。已匯入的 EvaluatedAnnotations 數量。

| JSON 表示法 |
|---|
| ``` { "importedEvaluatedAnnotationsCount": integer } ``` |

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.modelEvaluationSlices.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## EvaluatedAnnotation

真陽性、偽陽性或偽陰性。

EvaluatedAnnotation 僅適用於切分維度為 `annotationSpec` 的 ModelEvaluationSlice。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotationType`)`` 僅供輸出。EvaluatedAnnotation 的類型。
`predictions[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。模型預測的註解。

就真陽性而言，有且僅有一個預測，與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.ground_truths` 中唯一的 ground truth 註解相符。

就偽陽性而言，有且僅有一個預測，與對應 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.evaluated_data_item_view_id` 的任何 ground truth 註解皆不相符。

就偽陰性而言，有零個或多個預測，與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.ground_truths` 中唯一的 ground truth 註解相似，但不足以構成相符。

預測的結構描述儲存於 \[ModelEvaluation.annotation_schema_uri\]\[\]
`groundTruths[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。ground truth 註解，亦即模型接受評估所用測試資料中存在的註解。

就真陽性而言，有且僅有一個 ground truth 註解，與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.predictions` 中唯一的預測相符。

就偽陽性而言，有零個或多個 ground truth 註解，與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.predictions` 中唯一的預測相似，但不足以構成相符。

就偽陰性而言，有且僅有一個 ground truth 註解，與模型建立的任何預測皆不相符。

ground truth 的結構描述儲存於 \[ModelEvaluation.annotation_schema_uri\]\[\]
`dataItemPayload` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。模型據以預測此 EvaluatedAnnotation 的資料項目酬載。
`evaluatedDataItemViewId` `string` 僅供輸出。同一祖系 ModelEvaluation 下的 EvaluatedDataItemView 的 ID。 EvaluatedDataItemView 包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.data_item_payload` 上的所有 ground truth 與預測。
`explanations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotationExplanation`)`` 對 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.predictions` 的解釋。explanations 中的每個元素代表一種解釋方法的解釋。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotationExplanation.FIELDS.explanation` 物件中的 attributions 清單對應於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotation.FIELDS.predictions` 清單。例如，attributions 清單中的第二個元素解釋 predictions 清單中的第二個元素。
`errorAnalysisAnnotations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#ErrorAnalysisAnnotation`)`` 模型錯誤分析結果的註解。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotationType`), "predictions": [ value ], "groundTruths": [ value ], "dataItemPayload": value, "evaluatedDataItemViewId": string, "explanations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#EvaluatedAnnotationExplanation`) } ], "errorAnalysisAnnotations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#ErrorAnalysisAnnotation`) } ] } ``` |

## EvaluatedAnnotationType

描述 EvaluatedAnnotation 的類型。類型是被決定的。

| 列舉 ||
|---|---|
| `EVALUATED_ANNOTATION_TYPE_UNSPECIFIED` | 無效的值。 |
| `TRUE_POSITIVE` | EvaluatedAnnotation 為真陽性。模型建立了一個預測，且有一個 ground truth 註解與該預測相符。 |
| `FALSE_POSITIVE` | EvaluatedAnnotation 為偽陽性。模型建立了一個預測，該預測與任何 ground truth 註解皆不相符。 |
| `FALSE_NEGATIVE` | EvaluatedAnnotation 為偽陰性。有一個 ground truth 註解，未被模型建立的任何預測相符。 |

## EvaluatedAnnotationExplanation

模型所產生預測的解釋結果。
欄位 `explanationType` `string` 解釋類型。

對於 AutoML Image Classification 模型，可能的值如下：

- `image-integrated-gradients`
- `image-xrai`
`explanation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`)`` 解釋歸因回應的詳細資料。

| JSON 表示法 |
|---|
| ``` { "explanationType": string, "explanation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation`) } } ``` |

## ErrorAnalysisAnnotation

每個註解的模型錯誤分析。
欄位 `attributedItems[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#AttributedItem`)`` 給定註解的歸因項目，通常代表受查詢類型限制、來自訓練集的鄰近樣本。
`queryType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#QueryType`)`` 用於尋找歸因項目的查詢類型。
`outlierScore` `number` 此已標註項目的離群分數。通常定義為與所有歸因項目的距離中最小者。
`outlierThreshold` `number` 用於判斷此註解是否為離群值的閾值。

| JSON 表示法 |
|---|
| ``` { "attributedItems": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#AttributedItem`) } ], "queryType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/batchImport#QueryType`), "outlierScore": number, "outlierThreshold": number } ``` |

## AttributedItem

給定註解的歸因項目，通常代表受查詢類型限制、來自訓練集的鄰近樣本。
欄位 `annotationResourceName` `string` 每個註解的唯一 ID。供 FE 在 DB 中配置註解之用。
`distance` `number` 此項目與註解之間的距離。

| JSON 表示法 |
|---|
| ``` { "annotationResourceName": string, "distance": number } ``` |

## QueryType

用於尋找歸因項目的查詢類型。

| 列舉 ||
|---|---|
| `QUERY_TYPE_UNSPECIFIED` | 未指定用於模型錯誤分析的查詢類型。 |
| `ALL_SIMILAR` | 查詢資料集中所有類別的相似樣本。 |
| `SAME_CLASS_SIMILAR` | 查詢與輸入樣本相同類別的相似樣本。 |
| `SAME_CLASS_DISSIMILAR` | 查詢與輸入樣本相同類別的相異樣本。 |
