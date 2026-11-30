---
title: "ExplanationSpec"
original_title: "ExplanationSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec"
lastmod: "2026-09-01T18:06:28+00:00"
---

模型說明的規格。
欄位 `parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters`)`` 必填。用於設定模型預測說明的參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata`)`` 選填。描述模型輸入與輸出以進行說明的中繼資料。

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata`) } } ``` |

## ExplanationParameters

用於設定 Model 預測結果解釋的參數。
欄位 `topK` `integer` 若有填值，會傳回輸出前 K 個索引的歸因（預設為 1）。僅適用於會預測多個輸出的 Model（e,g, 多類別 Model）。設為 -1 時，會傳回所有輸出的解釋。
`outputIndices` ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 若有填值，只會傳回其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 包含在 outputIndices 中的歸因。它必須是整數的 ndarray，且形狀與其正在解釋的輸出相同。

若未填值，會傳回輸出中 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.top_k` 個索引的歸因。若 topK 與 outputIndices 都未填值，則傳回輸出的 argmax 索引。

僅適用於會預測多個輸出的 Model（e,g, 會預測多個類別的多類別 Model）。
`method` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`sampledShapleyAttribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SampledShapleyAttribution`)`` 一種歸因方法，會針對有助於預測標籤的特徵近似 Shapley 值。此方法使用取樣策略來近似該值，而不是考慮所有特徵子集。模型詳細資訊請參閱這篇論文：<https://arxiv.org/abs/1306.4265>。
`integratedGradientsAttribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#IntegratedGradientsAttribution`)`` 一種歸因方法，會利用模型完全可微分的結構來計算 Aumann-Shapley 值。更多詳細資訊請參閱這篇論文：<https://arxiv.org/abs/1703.01365>
`xraiAttribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#XraiAttribution`)`` 一種歸因方法，會將 Integrated Gradients 歸因重新分配到分割區域，並利用模型完全可微分的結構。更多詳細資訊請參閱這篇論文：<https://arxiv.org/abs/1906.02825>

XRAI 目前在自然影像上的效果較好，例如房屋或動物的照片。如果影像是在人工環境中拍攝，例如實驗室或生產線，或是來自診斷設備，例如 X 光或品質控制相機，請改用 Integrated Gradients。
`examples` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Examples`)`` 以範例為基礎的解釋，會從提供的資料集傳回最近鄰。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // method "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Examples`) } // Union type } ``` |

## SampledShapleyAttribution

一種歸因方法，會針對有助於預測標籤的特徵近似 Shapley 值。此方法使用取樣策略來近似該值，而不是考慮所有特徵子集。
欄位 `pathCount` `integer` 必填。近似 Shapley 值時要考慮的特徵排列數。

其值的有效範圍為 \[1, 50\]，含端點。

| JSON 表示法 |
|---|
| ``` { "pathCount": integer } ``` |

## IntegratedGradientsAttribution

一種歸因方法，會利用模型完全可微分的結構來計算 Aumann-Shapley 值。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1703.01365>
欄位 `stepCount` `integer` 必填。用於近似路徑積分的步數。建議從 50 開始，並逐漸增加，直到 sum to diff 性質落在所需的誤差範圍內。

其值的有效範圍為 \[1, 100\]，含端點。
`smoothGradConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig`)`` 用於梯度 SmoothGrad 近似的設定。

啟用後，會對輸入附近雜訊樣本的梯度取平均，以近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf>
`blurBaselineConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#BlurBaselineConfig`)`` 使用模糊基準的 IG 設定。

啟用後，會建立從最大程度模糊的影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機，來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383>

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#BlurBaselineConfig`) } } ``` |

## SmoothGradConfig

用於梯度 SmoothGrad 近似的設定。

啟用後，會對輸入附近雜訊樣本的梯度取平均，以近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf>
欄位 `noisySampleCount` `integer` 用於近似的梯度樣本數。此數值越高，梯度越準確，但執行階段複雜度也會依此倍數增加。其值的有效範圍為 \[1, 50\]。預設為 3。
`GradientNoiseSigma` `Union type` 代表高斯核函數的標準差，該核會用於在計算梯度之前，對內插輸入加入雜訊。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`noiseSigma` `number` 這是單一浮點值，會用於為所有特徵加入雜訊。當所有特徵都經過正規化而具有相同分佈時，請使用此欄位：縮放到範圍 \[0, 1\]、\[-1, 1\]，或使用 z-scoring，其中特徵會正規化為平均值 0、變異數 1。進一步瞭解[正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。

為獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文的 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設為 0.1。

如果每個特徵的分佈不同，請改為針對每個特徵設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig.FIELDS.feature_noise_sigma`。
`featureNoiseSigma` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#FeatureNoiseSigma`)`` 這與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig.FIELDS.noise_sigma` 類似，但提供額外的彈性。可以為每個特徵提供個別的雜訊 sigma，若特徵的分佈不同，這會很有用。未設定的特徵不會加入雜訊。如果未設定此欄位，則所有特徵都會使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig.FIELDS.noise_sigma`。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // GradientNoiseSigma "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#FeatureNoiseSigma`) } // Union type } ``` |

