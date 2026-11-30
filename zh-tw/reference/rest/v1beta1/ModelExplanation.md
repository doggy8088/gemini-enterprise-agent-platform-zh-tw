---
title: "ModelExplanation"
original_title: "ModelExplanation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation"
lastmod: "2026-06-09T17:56:40+00:00"
---

# ModelExplanation

模型在一組執行個體上的彙整解釋指標。
欄位 `meanAttributions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution`)`` 僅供輸出。彙整歸因，用於解釋模型在該組執行個體上的預測輸出。歸因會依輸出分組。

對於只預測一個輸出的模型（例如只預測一個分數的迴歸模型），只有一個歸因可解釋預測輸出。對於預測多個輸出的模型（例如預測多個類別的多類別模型），每個元素各解釋一個特定項目。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 可用於識別此歸因所解釋的是哪一個輸出。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.baseline_output_value`、`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.instance_output_value` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 欄位會對測試資料取平均值。

注意：目前 AutoML 表格分類模型只會產生一個歸因，該歸因是對其預測的所有類別的歸因取平均值。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.approximation_error` 不會填入資料。

| JSON 表示法 |
|---|
| ``` { "meanAttributions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution`) } ] } ``` |

## Attribution

解釋特定預測輸出的歸因。
欄位 `baselineOutputValue` `number` 僅供輸出。若輸入執行個體是由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.inputs` 中定義的所有特徵的基準值所構成，則為模型預測輸出。輸出的欄位名稱由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.outputs` 中的鍵決定。

若模型的預測輸出有多個維度（rank \> 1），此值為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 所定位的輸出中的值。

若有多個基準值，會對其輸出值取平均值。
`instanceOutputValue` `number` 僅供輸出。模型在對應的 \[explanation instance\]\[ExplainRequest.instances\] 上的預測輸出。輸出的欄位名稱由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.outputs` 中的鍵決定。

若模型預測輸出有多個維度，此值為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 所定位的輸出中的值。
`featureAttributions` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。每個已解釋特徵的歸因。特徵會依據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.inputs`，從 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 中擷取。

此值為結構體，其鍵為特徵的名稱。值表示 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 中的特徵對預測結果的貢獻程度。

值的格式由特徵的輸入格式決定：

- 若特徵為純量值，歸因值為 `https://protobuf.dev/reference/protobuf/google.protobuf#value`。

- 若特徵為純量值組成的陣列，歸因值為 `https://protobuf.dev/reference/protobuf/google.protobuf#value`。

- 若特徵為結構體，歸因值為 `https://protobuf.dev/reference/protobuf/google.protobuf#value`。歸因值結構體中的鍵與特徵結構體中的鍵相同。歸因結構體中值的格式由特徵結構體中值的格式決定。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.feature_attributions_schema_uri` 欄位（由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.deployed_models` 物件的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec` 欄位所指向）指向描述特徵及其歸因值的結構定義檔（若有填入）。
`outputIndex[]` `integer` 僅供輸出。定位已解釋預測輸出的索引。

若預測輸出為純量值，不會填入 outputIndex。若預測輸出有多個維度，outputIndex 清單的長度與輸出的維度數量相同。outputIndex 中第 i 個元素是輸出向量第 i 個維度的元素索引。索引從 0 開始。
`outputDisplayName` `string` 僅供輸出。由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 識別的輸出的顯示名稱。例如，多類別模型所預測的類別名稱。

只有當模型在預測已解釋輸出的同時，也將顯示名稱作為獨立欄位進行預測時，才會填入此欄位。預測的顯示名稱必須與已解釋輸出具有相同的形狀，且可使用 outputIndex 定位。
`approximationError` `number` 僅供輸出。解釋方法中使用的近似法所造成的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 誤差。值越低表示歸因越精確。

- 對於 Sampled Shapley `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.sampled_shapley_attribution`，提高 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SampledShapleyAttribution.FIELDS.path_count` 可能會降低誤差。
- 對於 Integrated Gradients `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.integrated_gradients_attribution`，提高 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#IntegratedGradientsAttribution.FIELDS.step_count` 可能會降低誤差。
- 對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.xrai_attribution`，提高 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#XraiAttribution.FIELDS.step_count` 可能會降低誤差。

詳情請參閱[這篇介紹](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview)。
`outputName` `string` 僅供輸出。解釋輸出的名稱。指定為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.outputs` 中的鍵。

| JSON 表示法 |
|---|
| ``` { "baselineOutputValue": number, "instanceOutputValue": number, "featureAttributions": value, "outputIndex": [ integer ], "outputDisplayName": string, "approximationError": number, "outputName": string } ``` |
