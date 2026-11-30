---
title: "方法：projects.locations.evaluateInstances"
original_title: "Method: projects.locations.evaluateInstances"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances"
lastmod: "2026-11-03T20:07:38+00:00"
---

**完整名稱**： projects.locations.evaluateInstances

根據指定的指標評估執行個體。

### 端點

post `https://{service-endpoint}/v1/{location}:evaluateInstances`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。 要評估執行個體的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `autoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#AutoraterConfig`)`` 選填。 用於評估的 Autorater 設定。不適用於預先定義的指標（PredefinedMetricSpec）；伺服器會為預先定義的指標使用自己的模型設定，並忽略此欄位。
`metric_inputs` `Union type` 用於評估的執行個體與規格 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `exactMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ExactMatchInput`)`` 自動指標執行個體。exact match 指標的執行個體與指標規格。
`bleuInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#BleuInput`)`` bleu 指標的執行個體與指標規格。
`rougeInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#RougeInput`)`` rouge 指標的執行個體與指標規格。
`fluencyInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencyInput`)`` LLM 指標執行個體。一般文字產生指標，適用於其他類別。fluency 指標的輸入。
`coherenceInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceInput`)`` coherence 指標的輸入。
`safetyInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetyInput`)`` safety 指標的輸入。
`groundednessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessInput`)`` groundedness 指標的輸入。
`fulfillmentInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentInput`)`` fulfillment 指標的輸入。
`summarizationQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualityInput`)`` summarization quality 指標的輸入。
`pairwiseSummarizationQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInput`)`` pairwise summarization quality 指標的輸入。
`summarizationHelpfulnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessInput`)`` summarization helpfulness 指標的輸入。
`summarizationVerbosityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbosityInput`)`` summarization verbosity 指標的輸入。
`questionAnsweringQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualityInput`)`` question answering quality 指標的輸入。
`pairwiseQuestionAnsweringQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInput`)`` pairwise question answering quality 指標的輸入。
`questionAnsweringRelevanceInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInput`)`` question answering relevance 指標的輸入。
`questionAnsweringHelpfulnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInput`)`` question answering helpfulness 指標的輸入。
`questionAnsweringCorrectnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInput`)`` question answering correctness 指標的輸入。
`pointwiseMetricInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PointwiseMetricInput`)`` pointwise 指標的輸入。
`pairwiseMetricInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseMetricInput`)`` pairwise 指標的輸入。
`toolCallValidInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidInput`)`` 工具呼叫指標執行個體。tool call valid 指標的輸入。
`toolNameMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchInput`)`` tool name match 指標的輸入。
`toolParameterKeyMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchInput`)`` tool parameter key match 指標的輸入。
`toolParameterKvMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchInput`)`` tool parameter key value match 指標的輸入。
`cometInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometInput`)`` 翻譯指標。Comet 指標的輸入。
`metricxInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxInput`)`` Metricx 指標的輸入。
`trajectoryExactMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchInput`)`` trajectory exact match 指標的輸入。
`trajectoryInOrderMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInput`)`` trajectory in order match 指標的輸入。
`trajectoryAnyOrderMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInput`)`` trajectory match any order 指標的輸入。
`trajectoryPrecisionInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionInput`)`` trajectory precision 指標的輸入。
`trajectoryRecallInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallInput`)`` trajectory recall 指標的輸入。
`trajectorySingleToolUseInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseInput`)`` trajectory single tool use 指標的輸入。
互斥欄位清單結束。

### 回應主體