## FeatureNoiseSigma

各特徵的雜訊 sigma。雜訊 sigma 代表高斯核函數的標準差，此高斯核函數會用於在計算梯度之前，對內插輸入加入雜訊。
欄位 `noiseSigma[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#NoiseSigmaForFeature`)`` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。

| JSON 表示法 |
|---|
| ``` { "noiseSigma": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#NoiseSigmaForFeature`) } ] } ``` |

## NoiseSigmaForFeature

單一特徵的雜訊 sigma。
欄位 `name` `string` 提供雜訊 sigma 的輸入特徵名稱。這些特徵定義於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.inputs`。
`sigma` `number` 這代表高斯核函數的標準差，此高斯核函數會用於在計算梯度之前，對該特徵加入雜訊。類似於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig.FIELDS.noise_sigma`，但代表加入目前特徵的雜訊。預設為 0.1。

| JSON 表示法 |
|---|
| ``` { "name": string, "sigma": number } ``` |

## BlurBaselineConfig

模糊基準的設定。

啟用時，會建立從最大程度模糊的影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383>
欄位 `maxBlurSigma` `number` 模糊基準之模糊核函數的標準差。高度與寬度維度會使用相同的模糊參數。若未設定，此方法會預設為零（即影像中的黑色）基準。

| JSON 表示法 |
|---|
| ``` { "maxBlurSigma": number } ``` |

## XraiAttribution

一種說明方法，會將 Integrated Gradients 歸因重新分配到分割區域，並充分利用模型完全可微分的結構。詳情請參閱此論文：<https://arxiv.org/abs/1906.02825>

僅支援影像模型。
欄位 `stepCount` `integer` 必填。用於近似路徑積分的步數。建議的起始值為 50，並逐漸增加，直到在所需誤差範圍內符合 sum to diff 性質。

其值的有效範圍為 \[1, 100\]，含端點。
`smoothGradConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig`)`` 梯度的 SmoothGrad 近似設定。

啟用時，會對輸入附近含有雜訊的樣本梯度取平均，以近似梯度。加入雜訊有助於改善計算出的梯度。詳情請參閱此論文：<https://arxiv.org/pdf/1706.03825.pdf>
`blurBaselineConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#BlurBaselineConfig`)`` 使用模糊基準的 XRAI 設定。

啟用時，會建立從最大程度模糊的影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383>

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#BlurBaselineConfig`) } } ``` |

## Examples

以範例為基礎的可解釋性，會從提供的資料集傳回最近鄰。
欄位 `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 包含要建立索引以進行近似最近鄰搜尋的執行個體的 Cloud Storage 位置。
`neighborCount` `integer` 查詢範例時要傳回的鄰居數量。
`source` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`exampleGcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExampleGcsSource`)`` Cloud Storage 輸入執行個體。
互斥欄位清單結束。`config` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`nearestNeighborSearchConfig` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 所產生索引的完整設定，語意與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index.FIELDS.metadata` 相同，且應與 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config) 相符。
`presets` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Presets`)`` 簡化的預設集設定，會根據所需的查詢速度與精確度取捨及模態自動設定設定值。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "neighborCount": integer, // source "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExampleGcsSource`) } // Union type // config "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Presets`) } // Union type } ``` |

## ExampleGcsSource

Cloud Storage 輸入執行個體。
欄位 `dataFormat` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#DataFormat`)`` 提供執行個體的格式，若未指定，則假設為 JSONL 格式。目前僅支援 JSONL 格式。
`gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。

| JSON 表示法 |
|---|
| ``` { "dataFormat": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#DataFormat`), "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) } } ``` |

## DataFormat

輸入範例執行個體的格式。

| 列舉 ||
|---|---|
| `DATA_FORMAT_UNSPECIFIED` | 格式未指定，在未設定時使用。 |
| `JSONL` | 範例會儲存在 JSONL 檔案中。 |

## Presets

以範例為基礎的解釋預設集設定
欄位 `modality` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Modality`)`` 上傳模型的模態，會自動為底層範例索引和查詢設定距離量測與特徵正規化。如果您的模型未完全符合其中一種類型，選擇最接近的類型即可。
`query` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Query`)`` 預設集選項，用來控制查詢範例時速度與精確度取捨的參數。若省略，預設為 `PRECISE`。

