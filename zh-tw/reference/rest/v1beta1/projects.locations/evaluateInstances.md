---
title: "方法：projects.locations.evaluateInstances"
original_title: "Method: projects.locations.evaluateInstances"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**： projects.locations.evaluateInstances

根據指定的指標評估執行個體。

### 端點

post `https://{service-endpoint}/v1beta1/{location}:evaluateInstances`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。 要評估執行個體的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`)`` 用於評估的指標。目前我們僅支援評估單一指標。若提供多個指標，僅會評估第一個指標。
`metricSources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#MetricSource`)`` 選填。 用於評估的指標（內嵌或已註冊）。目前我們僅支援評估單一指標。若提供多個指標，僅會評估第一個指標。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#EvaluationInstance`)`` 要評估的執行個體。
`autoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 選填。 用於評估的 Autorater 設定。不適用於預先定義的指標（PredefinedMetricSpec）；伺服器會為預先定義的指標使用自己的模型設定，並忽略此欄位。
`metric_inputs` `Union type` 用於評估的執行個體與規格 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `exactMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ExactMatchInput`)`` 自動指標執行個體。exact match 指標的執行個體與指標規格。
`bleuInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#BleuInput`)`` bleu 指標的執行個體與指標規格。
`rougeInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RougeInput`)`` rouge 指標的執行個體與指標規格。
`fluencyInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencyInput`)`` LLM 指標執行個體。一般文字產生指標，適用於其他類別。fluency 指標的輸入。
`coherenceInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceInput`)`` coherence 指標的輸入。
`safetyInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetyInput`)`` safety 指標的輸入。
`groundednessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessInput`)`` groundedness 指標的輸入。
`fulfillmentInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentInput`)`` fulfillment 指標的輸入。
`summarizationQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualityInput`)`` summarization quality 指標的輸入。
`pairwiseSummarizationQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInput`)`` pairwise summarization quality 指標的輸入。
`summarizationHelpfulnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessInput`)`` summarization helpfulness 指標的輸入。
`summarizationVerbosityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbosityInput`)`` summarization verbosity 指標的輸入。
`questionAnsweringQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualityInput`)`` question answering quality 指標的輸入。
`pairwiseQuestionAnsweringQualityInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInput`)`` pairwise question answering quality 指標的輸入。
`questionAnsweringRelevanceInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInput`)`` question answering relevance 指標的輸入。
`questionAnsweringHelpfulnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInput`)`` question answering helpfulness 指標的輸入。
`questionAnsweringCorrectnessInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInput`)`` question answering correctness 指標的輸入。
`pointwiseMetricInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PointwiseMetricInput`)`` pointwise 指標的輸入。
`pairwiseMetricInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseMetricInput`)`` pairwise 指標的輸入。
`toolCallValidInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidInput`)`` 工具呼叫指標執行個體。tool call valid 指標的輸入。
`toolNameMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchInput`)`` tool name match 指標的輸入。
`toolParameterKeyMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchInput`)`` tool parameter key match 指標的輸入。
`toolParameterKvMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchInput`)`` tool parameter key value match 指標的輸入。
`cometInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometInput`)`` 翻譯指標。Comet 指標的輸入。
`metricxInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxInput`)`` Metricx 指標的輸入。
`trajectoryExactMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchInput`)`` trajectory exact match 指標的輸入。
`trajectoryInOrderMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInput`)`` trajectory in order match 指標的輸入。
`trajectoryAnyOrderMatchInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInput`)`` trajectory match any order 指標的輸入。
`trajectoryPrecisionInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionInput`)`` trajectory precision 指標的輸入。
`trajectoryRecallInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallInput`)`` trajectory recall 指標的輸入。
`trajectorySingleToolUseInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseInput`)`` trajectory single tool use 指標的輸入。
`rubricBasedInstructionFollowingInput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingInput`)`` Rubric Based Instruction Following 指標。
互斥欄位清單結束。

### 回應主體