EvaluationService.EvaluateInstances 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `metricResults[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricResult`)`` 每個執行個體的指標結果。指標結果的順序保證與請求中執行個體的順序相同。
`evaluation_results` `Union type` 評估結果將以 EvaluationRequest.instances 中呈現的相同順序提供。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `exactMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ExactMatchResults`)`` 自動指標評估結果。exact match 指標的結果。
`bleuResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#BleuResults`)`` bleu 指標的結果。
`rougeResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#RougeResults`)`` rouge 指標的結果。
`fluencyResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencyResult`)`` LLM 指標評估結果。一般文字產生指標，適用於其他類別。fluency 指標的結果。
`coherenceResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceResult`)`` coherence 指標的結果。
`safetyResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetyResult`)`` safety 指標的結果。
`groundednessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessResult`)`` groundedness 指標的結果。
`fulfillmentResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentResult`)`` fulfillment 指標的結果。
`summarizationQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualityResult`)`` 僅摘要指標。summarization quality 指標的結果。
`pairwiseSummarizationQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualityResult`)`` pairwise summarization quality 指標的結果。
`summarizationHelpfulnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessResult`)`` summarization helpfulness 指標的結果。
`summarizationVerbosityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbosityResult`)`` summarization verbosity 指標的結果。
`questionAnsweringQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualityResult`)`` 僅問答指標。question answering quality 指標的結果。
`pairwiseQuestionAnsweringQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityResult`)`` pairwise question answering quality 指標的結果。
`questionAnsweringRelevanceResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceResult`)`` question answering relevance 指標的結果。
`questionAnsweringHelpfulnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessResult`)`` question answering helpfulness 指標的結果。
`questionAnsweringCorrectnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessResult`)`` question answering correctness 指標的結果。
`pointwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PointwiseMetricResult`)`` 通用指標。pointwise 指標的結果。
`pairwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseMetricResult`)`` pairwise 指標的結果。
`toolCallValidResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidResults`)`` 工具呼叫指標。tool call valid 指標的結果。
`toolNameMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchResults`)`` tool name match 指標的結果。
`toolParameterKeyMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchResults`)`` tool parameter key match 指標的結果。
`toolParameterKvMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchResults`)`` tool parameter key value match 指標的結果。
`cometResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometResult`)`` 翻譯指標。Comet 指標的結果。
`metricxResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxResult`)`` Metricx 指標的結果。
`trajectoryExactMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchResults`)`` trajectory exact match 指標的結果。
`trajectoryInOrderMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchResults`)`` trajectory in order match 指標的結果。
`trajectoryAnyOrderMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchResults`)`` trajectory any order match 指標的結果。
`trajectoryPrecisionResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionResults`)`` trajectory precision 指標的結果。
`trajectoryRecallResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallResults`)`` trajectory recall 指標的結果。
`trajectorySingleToolUseResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseResults`)`` trajectory single tool use 指標的結果。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "metricResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricResult`) } ], // evaluation_results "exactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ExactMatchResults`) }, "bleuResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#BleuResults`) }, "rougeResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#RougeResults`) }, "fluencyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencyResult`) }, "coherenceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceResult`) }, "safetyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetyResult`) }, "groundednessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessResult`) }, "fulfillmentResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentResult`) }, "summarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualityResult`) }, "pairwiseSummarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualityResult`) }, "summarizationHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessResult`) }, "summarizationVerbosityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbosityResult`) }, "questionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualityResult`) }, "pairwiseQuestionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityResult`) }, "questionAnsweringRelevanceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceResult`) }, "questionAnsweringHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessResult`) }, "questionAnsweringCorrectnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessResult`) }, "pointwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PointwiseMetricResult`) }, "pairwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseMetricResult`) }, "toolCallValidResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidResults`) }, "toolNameMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchResults`) }, "toolParameterKeyMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchResults`) }, "toolParameterKvMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchResults`) }, "cometResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometResult`) }, "metricxResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxResult`) }, "trajectoryExactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchResults`) }, "trajectoryInOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchResults`) }, "trajectoryAnyOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchResults`) }, "trajectoryPrecisionResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionResults`) }, "trajectoryRecallResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallResults`) }, "trajectorySingleToolUseResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseResults`) } // Union type } ``` |

### IAM 權限

在 `location` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.locations.evaluateInstances`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ExactMatchInput

exact match 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#ExactMatchSpec`)`` 必填。 exact match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ExactMatchInstance`)`` 必填。 重複的 exact match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#ExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ExactMatchInstance`) } ] } ``` |

## ExactMatchInstance

exact match 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## BleuInput

bleu 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#BleuSpec`)`` 必填。 bleu score 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#BleuInstance`)`` 必填。 重複的 bleu 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#BleuSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#BleuInstance`) } ] } ``` |

## BleuInstance

bleu 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## RougeInput