| JSON 表示法 |
|---|
| ``` { "modality": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Modality`), "query": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Query`) } ``` |

## Query

預設集選項，用來控制查詢速度與精確度取捨的參數

| 列舉 ||
|---|---|
| `PRECISE` | 更精確的鄰居，但取捨是回應較慢。 |
| `FAST` | 更快的回應，但取捨是鄰居較不精確。 |

## Modality

預設集選項，用來控制不同模態的參數

| 列舉 ||
|---|---|
| `MODALITY_UNSPECIFIED` | 不應設定。新增作為列舉的建議最佳做法 |
| `IMAGE` | IMAGE 模態 |
| `TEXT` | TEXT 模態 |
| `TABULAR` | TABULAR 模態 |

## ExplanationMetadata

說明 Model 的輸入與輸出以供解釋的中繼資料。
欄位 `inputs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata`))`` 必填。從特徵名稱到特徵輸入中繼資料的對應。鍵是特徵的名稱。值是特徵的規格。

空白的 InputMetadata 是有效的。它描述一個文字特徵，其名稱在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationMetadata.FIELDS.inputs` 中指定為鍵。空白特徵的基準由 Agent Platform 選擇。

對於 Agent Platform 提供的 Tensorflow 映像檔，鍵可以是特徵的任何易記名稱。一旦指定，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 會以此鍵作為索引鍵（如果未與另一個特徵分組）。

對於自訂映像檔，鍵必須與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 中的鍵相符。
`outputs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#OutputMetadata`))`` 必填。從輸出名稱到輸出中繼資料的對應。

對於 Agent Platform 提供的 Tensorflow 映像檔，鍵可以是任何由任何 UTF-8 字元組成的使用者定義字串。

對於自訂映像檔，鍵是待解釋預測中輸出欄位的名稱。

目前只允許一個鍵。
`featureAttributionsSchemaUri` `string` 指向儲存在 Google Cloud Storage 上、描述 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 格式的 YAML 檔案。結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML 表格式 Models 一律會由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 會指向使用者僅具有讀取存取權的位置。
`latentSpaceSource` `string` 用來為以範例為基礎的解釋產生嵌入的來源名稱。

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#OutputMetadata`) }, ... }, "featureAttributionsSchemaUri": string, "latentSpaceSource": string } ``` |

## InputMetadata

特徵輸入的中繼資料。

除了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.input_baselines` 以外的欄位，僅適用於使用 Agent Platform 提供 Tensorflow 映像檔的模型。
欄位 `inputBaselines[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此特徵的基準輸入。

如果未指定任何基準，Agent Platform 會為此特徵選擇基準。如果指定多個基準，Agent Platform 會在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 中傳回它們的平均歸因。

對於 Agent Platform 提供的 Tensorflow 映像檔（1.x 和 2.x 皆然），每個基準的形狀必須與輸入張量的形狀相符。如果提供純量，我們會廣播成與輸入張量相同的形狀。

對於自訂映像檔，基準的元素必須與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances`\[\] 中特徵輸入的格式相同。任何單一執行個體的結構定義可透過 Endpoint 的 DeployedModels 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 指定。
`inputTensorName` `string` 此特徵輸入張量的名稱。必填，且僅適用於 Agent Platform 提供的 Tensorflow 映像檔。
`encoding` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Encoding`)`` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。
`modality` `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。
`featureValueDomain` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#FeatureValueDomain`)`` 輸入特徵值的值域詳細資料。例如最小值/最大值、原始平均值，或正規化後的標準差。
`indicesTensorName` `string` 指定輸入張量值的索引。當輸入張量為稀疏表示法時必填。如需更多詳細資料，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。
`denseShapeTensorName` `string` 若輸入為稀疏表示法，則指定輸入值的形狀。如需更多詳細資料，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。
`indexFeatureMapping[]` `string` 輸入張量中每個索引的特徵名稱清單。當輸入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR 時必填。
`encodedTensorName` `string` 編碼張量是輸入張量的轉換。若選擇 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.integrated_gradients_attribution` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.xrai_attribution`，且輸入張量不可微分，則必須提供。