EvaluationService.EvaluateInstances 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `metricResults[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricResult`)`` 每個執行個體的指標結果。指標結果的順序保證與請求中執行個體的順序相同。
`evaluation_results` `Union type` 評估結果將以 EvaluationRequest.instances 中呈現的相同順序提供。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `exactMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ExactMatchResults`)`` 自動指標評估結果。exact match 指標的結果。
`bleuResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#BleuResults`)`` bleu 指標的結果。
`rougeResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RougeResults`)`` rouge 指標的結果。
`fluencyResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencyResult`)`` LLM 指標評估結果。一般文字產生指標，適用於其他類別。fluency 指標的結果。
`coherenceResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceResult`)`` coherence 指標的結果。
`safetyResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetyResult`)`` safety 指標的結果。
`groundednessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessResult`)`` groundedness 指標的結果。
`fulfillmentResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentResult`)`` fulfillment 指標的結果。
`summarizationQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualityResult`)`` 僅摘要指標。summarization quality 指標的結果。
`pairwiseSummarizationQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualityResult`)`` pairwise summarization quality 指標的結果。
`summarizationHelpfulnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessResult`)`` summarization helpfulness 指標的結果。
`summarizationVerbosityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbosityResult`)`` summarization verbosity 指標的結果。
`questionAnsweringQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualityResult`)`` 僅問答指標。question answering quality 指標的結果。
`pairwiseQuestionAnsweringQualityResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityResult`)`` pairwise question answering quality 指標的結果。
`questionAnsweringRelevanceResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceResult`)`` question answering relevance 指標的結果。
`questionAnsweringHelpfulnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessResult`)`` question answering helpfulness 指標的結果。
`questionAnsweringCorrectnessResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessResult`)`` question answering correctness 指標的結果。
`pointwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PointwiseMetricResult`)`` 通用指標。pointwise 指標的結果。
`pairwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseMetricResult`)`` pairwise 指標的結果。
`toolCallValidResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidResults`)`` 工具呼叫指標。tool call valid 指標的結果。
`toolNameMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchResults`)`` tool name match 指標的結果。
`toolParameterKeyMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchResults`)`` tool parameter key match 指標的結果。
`toolParameterKvMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchResults`)`` tool parameter key value match 指標的結果。
`cometResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometResult`)`` 翻譯指標。Comet 指標的結果。
`metricxResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxResult`)`` Metricx 指標的結果。
`trajectoryExactMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchResults`)`` trajectory exact match 指標的結果。
`trajectoryInOrderMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchResults`)`` trajectory in order match 指標的結果。
`trajectoryAnyOrderMatchResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchResults`)`` trajectory any order match 指標的結果。
`trajectoryPrecisionResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionResults`)`` trajectory precision 指標的結果。
`trajectoryRecallResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallResults`)`` trajectory recall 指標的結果。
`trajectorySingleToolUseResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseResults`)`` trajectory single tool use 指標的結果。
`rubricBasedInstructionFollowingResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingResult`)`` rubric based instruction following 指標的結果。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "metricResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricResult`) } ], // evaluation_results "exactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ExactMatchResults`) }, "bleuResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#BleuResults`) }, "rougeResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RougeResults`) }, "fluencyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencyResult`) }, "coherenceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceResult`) }, "safetyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetyResult`) }, "groundednessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessResult`) }, "fulfillmentResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentResult`) }, "summarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualityResult`) }, "pairwiseSummarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualityResult`) }, "summarizationHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessResult`) }, "summarizationVerbosityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbosityResult`) }, "questionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualityResult`) }, "pairwiseQuestionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityResult`) }, "questionAnsweringRelevanceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceResult`) }, "questionAnsweringHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessResult`) }, "questionAnsweringCorrectnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessResult`) }, "pointwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PointwiseMetricResult`) }, "pairwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseMetricResult`) }, "toolCallValidResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidResults`) }, "toolNameMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchResults`) }, "toolParameterKeyMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchResults`) }, "toolParameterKvMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchResults`) }, "cometResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometResult`) }, "metricxResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxResult`) }, "trajectoryExactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchResults`) }, "trajectoryInOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchResults`) }, "trajectoryAnyOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchResults`) }, "trajectoryPrecisionResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionResults`) }, "trajectoryRecallResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallResults`) }, "trajectorySingleToolUseResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseResults`) }, "rubricBasedInstructionFollowingResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingResult`) } // Union type } ``` |

### IAM 權限

在 `location` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.locations.evaluateInstances`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ExactMatchInput

exact match 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ExactMatchSpec`)`` 必填。 exact match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ExactMatchInstance`)`` 必填。 重複的 exact match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ExactMatchInstance`) } ] } ``` |

## ExactMatchInstance

exact match 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## BleuInput

bleu 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#BleuSpec`)`` 必填。 bleu score 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#BleuInstance`)`` 必填。 重複的 bleu 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#BleuSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#BleuInstance`) } ] } ``` |