rouge 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#RougeSpec`)`` 必填。 rouge score 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#RougeInstance`)`` 必填。 重複的 rouge 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#RougeSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#RougeInstance`) } ] } ``` |

## RougeInstance

rouge 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## FluencyInput

fluency 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencySpec`)`` 必填。 fluency score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencyInstance`)`` 必填。 Fluency 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FluencyInstance`) } } ``` |

## FluencySpec

fluency score 指標的規格。
欄位 `version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

## FluencyInstance

fluency 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。

| JSON 表示法 |
|---|
| ``` { "prediction": string } ``` |

## CoherenceInput

coherence 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceSpec`)`` 必填。 coherence score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceInstance`)`` 必填。 Coherence 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CoherenceInstance`) } } ``` |

## CoherenceSpec

coherence score 指標的規格。
欄位 `version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

## CoherenceInstance

coherence 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。

| JSON 表示法 |
|---|
| ``` { "prediction": string } ``` |

## SafetyInput

safety 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetySpec`)`` 必填。 safety 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetyInstance`)`` 必填。 Safety 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SafetyInstance`) } } ``` |

## SafetySpec

safety 指標的規格。
欄位 `version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

## SafetyInstance

safety 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。

| JSON 表示法 |
|---|
| ``` { "prediction": string } ``` |

## GroundednessInput

groundedness 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessSpec`)`` 必填。 groundedness 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessInstance`)`` 必填。 Groundedness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#GroundednessInstance`) } } ``` |

## GroundednessSpec

groundedness 指標的規格。
欄位 `version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

## GroundednessInstance

groundedness 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`context` `string` 必填。 內容中提供的背景資訊，用來與預測結果比較。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "context": string } ``` |

## FulfillmentInput

fulfillment 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentSpec`)`` 必填。 fulfillment score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentInstance`)`` 必填。 Fulfillment 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#FulfillmentInstance`) } } ``` |

## FulfillmentSpec

fulfillment 指標的規格。
欄位 `version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

## FulfillmentInstance

fulfillment 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`instruction` `string` 必填。 用於與預測結果比較的推論指示提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "instruction": string } ``` |

## SummarizationQualityInput

summarization quality 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualitySpec`)`` 必填。 summarization quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualityInstance`)`` 必填。 Summarization quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationQualityInstance`) } } ``` |

## SummarizationQualitySpec

summarization quality score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 summarization quality。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationQualityInstance

summarization quality 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 要摘要的文字。
`instruction` `string` 必填。 供 LLM 使用的摘要提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PairwiseSummarizationQualityInput

pairwise summarization quality 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualitySpec`)`` 必填。 pairwise summarization quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInstance`)`` 必填。 Pairwise summarization quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInstance`) } } ``` |

## PairwiseSummarizationQualitySpec

pairwise summarization quality score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 pairwise summarization quality。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## PairwiseSummarizationQualityInstance

pairwise summarization quality 執行個體的規格。
欄位 `prediction` `string` 必填。 候選模型的輸出。
`baselinePrediction` `string` 必填。 基準模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 要摘要的文字。
`instruction` `string` 必填。 供 LLM 使用的摘要提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "baselinePrediction": string, "reference": string, "context": string, "instruction": string } ``` |

## SummarizationHelpfulnessInput

summarization helpfulness 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessSpec`)`` 必填。 summarization helpfulness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessInstance`)`` 必填。 Summarization helpfulness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationHelpfulnessInstance`) } } ``` |

## SummarizationHelpfulnessSpec

summarization helpfulness score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 summarization helpfulness。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationHelpfulnessInstance

summarization helpfulness 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 要摘要的文字。
`instruction` `string` 選填。 供 LLM 使用的摘要提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## SummarizationVerbosityInput

summarization verbosity 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbositySpec`)`` 必填。 summarization verbosity score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbosityInstance`)`` 必填。 Summarization verbosity 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbositySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#SummarizationVerbosityInstance`) } } ``` |

## SummarizationVerbositySpec

summarization verbosity score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 summarization verbosity。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## SummarizationVerbosityInstance

summarization verbosity 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 要摘要的文字。
`instruction` `string` 選填。 供 LLM 使用的摘要提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringQualityInput

question answering quality 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualitySpec`)`` 必填。 question answering quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualityInstance`)`` 必填。 Question answering quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringQualityInstance`) } } ``` |