如果輸入張量經由查詢表編碼，則會產生編碼張量。
`encodedBaselines[]` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準清單。

每個基準的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播成與編碼張量相同的形狀。
`visualization` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Visualization`)`` 影像解釋的視覺化設定。
`groupName` `string` 輸入所屬群組的名稱。計算歸因時，具有相同群組名稱的特徵會視為一個特徵。分組在一起的特徵可以有不同的值形狀。如果提供，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.feature_attributions` 中會產生單一歸因，並以群組名稱做為鍵。

| JSON 表示法 |
|---|
| ``` { "inputBaselines": [ value ], "inputTensorName": string, "encoding": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Encoding`), "modality": string, "featureValueDomain": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#FeatureValueDomain`) }, "indicesTensorName": string, "denseShapeTensorName": string, "indexFeatureMapping": [ string ], "encodedTensorName": string, "encodedBaselines": [ value ], "visualization": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Visualization`) }, "groupName": string } ``` |

## Encoding

定義特徵的編碼方式。預設為 IDENTITY。

| 列舉 ||
|---|---|
| `ENCODING_UNSPECIFIED` | 預設值。這與 IDENTITY 相同。 |
| `IDENTITY` | 張量代表一個特徵。 |
| `BAG_OF_FEATURES` | 張量代表特徵包，其中每個索引對應至一個特徵。此編碼必須提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.index_feature_mapping`。例如：input = [27, 6.0, 150] indexFeatureMapping = ["age", "height", "weight"] |
| `BAG_OF_FEATURES_SPARSE` | 張量代表特徵包，其中每個索引對應至一個特徵。張量中的零值表示特徵不存在。此編碼必須提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.index_feature_mapping`。例如：input = [2, 0, 5, 0, 1] indexFeatureMapping = ["a", "b", "c", "d", "e"] |
| `INDICATOR` | 張量是二進位值清單，代表特徵是否存在（1 表示存在）。此編碼必須提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.index_feature_mapping`。例如：input = [1, 0, 1, 0, 1] indexFeatureMapping = ["a", "b", "c", "d", "e"] |
| `COMBINED_EMBEDDING` | 張量會編碼成由編碼後張量表示的一維陣列。此編碼必須提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.encoded_tensor_name`。例如：input = ["This", "is", "a", "test", "."] encoded = [0.1, 0.2, 0.3, 0.4, 0.5] |
| `CONCAT_EMBEDDING` | 當輸入張量編碼成由編碼後張量表示的二維陣列時，請選取此編碼。此編碼必須提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#InputMetadata.FIELDS.encoded_tensor_name`。編碼後張量形狀的第一個維度與輸入張量的形狀相同。例如：input = ["This", "is", "a", "test", "."] encoded = [[0.1, 0.2, 0.3, 0.4, 0.5], [0.2, 0.1, 0.4, 0.3, 0.5], [0.5, 0.1, 0.3, 0.5, 0.4], [0.5, 0.3, 0.1, 0.2, 0.4], [0.4, 0.3, 0.2, 0.5, 0.1]] |

## FeatureValueDomain

輸入特徵值的值域詳細資料。提供特徵的數值資訊，例如其範圍（最小值、最大值）。如果特徵已預先處理，例如使用 z-scoring，則會提供如何還原原始特徵的資訊。例如，如果輸入特徵是影像，且已預先處理以取得平均值為 0 和 stddev = 1 的值，則 originalMean 和 originalStddev 是指原始特徵（例如影像張量）的平均值和 stddev，而輸入特徵（平均值 = 0 且 stddev = 1）即從該原始特徵取得。
欄位 `minValue` `number` 此特徵允許的最小值。
`maxValue` `number` 此特徵允許的最大值。
`originalMean` `number` 如果此輸入特徵已正規化為平均值 0，則 originalMean 會指定正規化前值域的平均值。
`originalStddev` `number` 如果此輸入特徵已正規化為標準差 1.0，則 originalStddev 會指定正規化前值域的標準差。

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "originalMean": number, "originalStddev": number } ``` |

## Visualization

影像解釋的視覺化設定。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Type`)`` 影像視覺化的類型。僅適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.integrated_gradients_attribution`。OUTLINES 顯示歸因區域，而 PIXELS 顯示逐像素歸因。預設為 OUTLINES。
`polarity` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Polarity`)`` 是否僅醒目顯示具正向貢獻的像素、負向貢獻或兩者。預設為 POSITIVE。
`colorMap` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ColorMap`)`` 用於醒目顯示區域的色彩配置。

對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.integrated_gradients_attribution`，預設為 PINK_GREEN，會以綠色顯示正向歸因，並以粉紅色顯示負向歸因。