## BleuInstance

bleu 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## RougeInput

rouge 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RougeSpec`)`` 必填。 rouge score 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RougeInstance`)`` 必填。 重複的 rouge 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RougeSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RougeInstance`) } ] } ``` |

## RougeInstance

rouge 執行個體的規格。
欄位 `prediction` `string` 必填。 受評模型的輸出。
`reference` `string` 必填。 用來與預測結果比較的標準答案。

| JSON 表示法 |
|---|
| ``` { "prediction": string, "reference": string } ``` |

## FluencyInput

fluency 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencySpec`)`` 必填。 fluency score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencyInstance`)`` 必填。 Fluency 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FluencyInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceSpec`)`` 必填。 coherence score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceInstance`)`` 必填。 Coherence 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CoherenceInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetySpec`)`` 必填。 safety 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetyInstance`)`` 必填。 Safety 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SafetyInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessSpec`)`` 必填。 groundedness 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessInstance`)`` 必填。 Groundedness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#GroundednessInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentSpec`)`` 必填。 fulfillment score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentInstance`)`` 必填。 Fulfillment 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#FulfillmentInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualitySpec`)`` 必填。 summarization quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualityInstance`)`` 必填。 Summarization quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationQualityInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualitySpec`)`` 必填。 pairwise summarization quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInstance`)`` 必填。 Pairwise summarization quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseSummarizationQualityInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessSpec`)`` 必填。 summarization helpfulness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessInstance`)`` 必填。 Summarization helpfulness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationHelpfulnessInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbositySpec`)`` 必填。 summarization verbosity score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbosityInstance`)`` 必填。 Summarization verbosity 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbositySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#SummarizationVerbosityInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualitySpec`)`` 必填。 question answering quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualityInstance`)`` 必填。 Question answering quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringQualityInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualitySpec`)`` 必填。 pairwise question answering quality score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInstance`)`` 必填。 Pairwise question answering quality 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseQuestionAnsweringQualityInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceSpec`)`` 必填。 question answering relevance score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInstance`)`` 必填。 Question answering relevance 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringRelevanceInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessSpec`)`` 必填。 question answering helpfulness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInstance`)`` 必填。 Question answering helpfulness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringHelpfulnessInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessSpec`)`` 必填。 question answering correctness score 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInstance`)`` 必填。 Question answering correctness 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#QuestionAnsweringCorrectnessInstance`) } } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PointwiseMetricSpec`)`` 必填。 pointwise 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PointwiseMetricInstance`)`` 必填。 Pointwise metric 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PointwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PointwiseMetricInstance`) } } ``` |

## PointwiseMetricInstance

pointwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。
欄位 `instance` `Union type` pointwise metric 的執行個體。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `jsonInstance` `string` 以 JSON 字串指定的執行個體。jsonInstance 中應有字串鍵值對，以渲染 PointwiseMetricSpec.instance_prompt_template。
`contentMapInstance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // instance "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ContentMap`) } // Union type } ``` |

## ContentMap

指標提示範本中預留位置與模型輸入內容的對應。
欄位 `values` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Contents`))`` 選填。 預留位置與內容的對應。

| JSON 表示法 |
|---|
| ``` { "values": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Contents`) }, ... } } ``` |

## Contents

重複的 Content 型別。
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。 重複的內容。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ] } ``` |

## PairwiseMetricInput

pairwise 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PairwiseMetricSpec`)`` 必填。 pairwise 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseMetricInstance`)`` 必填。 Pairwise metric 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PairwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#PairwiseMetricInstance`) } } ``` |

## PairwiseMetricInstance

pairwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。
欄位 `instance` `Union type` pairwise metric 的執行個體。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `jsonInstance` `string` 以 JSON 字串指定的執行個體。jsonInstance 中應有字串鍵值對，以渲染 PairwiseMetricSpec.instance_prompt_template。
`contentMapInstance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // instance "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ContentMap`) } // Union type } ``` |

## ToolCallValidInput