## QuestionAnsweringQualitySpec

question answering quality score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 question answering quality。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringQualityInstance

question answering quality 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 用來回答問題的文字。
`instruction` `string` 必填。 供 LLM 使用的問答提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PairwiseQuestionAnsweringQualityInput

pairwise question answering quality 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualitySpec`)`` 必填。 pairwise question answering quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInstance`)`` 必填。 Pairwise question answering quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInstance`) } } ``` |

## PairwiseQuestionAnsweringQualitySpec

pairwise question answering quality score 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 question answering quality。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## PairwiseQuestionAnsweringQualityInstance

pairwise question answering quality 執行個體的規格。
欄位 `prediction` `string` 必填。 候選模型的輸出。
`baselinePrediction` `string` 必填。 基準模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 必填。 用來回答問題的文字。
`instruction` `string` 必填。 供 LLM 使用的問答提示詞。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "baselinePrediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringRelevanceInput

question answering relevance 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceSpec`)`` 必填。 question answering relevance score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInstance`)`` 必填。 Question answering relevance 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInstance`) } } ``` |

## QuestionAnsweringRelevanceSpec

question answering relevance 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 question answering relevance。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringRelevanceInstance

question answering relevance 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 選填。 作為回答問題之上下文提供的文字。
`instruction` `string` 必填。 推論提示詞中的提問及其他指示。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringHelpfulnessInput

question answering helpfulness 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessSpec`)`` 必填。 question answering helpfulness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInstance`)`` 必填。 Question answering helpfulness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInstance`) } } ``` |

## QuestionAnsweringHelpfulnessSpec

question answering helpfulness 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 question answering helpfulness。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringHelpfulnessInstance

question answering helpfulness 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 選填。 作為回答問題之上下文提供的文字。
`instruction` `string` 必填。 推論提示詞中的提問及其他指示。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## QuestionAnsweringCorrectnessInput

question answering correctness 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessSpec`)`` 必填。 question answering correctness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInstance`)`` 必填。 Question answering correctness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInstance`) } } ``` |

## QuestionAnsweringCorrectnessSpec

question answering correctness 指標的規格。
欄位 `useReference` `boolean` 選填。 是否使用 instance.reference 來計算 question answering correctness。
`version` `integer` 選填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

## QuestionAnsweringCorrectnessInstance

question answering correctness 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`context` `string` 選填。 作為回答問題之上下文提供的文字。
`instruction` `string` 必填。 推論提示詞中的提問及其他指示。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "context": string, "instruction": string } ``` |

## PointwiseMetricInput

pointwise 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PointwiseMetricSpec`)`` 必填。 pointwise 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PointwiseMetricInstance`)`` 必填。 Pointwise metric 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PointwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PointwiseMetricInstance`) } } ``` |

## PointwiseMetricInstance

pointwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。
欄位 `instance` `Union type` pointwise metric 的執行個體。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `jsonInstance` `string` 以 JSON 字串指定的執行個體。jsonInstance 中應有字串鍵值對，以渲染 PointwiseMetricSpec.instance_prompt_template。
`contentMapInstance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // instance "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ContentMap`) } // Union type } ``` |

## ContentMap

指標提示範本中預留位置與模型輸入內容的對應。
欄位 `values` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Contents`))`` 選填。 預留位置與內容的對應。

| JSON 表示法 |
|---|
| ``` { "values": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Contents`) }, ... } } ``` |

## Contents

重複的 Content 型別。
欄位 `contents[]` ``object (`Content`)`` 選填。 重複的內容。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`Content`) } ] } ``` |

## PairwiseMetricInput

pairwise 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseMetricSpec`)`` 必填。 pairwise 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseMetricInstance`)`` 必填。 Pairwise metric 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#PairwiseMetricInstance`) } } ``` |

## PairwiseMetricInstance

pairwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。
欄位 `instance` `Union type` pairwise metric 的執行個體。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `jsonInstance` `string` 以 JSON 字串指定的執行個體。jsonInstance 中應有字串鍵值對，以渲染 PairwiseMetricSpec.instance_prompt_template。
`contentMapInstance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // instance "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ContentMap`) } // Union type } ``` |

## ToolCallValidInput