對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.xrai_attribution`，預設為 VIRIDIS，會以黃色醒目顯示最具影響力的區域，並以藍色醒目顯示最不具影響力的區域。
`clipPercentUpperbound` `number` 從醒目顯示區域中排除高於指定百分位數的歸因。同時使用 clipPercentUpperbound 和 clipPercentLowerbound 有助於濾除雜訊，並讓強烈歸因的區域更容易看出。預設為 99.9。
`clipPercentLowerbound` `number` 從醒目顯示區域中排除低於指定百分位數的歸因。預設為 62。
`overlayType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#OverlayType`)`` 原始影像在視覺化中的顯示方式。如果原始影像讓視覺化難以檢視，調整疊加層有助於提升視覺清晰度。預設為 NONE。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Type`), "polarity": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#Polarity`), "colorMap": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ColorMap`), "clipPercentUpperbound": number, "clipPercentLowerbound": number, "overlayType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#OverlayType`) } ``` |

## Type

影像視覺化的類型。僅適用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.integrated_gradients_attribution`。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 不應使用。 |
| `PIXELS` | 顯示哪個像素對影像預測有貢獻。 |
| `OUTLINES` | 透過勾勒區域來顯示哪個區域對影像預測有貢獻。 |

## Polarity

是否僅醒目顯示具正向貢獻的像素、負向貢獻或兩者。預設為 POSITIVE。

| 列舉 ||
|---|---|
| `POLARITY_UNSPECIFIED` | 預設值。這與 POSITIVE 相同。 |
| `POSITIVE` | 醒目顯示對模型預測最具影響力的像素/輪廓。 |
| `NEGATIVE` | 將 polarity 設為 negative 會醒目顯示不會導致 models's 目前預測的區域。 |
| `BOTH` | 同時顯示正向與負向歸因。 |

## ColorMap

用於醒目顯示區域的色彩配置。

| 列舉 ||
|---|---|
| `COLOR_MAP_UNSPECIFIED` | 不應使用。 |
| `PINK_GREEN` | 正向：綠色。負向：粉紅色。 |
| `VIRIDIS` | Viridis 色圖：一種在感知上均勻的色彩對應，對色盲使用者而言較容易看見，且會從黃色進展到綠色再到藍色。正向：黃色。負向：藍色。 |
| `RED` | 正向：紅色。負向：紅色。 |
| `GREEN` | 正向：綠色。負向：綠色。 |
| `RED_GREEN` | 正向：綠色。負向：紅色。 |
| `PINK_WHITE_GREEN` | PiYG 調色盤。 |

## OverlayType

原始影像在視覺化中的顯示方式。

| 列舉 ||
|---|---|
| `OVERLAY_TYPE_UNSPECIFIED` | 預設值。這與 NONE 相同。 |
| `NONE` | 無疊加層。 |
| `ORIGINAL` | 歸因會顯示在原始影像上方。 |
| `GRAYSCALE` | 歸因會顯示在原始影像的灰階版本上方。 |
| `MASK_BLACK` | 歸因會用作遮罩，以顯示影像中具預測性的部分，並隱藏不具預測性的部分。 |

## OutputMetadata

要說明之預測輸出的中繼資料。
欄位 `outputTensorName` `string` 輸出張量的名稱。必填，且僅適用於 Agent Platform 為 Tensorflow 提供的映像檔。
`display_name_mapping` `Union type` 定義如何將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 對應到 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_display_name`。

如果這兩個欄位都未指定，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_display_name` 將不會填入。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：
`indexDisplayNameMapping` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 索引與顯示名稱之間的靜態對應。

如果輸出是確定性的 n 維陣列，例如多分類模型中依預先定義順序排列之所有類別分數的清單，請使用此項。如果輸出不是確定性的，例如模型產生 top-k 類別或依其值排序輸出，則不可行。

值的形狀必須是字串的 n 維陣列。維度數必須與要說明的輸出之維度數相符。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_display_name` 會透過在對應中使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 定位來填入。
`displayNameMappingKey` `string` 指定預測中用來尋找顯示名稱的欄位名稱。

如果預測包含輸出的顯示名稱，請使用此項。

預測中的顯示名稱必須與輸出的形狀相同，以便能針對特定輸出使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 加以定位。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "outputTensorName": string, // display_name_mapping "indexDisplayNameMapping": value, "displayNameMappingKey": string // Union type } ``` |