tool call valid 指標的輸入。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidSpec`)`` 必填。 tool call valid 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidInstance`)`` 必填。 重複的 tool call valid 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidInstance`) } ] } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchSpec`)`` 必填。 tool name match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchInstance`)`` 必填。 重複的 tool name match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchInstance`) } ] } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchSpec`)`` 必填。 tool parameter key match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchInstance`)`` 必填。 重複的 tool parameter key match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchInstance`) } ] } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchSpec`)`` 必填。 tool parameter key value match 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchInstance`)`` 必填。 重複的 tool parameter key value match 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchInstance`) } ] } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometSpec`)`` 必填。 comet 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometInstance`)`` 必填。 Comet 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometInstance`) } } ``` |

## CometSpec

Comet 指標的規格。
欄位 `sourceLanguage` `string` 選填。 BCP-47 格式的來源語言。
`targetLanguage` `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。
`version` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometVersion`)`` 必填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, "version": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#CometVersion`) } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxSpec`)`` 必填。 Metricx 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxInstance`)`` 必填。 Metricx 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxInstance`) } } ``` |

## MetricxSpec

MetricX 指標的規格。
欄位 `sourceLanguage` `string` 選填。 BCP-47 格式的來源語言。
`targetLanguage` `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。
`version` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxVersion`)`` 必填。 要用於評估的版本。

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, "version": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MetricxVersion`) } ``` |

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
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchSpec`)`` 必填。 TrajectoryExactMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchInstance`)`` 必填。 重複的 TrajectoryExactMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchInstance`) } ] } ``` |

## TrajectoryExactMatchSpec

這個型別沒有欄位。
TrajectoryExactMatch 指標的規格——若參照軌跡中的工具呼叫與預測軌跡完全相符，回傳 1，否則回傳 0。

## TrajectoryExactMatchInstance

TrajectoryExactMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## Trajectory

軌跡的規格。
欄位 `toolCalls[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCall`)`` 必填。 軌跡中的工具呼叫。

| JSON 表示法 |
|---|
| ``` { "toolCalls": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCall`) } ] } ``` |

## ToolCall

工具呼叫的規格。
欄位 `toolName` `string` 必填。 工具名稱的規格
`toolInput` `string` 選填。 工具輸入的規格

| JSON 表示法 |
|---|
| ``` { "toolName": string, "toolInput": string } ``` |

## TrajectoryInOrderMatchInput

TrajectoryInOrderMatch 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchSpec`)`` 必填。 TrajectoryInOrderMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInstance`)`` 必填。 重複的 TrajectoryInOrderMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchInstance`) } ] } ``` |

## TrajectoryInOrderMatchSpec

這個型別沒有欄位。
TrajectoryInOrderMatch 指標的規格——若參照軌跡中的工具呼叫以相同順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryInOrderMatchInstance

TrajectoryInOrderMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryAnyOrderMatchInput

TrajectoryAnyOrderMatch 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchSpec`)`` 必填。 TrajectoryAnyOrderMatch 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInstance`)`` 必填。 重複的 TrajectoryAnyOrderMatch 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchInstance`) } ] } ``` |

## TrajectoryAnyOrderMatchSpec

這個型別沒有欄位。
TrajectoryAnyOrderMatch 指標的規格——若參照軌跡中的所有工具呼叫以任意順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryAnyOrderMatchInstance

TrajectoryAnyOrderMatch 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryPrecisionInput

TrajectoryPrecision 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionSpec`)`` 必填。 TrajectoryPrecision 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionInstance`)`` 必填。 重複的 TrajectoryPrecision 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionInstance`) } ] } ``` |

## TrajectoryPrecisionSpec

這個型別沒有欄位。
TrajectoryPrecision 指標的規格——根據個別工具呼叫的平均精確率回傳浮點數分數。

## TrajectoryPrecisionInstance

TrajectoryPrecision 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectoryRecallInput

TrajectoryRecall 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallSpec`)`` 必填。 TrajectoryRecall 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallInstance`)`` 必填。 重複的 TrajectoryRecall 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallInstance`) } ] } ``` |

## TrajectoryRecallSpec

這個型別沒有欄位。
TrajectoryRecall 指標的規格——根據個別工具呼叫的平均召回率回傳浮點數分數。

## TrajectoryRecallInstance

TrajectoryRecall 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。
`referenceTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 參照工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) }, "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## TrajectorySingleToolUseInput