tool call valid 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidSpec`)`` 必填。 tool call valid 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidInstance`)`` 必填。 重複的 tool call valid 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidInstance`) } ] } ``` |

## ToolCallValidSpec

這個型別沒有欄位。
tool call valid 指標的規格。

## ToolCallValidInstance

tool call valid 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## ToolNameMatchInput

tool name match 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchSpec`)`` 必填。 tool name match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchInstance`)`` 必填。 重複的 tool name match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchInstance`) } ] } ``` |

## ToolNameMatchSpec

這個型別沒有欄位。
tool name match 指標的規格。

## ToolNameMatchInstance

tool name match 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## ToolParameterKeyMatchInput

tool parameter key match 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchSpec`)`` 必填。 tool parameter key match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchInstance`)`` 必填。 重複的 tool parameter key match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchInstance`) } ] } ``` |

## ToolParameterKeyMatchSpec

這個型別沒有欄位。
tool parameter key match 指標的規格。

## ToolParameterKeyMatchInstance

tool parameter key match 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## ToolParameterKVMatchInput

tool parameter key value match 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchSpec`)`` 必填。 tool parameter key value match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchInstance`)`` 必填。 重複的 tool parameter key value match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchInstance`) } ] } ``` |

## ToolParameterKVMatchSpec

tool parameter key value match 指標的規格。
欄位 `useStrictStringMatch` `boolean` 選填。 是否對參數值使用 STRICT 字串比對。

| JSON 表示法 |
|---|
| ``` { "useStrictStringMatch": boolean } ``` |

## ToolParameterKVMatchInstance

tool parameter key value match 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## CometInput

Comet 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometSpec`)`` 必填。 comet 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometInstance`)`` 必填。 Comet 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometInstance`) } } ``` |

## CometSpec

Comet 指標的規格。
欄位 `sourceLanguage` `string` 選填。 BCP-47 格式的來源語言。
`targetLanguage` `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。
`version` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometVersion`)`` 必填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, "version": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#CometVersion`) } ``` |

## CometVersion

Comet 版本選項。

| 列舉 ||
|---|---|
| `COMET_VERSION_UNSPECIFIED` | Comet 版本未指定。 |
| `COMET_22_SRC_REF` | Comet 22，適用於翻譯＋來源＋參照（source-reference-combined）。 |

## CometInstance

Comet 執行個體的規格——用於評估的欄位取決於 Comet 版本。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`source` `string` 選填。 原始語言的來源文字。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "source": string } ``` |

## MetricxInput

MetricX 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxSpec`)`` 必填。 Metricx 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxInstance`)`` 必填。 Metricx 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxInstance`) } } ``` |

## MetricxSpec

MetricX 指標的規格。
欄位 `sourceLanguage` `string` 選填。 BCP-47 格式的來源語言。
`targetLanguage` `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。
`version` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxVersion`)`` 必填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, "version": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#MetricxVersion`) } ``` |

## MetricxVersion

MetricX 版本選項。

| 列舉 ||
|---|---|
| `METRICX_VERSION_UNSPECIFIED` | MetricX 版本未指定。 |
| `METRICX_24_REF` | MetricX 2024 (2.6)，適用於翻譯＋參照（reference-based）。 |
| `METRICX_24_SRC` | MetricX 2024 (2.6)，適用於翻譯＋來源（QE）。 |
| `METRICX_24_SRC_REF` | MetricX 2024 (2.6)，適用於翻譯＋來源＋參照（source-reference-combined）。 |

## MetricxInstance

MetricX 執行個體的規格——用於評估的欄位取決於 MetricX 版本。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 選填。 用來與預測結果比較的標準答案。
`source` `string` 選填。 原始語言的來源文字。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string, "source": string } ``` |

## TrajectoryExactMatchInput

TrajectoryExactMatch 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchSpec`)`` 必填。 TrajectoryExactMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchInstance`)`` 必填。 重複的 TrajectoryExactMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchInstance`) } ] } ``` |

## TrajectoryExactMatchSpec

這個型別沒有欄位。
TrajectoryExactMatch 指標的規格——若參照軌跡中的工具呼叫與預測軌跡完全相符，回傳 1，否則回傳 0。

## TrajectoryExactMatchInstance

TrajectoryExactMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## Trajectory