TrajectorySingleToolUse 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseSpec`)`` 必填。 TrajectorySingleToolUse 指標的規格。
`instances[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseInstance`)`` 必填。 重複的 TrajectorySingleToolUse 執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseInstance`) } ] } ``` |

## TrajectorySingleToolUseSpec

TrajectorySingleToolUse 指標的規格——若工具出現在預測軌跡中，回傳 1，否則回傳 0。
欄位 `toolName` `string` 必填。 要在預測軌跡中檢查的工具名稱規格。

| JSON 表示法 |
|---|
| ``` { "toolName": string } ``` |

## TrajectorySingleToolUseInstance

TrajectorySingleToolUse 執行個體的規格。
欄位 `predictedTrajectory` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。

| JSON 表示法 |
|---|
| ``` { "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Trajectory`) } } ``` |

## RubricBasedInstructionFollowingInput

RubricBasedInstructionFollowing 指標的執行個體與指標規格。
欄位 `metricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingSpec`)`` 必填。 RubricBasedInstructionFollowing 指標的規格。
`instance` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingInstance`)`` 必填。 RubricBasedInstructionFollowing 指標的執行個體。

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricBasedInstructionFollowingInstance`) } } ``` |

## RubricBasedInstructionFollowingSpec

此類型沒有欄位。
RubricBasedInstructionFollowing 指標的規格 - 會傳回與評分標準對應的評分標準與判定結果，以及整體分數。

## RubricBasedInstructionFollowingInstance

RubricBasedInstructionFollowing 指標的執行個體 - 一個執行個體對應評估資料集中的一列。
欄位 `instance` `Union type` RubricBasedInstructionFollowing 指標的執行個體。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `jsonInstance` `string` 必填。 以 JSON 字串指定的執行個體。jsonInstance 中應為字串鍵值對，以便算繪 RubricBasedInstructionFollowing 提示詞範本。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // instance "jsonInstance": string // Union type } ``` |

## EvaluationInstance

要評估的單一執行個體。執行個體用於指定評估的輸入資料，從簡單的字串比較到複雜的多輪模型評估皆可
欄位 `prompt` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`)`` 選填。 用於填入指標提示詞範本中 `prompt` 預留位置的資料。
`rubricGroups` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricGroup`))`` 選填。 與提示詞相關聯的具名評分標準群組。用於以鍵參照評分標準的評分標準型評估。該鍵可代表版本、相關指標等。
`response` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`)`` 選填。 用於填入指標提示詞範本中 `response` 預留位置的資料。
`reference` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`)`` 選填。 用於填入指標提示詞範本中 `reference` 預留位置的資料。
`otherData` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MapInstance`)`` 選填。 用於依鍵填入預留位置的其他資料。若鍵與 EvaluationInstance 中的欄位衝突（例如 `prompt`），將以該欄位的值為優先，而非 otherData 中的值。
`agentData
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#DeprecatedAgentData`)``

> [!WARNING]
> 這個項目已淘汰！

選填。 已淘汰：請改用 `agentEvalData`。用於代理評估的資料。
`agentEvalData` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentData`)`` 選填。 用於代理評估的資料。

| JSON 表示法 |
|---|
| ``` { "prompt": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, "rubricGroups": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricGroup`) }, ... }, "response": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, "reference": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, "otherData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#MapInstance`) }, "agentData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#DeprecatedAgentData`) }, "agentEvalData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentData`) } } ``` |

## RubricGroup

一組評分標準，用於依據指標或版本將評分標準分組。
欄位 `groupId` `string` 該群組的唯一識別碼。
`displayName` `string` 該群組的人類可讀名稱。若用於顯示或選取，在指定情境中應保持唯一。範例： "Instruction Following V1", "Content Quality - Summarization Task".
`rubrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`)`` 屬於此群組的評分標準。

| JSON 表示法 |
|---|
| ``` { "groupId": string, "displayName": string, "rubrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`) } ] } ``` |

## MapInstance

以對應形式指定的執行個體資料。
欄位 `mapInstance` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`))`` 選填。 執行個體資料的對應。

| JSON 表示法 |
|---|
| ``` { "mapInstance": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, ... } } ``` |

## DeprecatedAgentData

> [!WARNING]
> 這個項目已淘汰！

已淘汰：請改用 `agentEvalData`。包含代理評估專用的資料。
欄位 `agents` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig`))`` 選填。 靜態代理設定。此對應定義代理系統的圖形結構。鍵：agentId（與事件中 `author` 欄位相符）。值：代理的靜態設定（工具、指示、子代理）。
`turns[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ConversationTurn`)`` 選填。 按時間順序排列的對話回合清單。每個回合代表一個邏輯執行週期（例如：使用者輸入 -\> 代理回應）。
`developerInstruction
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`)``

> [!WARNING]
> 這個項目已淘汰！

選填。 已淘汰：請改用 `agents.developer_instruction` 或 `turns.events.active_instruction`。包含開發者給代理之指示的欄位。
`agentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig`)`` 選填。 已淘汰：請改用 `agentEvalData`。代理設定。
`tools_data` `Union type` --- 以下為舊版欄位，即將淘汰。--- 已淘汰：請改用 `agents`。代理可用工具的資料。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `toolsText
(deprecated)` `string`

> [!WARNING]
> 這個項目已淘汰！

包含代理可用工具清單的 JSON 字串，附有名稱、說明、參數與必要參數等資訊。
`tools
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Tools`)``

> [!WARNING]
> 這個項目已淘汰！

工具清單。
互斥欄位清單結束。 `events_data` `Union type` 構成代理軌跡的函式呼叫與函式回應序列。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `events` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Events`)`` 事件清單。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "agents": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig`) }, ... }, "turns": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ConversationTurn`) } ], "developerInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData`) }, "agentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig`) }, // tools_data "toolsText": string, "tools": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Tools`) } // Union type // events_data "events": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#Events`) } // Union type } ``` |

## Tools

已淘汰：請改用 `agentEvalData`。代表代理的工具清單。
欄位 `tool[]
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)``

> [!WARNING]
> 這個項目已淘汰！

選填。 工具清單：每個工具可有多個函式宣告。

| JSON 表示法 |
|---|
| ``` { "tool": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ] } ``` |

## Events

代表代理的事件清單。
欄位 `event[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。 事件清單。

| JSON 表示法 |
|---|
| ``` { "event": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ] } ``` |

## ConversationTurn

代表對話中的單一回合／呼叫。
欄位 `turnId` `string` 選填。 該回合的唯一識別碼。可用於跨系統參照特定回合。
`events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentEvent`)`` 選填。 此回合期間發生的事件清單。
`turnIndex` `integer` 必填。 該回合在對話序列中以 0 為起始的索引。

| JSON 表示法 |
|---|
| ``` { "turnId": string, "events": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentEvent`) } ], "turnIndex": integer } ``` |

## AgentEvent

執行追蹤中的單一事件。
欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 事件的內容（例如文字回應、工具呼叫、工具回應）。
`eventTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 事件發生的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`stateDelta` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 此事件造成的工作階段狀態變更。這是事件修改或新增之欄位的鍵值對應。
`activeTools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。 此事件發生時代理處於作用中／可用的工具清單。若已設定，此清單會覆寫 `AgentConfig.tools`。
`author` `string` 必填。 產生此事件的代理或實體 ID。

| JSON 表示法 |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) }, "eventTime": string, "stateDelta": { object }, "activeTools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ], "author": string } ``` |

## AgentData

代表多輪代理評估專用的資料。
欄位 `agents` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentConfig`))`` 選填。 包含系統中每個代理之靜態設定的對應。鍵：agentId（與事件中 `author` 欄位相符）。值：代理的靜態設定。
`turns[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ConversationTurn_1`)`` 選填。 按時間順序排列的對話回合清單。每個回合代表一個邏輯執行週期（例如：使用者輸入 -\> 代理回應）。

| JSON 表示法 |
|---|
| ``` { "agents": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentConfig`) }, ... }, "turns": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ConversationTurn_1`) } ] } ``` |

## AgentConfig

代表代理的設定。
欄位 `agentType` `string` 選填。 代理的類型或類別（例如 "LlmAgent"、"RouterAgent"、"ToolUseAgent"）。有助於 Autorater 瞭解代理的預期行為。
`description` `string` 選填。 代理角色與職責的高層次說明。對於評估代理是否正確轉送任務至關重要。
`instruction` `string` 選填。 為 LLM 模型提供指示，引導代理的行為。可以是靜態或動態。動態指示可包含預留位置（例如 {variableName}），將在執行階段使用 `AgentEvent.state_delta` 欄位解析。
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。 此代理可用的工具清單。
`subAgents[]` `string` 選填。 此代理可委派的有效代理 ID 清單。這定義了多代理系統圖形拓撲中的有向邊。
`agentId` `string` 必填。 代理的唯一識別碼。此 ID 用於參照此代理，例如用於 AgentEvent.author 或 `subAgents` 欄位中。在 `agents` 對應中必須保持唯一。

| JSON 表示法 |
|---|
| ``` { "agentType": string, "description": string, "instruction": string, "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ], "subAgents": [ string ], "agentId": string } ``` |

## ConversationTurn

代表對話中的單一回合／呼叫。
欄位 `turnId` `string` 選填。 該回合的唯一識別碼。可用於跨系統參照特定回合。
`events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentEvent_1`)`` 選填。 此回合期間發生的事件清單。
`turnIndex` `integer` 必填。 該回合在對話序列中以 0 為起始的索引。