軌跡的規格。
欄位 `toolCalls[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCall`)`` 必填。 軌跡中的工具呼叫。

| JSON 表示法 |
|---|
| ``` { "toolCalls": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCall`) } ] } ``` |

## ToolCall

工具呼叫的規格。
欄位 `toolName` `string` 必填。 工具名稱的規格
`toolInput` `string` 選填。 工具輸入的規格

| JSON 表示法 |
|---|
| ``` { "toolName": string, "toolInput": string } ``` |

## TrajectoryInOrderMatchInput

TrajectoryInOrderMatch 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchSpec`)`` 必填。 TrajectoryInOrderMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInstance`)`` 必填。 重複的 TrajectoryInOrderMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInstance`) } ] } ``` |

## TrajectoryInOrderMatchSpec

這個型別沒有欄位。
TrajectoryInOrderMatch 指標的規格——若參照軌跡中的工具呼叫以相同順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryInOrderMatchInstance

TrajectoryInOrderMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryAnyOrderMatchInput

TrajectoryAnyOrderMatch 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchSpec`)`` 必填。 TrajectoryAnyOrderMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInstance`)`` 必填。 重複的 TrajectoryAnyOrderMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInstance`) } ] } ``` |

## TrajectoryAnyOrderMatchSpec

這個型別沒有欄位。
TrajectoryAnyOrderMatch 指標的規格——若參照軌跡中的所有工具呼叫以任意順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryAnyOrderMatchInstance

TrajectoryAnyOrderMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryPrecisionInput

TrajectoryPrecision 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionSpec`)`` 必填。 TrajectoryPrecision 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionInstance`)`` 必填。 重複的 TrajectoryPrecision 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionInstance`) } ] } ``` |

## TrajectoryPrecisionSpec

這個型別沒有欄位。
TrajectoryPrecision 指標的規格——根據個別工具呼叫的平均精確率回傳浮點數分數。

## TrajectoryPrecisionInstance

TrajectoryPrecision 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryRecallInput

TrajectoryRecall 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallSpec`)`` 必填。 TrajectoryRecall 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallInstance`)`` 必填。 重複的 TrajectoryRecall 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallInstance`) } ] } ``` |

## TrajectoryRecallSpec

這個型別沒有欄位。
TrajectoryRecall 指標的規格——根據個別工具呼叫的平均召回率回傳浮點數分數。

## TrajectoryRecallInstance

TrajectoryRecall 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectorySingleToolUseInput

TrajectorySingleToolUse 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseSpec`)`` 必填。 TrajectorySingleToolUse 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseInstance`)`` 必填。 重複的 TrajectorySingleToolUse 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseInstance`) } ] } ``` |

## TrajectorySingleToolUseSpec

TrajectorySingleToolUse 指標的規格——若工具出現在預測軌跡中，回傳 1，否則回傳 0。
欄位 `toolName` `string` 必填。 要在預測軌跡中檢查的工具名稱規格。

| JSON 表示法 |
|---|
| ``` { "toolName": string } ``` |

## TrajectorySingleToolUseInstance

TrajectorySingleToolUse 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## ExactMatchResults

exact match 指標的結果。
欄位 `exactMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#ExactMatchMetricValue`)`` 僅供輸出。Exact match 指標值。

| JSON 表示法 |
|---|
| ``` { "exactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#ExactMatchMetricValue`) } ] } ``` |

## BleuResults

bleu 指標的結果。
欄位 `bleuMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#BleuMetricValue`)`` 僅供輸出。Bleu 指標值。

| JSON 表示法 |
|---|
| ``` { "bleuMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#BleuMetricValue`) } ] } ``` |

## RougeResults

rouge 指標的結果。
欄位 `rougeMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#RougeMetricValue`)`` 僅供輸出。Rouge 指標值。