| JSON 表示法 |
|---|
| ``` { "turnId": string, "events": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#AgentEvent_1`) } ], "turnIndex": integer } ``` |

## AgentEvent

代表執行追蹤中的單一事件。
欄位 `eventTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。 事件發生的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`stateDelta` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 此事件造成的工作階段狀態變更。這是事件修改或新增之欄位的鍵值對應。
`activeTools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。 此事件發生時代理處於作用中／可用的工具清單。若已設定，此清單會覆寫 `AgentConfig.tools`。
`author` `string` 必填。 產生此事件的代理或實體 ID。請使用 "user" 表示由終端使用者產生的事件。
`content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 事件的內容（例如文字回應、工具呼叫、工具回應）。

| JSON 表示法 |
|---|
| ``` { "eventTime": string, "stateDelta": { object }, "activeTools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ], "author": string, "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } } ``` |

## ExactMatchResults

exact match 指標的結果。
欄位 `exactMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchMetricValue`)`` 僅供輸出。Exact match 指標值。

| JSON 表示法 |
|---|
| ``` { "exactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchMetricValue`) } ] } ``` |

## BleuResults

bleu 指標的結果。
欄位 `bleuMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#BleuMetricValue`)`` 僅供輸出。Bleu 指標值。

| JSON 表示法 |
|---|
| ``` { "bleuMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#BleuMetricValue`) } ] } ``` |

## RougeResults

rouge 指標的結果。
欄位 `rougeMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RougeMetricValue`)`` 僅供輸出。Rouge 指標值。

| JSON 表示法 |
|---|
| ``` { "rougeMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RougeMetricValue`) } ] } ``` |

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
欄位 `pairwiseChoice` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`)`` 僅供輸出。成對摘要預測的選擇。
`explanation` `string` 僅供輸出。summarization quality 分數的說明。
`confidence` `number` 僅供輸出。summarization quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`), "explanation": string, "confidence": number } ``` |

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
欄位 `pairwiseChoice` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`)`` 僅供輸出。成對問答預測的選擇。
`explanation` `string` 僅供輸出。question answering quality 分數的說明。
`confidence` `number` 僅供輸出。question answering quality 分數的信賴度。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`), "explanation": string, "confidence": number } ``` |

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
欄位 `toolCallValidMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidMetricValue`)`` 僅供輸出。Tool call valid 指標值。

| JSON 表示法 |
|---|
| ``` { "toolCallValidMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolCallValidMetricValue`) } ] } ``` |

## ToolCallValidMetricValue

單一執行個體的 Tool call valid 指標值。
欄位 `score` `number` 僅供輸出。Tool call valid 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolNameMatchResults

tool name match 指標的結果。
欄位 `toolNameMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchMetricValue`)`` 僅供輸出。Tool name match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolNameMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolNameMatchMetricValue`) } ] } ``` |

## ToolNameMatchMetricValue

單一執行個體的 Tool name match 指標值。
欄位 `score` `number` 僅供輸出。Tool name match 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolParameterKeyMatchResults

tool parameter key match 指標的結果。
欄位 `toolParameterKeyMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchMetricValue`)`` 僅供輸出。Tool parameter key match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolParameterKeyMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKeyMatchMetricValue`) } ] } ``` |

## ToolParameterKeyMatchMetricValue

單一執行個體的 Tool parameter key match 指標值。
欄位 `score` `number` 僅供輸出。Tool parameter key match 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## ToolParameterKVMatchResults

tool parameter key value match 指標的結果。
欄位 `toolParameterKvMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchMetricValue`)`` 僅供輸出。Tool parameter key value match 指標值。

| JSON 表示法 |
|---|
| ``` { "toolParameterKvMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#ToolParameterKVMatchMetricValue`) } ] } ``` |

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
欄位 `trajectoryExactMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchMetricValue`)`` 僅供輸出。TrajectoryExactMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryExactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryExactMatchMetricValue`) } ] } ``` |

## TrajectoryExactMatchMetricValue

單一執行個體的 TrajectoryExactMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryExactMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryInOrderMatchResults

TrajectoryInOrderMatch 指標的結果。
欄位 `trajectoryInOrderMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchMetricValue`)`` 僅供輸出。TrajectoryInOrderMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryInOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryInOrderMatchMetricValue`) } ] } ``` |

## TrajectoryInOrderMatchMetricValue

單一執行個體的 TrajectoryInOrderMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryInOrderMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryAnyOrderMatchResults

TrajectoryAnyOrderMatch 指標的結果。
欄位 `trajectoryAnyOrderMatchMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchMetricValue`)`` 僅供輸出。TrajectoryAnyOrderMatch 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryAnyOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryAnyOrderMatchMetricValue`) } ] } ``` |

## TrajectoryAnyOrderMatchMetricValue

單一執行個體的 TrajectoryAnyOrderMatch 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryAnyOrderMatch 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryPrecisionResults

TrajectoryPrecision 指標的結果。
欄位 `trajectoryPrecisionMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionMetricValue`)`` 僅供輸出。TrajectoryPrecision 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryPrecisionMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryPrecisionMetricValue`) } ] } ``` |

## TrajectoryPrecisionMetricValue

單一執行個體的 TrajectoryPrecision 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryPrecision 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectoryRecallResults

TrajectoryRecall 指標的結果。
欄位 `trajectoryRecallMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallMetricValue`)`` 僅供輸出。TrajectoryRecall 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectoryRecallMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectoryRecallMetricValue`) } ] } ``` |

## TrajectoryRecallMetricValue

單一執行個體的 TrajectoryRecall 指標值。
欄位 `score` `number` 僅供輸出。TrajectoryRecall 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## TrajectorySingleToolUseResults

TrajectorySingleToolUse 指標的結果。
欄位 `trajectorySingleToolUseMetricValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseMetricValue`)`` 僅供輸出。TrajectorySingleToolUse 指標值。

| JSON 表示法 |
|---|
| ``` { "trajectorySingleToolUseMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#TrajectorySingleToolUseMetricValue`) } ] } ``` |

## TrajectorySingleToolUseMetricValue

單一執行個體的 TrajectorySingleToolUse 指標值。
欄位 `score` `number` 僅供輸出。TrajectorySingleToolUse 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## RubricBasedInstructionFollowingResult

RubricBasedInstructionFollowing 指標的結果。
欄位 `rubricCritiqueResults[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricCritiqueResult`)`` 僅供輸出。 每個評分標準的評論結果清單。
`score` `number` 僅供輸出。 指令遵循的整體分數。

| JSON 表示法 |
|---|
| ``` { "rubricCritiqueResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricCritiqueResult`) } ], "score": number } ``` |

## RubricCritiqueResult

評分標準評論結果。
欄位 `rubric` `string` 僅供輸出。 要評估的評分標準。
`verdict` `boolean` 僅供輸出。 該評分標準的判定結果：若符合評分標準為 true，否則為 false。

| JSON 表示法 |
|---|
| ``` { "rubric": string, "verdict": boolean } ``` |

## MetricResult

單一執行個體上單一指標的結果。
欄位 `rubricVerdicts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricVerdict`)`` 僅供輸出。 針對評分標準型指標，每個評分標準的判定結果。
欄位 `score` `number` 僅供輸出。 該指標的分數。請參閱各指標的文件以瞭解分數的含義。
`explanation` `string` 僅供輸出。 指標結果的說明。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。 指標結果的錯誤狀態。

| JSON 表示法 |
|---|
| ``` { "rubricVerdicts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances#RubricVerdict`) } ], "score": number, "explanation": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |

## RubricVerdict

代表針對單一評分標準進行評估的判定結果。
欄位 `evaluatedRubric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`)`` 必填。 已評估的完整評分標準定義。儲存此定義可確保判定結果自成一體且易於理解，特別是在原始評分標準定義變更或動態產生的情況下。
`verdict` `boolean` 必填。 針對評分標準進行評估的結果，以布林值表示。`true` 表示「通過」，`false` 表示「未通過」。
`reasoning` `string` 選填。 針對判定結果的人類可讀推理或說明。可包含受評估內容中的具體範例或細節，以佐證該判定結果。

| JSON 表示法 |
|---|
| ``` { "evaluatedRubric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`) }, "verdict": boolean, "reasoning": string } ``` |