| JSON 表示法 |
|---|
| ``` { "rougeMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#RougeMetricValue`) } ] } ``` |

## FluencyResult

fluency 結果的規格。
欄位 `explanation` `string` 僅供輸出。fluency 分數的說明。
`score` `number` 僅供輸出。Fluency 分數。
`confidence` `number` 僅供輸出。fluency 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## CoherenceResult

coherence 結果的規格。
欄位 `explanation` `string` 僅供輸出。coherence 分數的說明。
`score` `number` 僅供輸出。Coherence 分數。
`confidence` `number` 僅供輸出。coherence 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SafetyResult

safety 結果的規格。
欄位 `explanation` `string` 僅供輸出。safety 分數的說明。
`score` `number` 僅供輸出。Safety 分數。
`confidence` `number` 僅供輸出。safety 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## GroundednessResult

groundedness 結果的規格。
欄位 `explanation` `string` 僅供輸出。groundedness 分數的說明。
`score` `number` 僅供輸出。Groundedness 分數。
`confidence` `number` 僅供輸出。groundedness 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## FulfillmentResult

fulfillment 結果的規格。
欄位 `explanation` `string` 僅供輸出。fulfillment 分數的說明。
`score` `number` 僅供輸出。Fulfillment 分數。
`confidence` `number` 僅供輸出。fulfillment 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SummarizationQualityResult

summarization quality 結果的規格。
欄位 `explanation` `string` 僅供輸出。summarization quality 分數的說明。
`score` `number` 僅供輸出。Summarization Quality 分數。
`confidence` `number` 僅供輸出。summarization quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## PairwiseSummarizationQualityResult

pairwise summarization quality 結果的規格。
欄位 `pairwiseChoice` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseChoice`)`` 僅供輸出。成對摘要預測的選擇。
`explanation` `string` 僅供輸出。summarization quality 分數的說明。
`confidence` `number` 僅供輸出。summarization quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseChoice`), "explanation": string, "confidence": number } ``` |

## SummarizationHelpfulnessResult

summarization helpfulness 結果的規格。
欄位 `explanation` `string` 僅供輸出。summarization helpfulness 分數的說明。
`score` `number` 僅供輸出。Summarization Helpfulness 分數。
`confidence` `number` 僅供輸出。summarization helpfulness 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## SummarizationVerbosityResult

summarization verbosity 結果的規格。
欄位 `explanation` `string` 僅供輸出。summarization verbosity 分數的說明。
`score` `number` 僅供輸出。Summarization Verbosity 分數。
`confidence` `number` 僅供輸出。summarization verbosity 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringQualityResult

question answering quality 結果的規格。
欄位 `explanation` `string` 僅供輸出。question answering quality 分數的說明。
`score` `number` 僅供輸出。Question Answering Quality 分數。
`confidence` `number` 僅供輸出。question answering quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## PairwiseQuestionAnsweringQualityResult

pairwise question answering quality 結果的規格。
欄位 `pairwiseChoice` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseChoice`)`` 僅供輸出。成對問答預測的選擇。
`explanation` `string` 僅供輸出。question answering quality 分數的說明。
`confidence` `number` 僅供輸出。question answering quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#PairwiseChoice`), "explanation": string, "confidence": number } ``` |

## QuestionAnsweringRelevanceResult

question answering relevance 結果的規格。
欄位 `explanation` `string` 僅供輸出。question answering relevance 分數的說明。
`score` `number` 僅供輸出。Question Answering Relevance 分數。
`confidence` `number` 僅供輸出。question answering relevance 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringHelpfulnessResult

question answering helpfulness 結果的規格。
欄位 `explanation` `string` 僅供輸出。question answering helpfulness 分數的說明。
`score` `number` 僅供輸出。Question Answering Helpfulness 分數。
`confidence` `number` 僅供輸出。question answering helpfulness 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## QuestionAnsweringCorrectnessResult

question answering correctness 結果的規格。
欄位 `explanation` `string` 僅供輸出。question answering correctness 分數的說明。
`score` `number` 僅供輸出。Question Answering Correctness 分數。
`confidence` `number` 僅供輸出。question answering correctness 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "score": number, "confidence": number } ``` |

## ToolCallValidResults

tool call valid 指標的結果。
欄位 `toolCallValidMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidMetricValue`)`` 僅供輸出。Tool call valid 指標值。

| JSON 表示法 |
|---|
| ``` { "toolCallValidMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolCallValidMetricValue`) } ] } ``` |

## ToolCallValidMetricValue

單一執行個體的 Tool call valid 指標值。
欄位 `score` `number` 僅供輸出。Tool call valid 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolNameMatchResults

tool name match 指標的結果。
欄位 `toolNameMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchMetricValue`)`` 僅供輸出。Tool name match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolNameMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolNameMatchMetricValue`) } ] } ``` |

## ToolNameMatchMetricValue

單一執行個體的 Tool name match 指標值。
欄位 `score` `number` 僅供輸出。Tool name match 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolParameterKeyMatchResults

tool parameter key match 指標的結果。
欄位 `toolParameterKeyMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchMetricValue`)`` 僅供輸出。Tool parameter key match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolParameterKeyMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKeyMatchMetricValue`) } ] } ``` |

## ToolParameterKeyMatchMetricValue

單一執行個體的 Tool parameter key match 指標值。
欄位 `score` `number` 僅供輸出。Tool parameter key match 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolParameterKVMatchResults

tool parameter key value match 指標的結果。
欄位 `toolParameterKvMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchMetricValue`)`` 僅供輸出。Tool parameter key value match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolParameterKvMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#ToolParameterKVMatchMetricValue`) } ] } ``` |

## ToolParameterKVMatchMetricValue

單一執行個體的 Tool parameter key value match 指標值。
欄位 `score` `number` 僅供輸出。Tool parameter key value match 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## CometResult

Comet 結果的規格——使用規格中指定的版本，計算指定執行個體的 Comet 分數。
欄位 `score` `number` 僅供輸出。Comet 分數。範圍取決於版本。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## MetricxResult

MetricX 結果的規格——使用規格中指定的版本，計算指定執行個體的 MetricX 分數。
欄位 `score` `number` 僅供輸出。MetricX 分數。範圍取決於版本。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryExactMatchResults

TrajectoryExactMatch 指標的結果。
欄位 `trajectoryExactMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchMetricValue`)`` 僅供輸出。TrajectoryExactMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryExactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryExactMatchMetricValue`) } ] } ``` |

## TrajectoryExactMatchMetricValue

單一執行個體的 TrajectoryExactMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryExactMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryInOrderMatchResults

TrajectoryInOrderMatch 指標的結果。
欄位 `trajectoryInOrderMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchMetricValue`)`` 僅供輸出。TrajectoryInOrderMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryInOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryInOrderMatchMetricValue`) } ] } ``` |

## TrajectoryInOrderMatchMetricValue

單一執行個體的 TrajectoryInOrderMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryInOrderMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryAnyOrderMatchResults

TrajectoryAnyOrderMatch 指標的結果。
欄位 `trajectoryAnyOrderMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchMetricValue`)`` 僅供輸出。TrajectoryAnyOrderMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryAnyOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchMetricValue`) } ] } ``` |

## TrajectoryAnyOrderMatchMetricValue

單一執行個體的 TrajectoryAnyOrderMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryAnyOrderMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryPrecisionResults

TrajectoryPrecision 指標的結果。
欄位 `trajectoryPrecisionMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionMetricValue`)`` 僅供輸出。TrajectoryPrecision 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryPrecisionMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryPrecisionMetricValue`) } ] } ``` |

## TrajectoryPrecisionMetricValue

單一執行個體的 TrajectoryPrecision 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryPrecision 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryRecallResults

TrajectoryRecall 指標的結果。
欄位 `trajectoryRecallMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallMetricValue`)`` 僅供輸出。TrajectoryRecall 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryRecallMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectoryRecallMetricValue`) } ] } ``` |

## TrajectoryRecallMetricValue

單一執行個體的 TrajectoryRecall 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryRecall 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectorySingleToolUseResults

TrajectorySingleToolUse 指標的結果。
欄位 `trajectorySingleToolUseMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseMetricValue`)`` 僅供輸出。TrajectorySingleToolUse 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectorySingleToolUseMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/evaluateInstances#TrajectorySingleToolUseMetricValue`) } ] } ``` |

## TrajectorySingleToolUseMetricValue

單一執行個體的 TrajectorySingleToolUse 指標值。
欄位 `score` `number` 僅供輸出。TrajectorySingleToolUse 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## MetricResult

單一執行個體上單一指標的結果。
欄位 `score` `number` 僅供輸出。 該指標的分數。請參閱各指標的文件以瞭解分數的含義。
`explanation` `string` 僅供輸出。 指標結果的說明。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。 指標結果的錯誤狀態。

| JSON 表示法 |
|---|
| ``` { "score": number, "explanation": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |