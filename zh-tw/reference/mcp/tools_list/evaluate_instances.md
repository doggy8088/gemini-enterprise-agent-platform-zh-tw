---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `evaluate_instances`

根據指定的指標評估執行個體。可用此工具，使用流暢度、連貫性、安全性等指標，對模型回應執行線上評估。

下列範例示範如何使用 `curl` 呼叫 `evaluate_instances` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "evaluate_instances", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

EvaluationService.EvaluateInstances 的請求訊息。

### EvaluateInstancesRequest

| JSON 表示法 |
|---|
| ``` { "location": string, "autoraterConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoraterConfig`) }, // Union field `metric_inputs` can be only one of the following: "exactMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExactMatchInput`) }, "bleuInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuInput`) }, "rougeInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeInput`) }, "fluencyInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencyInput`) }, "coherenceInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceInput`) }, "safetyInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetyInput`) }, "groundednessInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessInput`) }, "fulfillmentInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentInput`) }, "summarizationQualityInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualityInput`) }, "pairwiseSummarizationQualityInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualityInput`) }, "summarizationHelpfulnessInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessInput`) }, "summarizationVerbosityInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbosityInput`) }, "questionAnsweringQualityInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualityInput`) }, "pairwiseQuestionAnsweringQualityInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualityInput`) }, "questionAnsweringRelevanceInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceInput`) }, "questionAnsweringHelpfulnessInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessInput`) }, "questionAnsweringCorrectnessInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessInput`) }, "pointwiseMetricInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricInput`) }, "pairwiseMetricInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricInput`) }, "toolCallValidInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCallValidInput`) }, "toolNameMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolNameMatchInput`) }, "toolParameterKeyMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKeyMatchInput`) }, "toolParameterKvMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchInput`) }, "cometInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometInput`) }, "metricxInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxInput`) }, "trajectoryExactMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryExactMatchInput`) }, "trajectoryInOrderMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryInOrderMatchInput`) }, "trajectoryAnyOrderMatchInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryAnyOrderMatchInput`) }, "trajectoryPrecisionInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryPrecisionInput`) }, "trajectoryRecallInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryRecallInput`) }, "trajectorySingleToolUseInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseInput`) }, "rubricBasedInstructionFollowingInput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RubricBasedInstructionFollowingInput`) } // End of list of possible types for union field `metric_inputs`. } ``` |

| 欄位 ||
|---|---|
| `location` | `string` 必填。 要評估執行個體的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `autoraterConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoraterConfig`)`` 選填。 用於評估的 autorater 設定。 |
| Union field `metric_inputs`。 用於評估的執行個體與規格 `metric_inputs` 只能是下列其中一項： ||
| `exactMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExactMatchInput`)`` 自動指標執行個體。exact match 指標的執行個體與指標規格。 |
| `bleuInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuInput`)`` bleu 指標的執行個體與指標規格。 |
| `rougeInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeInput`)`` rouge 指標的執行個體與指標規格。 |
| `fluencyInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencyInput`)`` LLM 指標執行個體。一般文字產生指標，適用於其他類別。fluency 指標的輸入。 |
| `coherenceInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceInput`)`` coherence 指標的輸入。 |
| `safetyInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetyInput`)`` safety 指標的輸入。 |
| `groundednessInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessInput`)`` groundedness 指標的輸入。 |
| `fulfillmentInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentInput`)`` fulfillment 指標的輸入。 |
| `summarizationQualityInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualityInput`)`` summarization quality 指標的輸入。 |
| `pairwiseSummarizationQualityInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualityInput`)`` pairwise summarization quality 指標的輸入。 |
| `summarizationHelpfulnessInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessInput`)`` summarization helpfulness 指標的輸入。 |
| `summarizationVerbosityInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbosityInput`)`` summarization verbosity 指標的輸入。 |
| `questionAnsweringQualityInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualityInput`)`` question answering quality 指標的輸入。 |
| `pairwiseQuestionAnsweringQualityInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualityInput`)`` pairwise question answering quality 指標的輸入。 |
| `questionAnsweringRelevanceInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceInput`)`` question answering relevance 指標的輸入。 |
| `questionAnsweringHelpfulnessInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessInput`)`` question answering helpfulness 指標的輸入。 |
| `questionAnsweringCorrectnessInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessInput`)`` question answering correctness 指標的輸入。 |
| `pointwiseMetricInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricInput`)`` pointwise 指標的輸入。 |
| `pairwiseMetricInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricInput`)`` pairwise 指標的輸入。 |
| `toolCallValidInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCallValidInput`)`` 工具呼叫指標執行個體。tool call valid 指標的輸入。 |
| `toolNameMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolNameMatchInput`)`` tool name match 指標的輸入。 |
| `toolParameterKeyMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKeyMatchInput`)`` tool parameter key match 指標的輸入。 |
| `toolParameterKvMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchInput`)`` tool parameter key value match 指標的輸入。 |
| `cometInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometInput`)`` 翻譯指標。Comet 指標的輸入。 |
| `metricxInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxInput`)`` Metricx 指標的輸入。 |
| `trajectoryExactMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryExactMatchInput`)`` trajectory exact match 指標的輸入。 |
| `trajectoryInOrderMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryInOrderMatchInput`)`` trajectory in order match 指標的輸入。 |
| `trajectoryAnyOrderMatchInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryAnyOrderMatchInput`)`` trajectory match any order 指標的輸入。 |
| `trajectoryPrecisionInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryPrecisionInput`)`` trajectory precision 指標的輸入。 |
| `trajectoryRecallInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryRecallInput`)`` trajectory recall 指標的輸入。 |
| `trajectorySingleToolUseInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseInput`)`` trajectory single tool use 指標的輸入。 |
| `rubricBasedInstructionFollowingInput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RubricBasedInstructionFollowingInput`)`` Rubric Based Instruction Following 指標。 |

### ExactMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`ExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExactMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`ExactMatchSpec`)`` 必填。exact match 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExactMatchInstance`)`` 必填。重複的 exact match 執行個體。 |

### ExactMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### BleuInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuSpec`)`` 必填。bleu score 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.BleuInstance`)`` 必填。重複的 bleu 執行個體。 |

### BleuSpec

| JSON 表示法 |
|---|
| ``` { "useEffectiveOrder": boolean } ``` |

| 欄位 ||
|---|---|
| `useEffectiveOrder` | `boolean` 選填。 是否使用 use_effective_order 來計算 bleu 分數。 |

### BleuInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### RougeInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeSpec`)`` 必填。rouge score 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RougeInstance`)`` 必填。重複的 rouge 執行個體。 |

### RougeSpec

| JSON 表示法 |
|---|
| ``` { "rougeType": string, "useStemmer": boolean, "splitSummaries": boolean } ``` |

| 欄位 ||
|---|---|
| `rougeType` | `string` 選填。 支援的 rouge 類型包括 rougen\[1-9\]、rougeL 和 rougeLsum。 |
| `useStemmer` | `boolean` 選填。 是否使用 stemmer 來計算 rouge 分數。 |
| `splitSummaries` | `boolean` 選填。 是否在使用 rougeLsum 時分割摘要。 |

### RougeInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### FluencyInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencyInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencySpec`)`` 必填。fluency score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FluencyInstance`)`` 必填。Fluency 執行個體。 |

### FluencySpec

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

| 欄位 ||
|---|---|
| `version` | `integer` 選填。 要用於評估的版本。 |

### FluencyInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |

### CoherenceInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceSpec`)`` 必填。coherence score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CoherenceInstance`)`` 必填。Coherence 執行個體。 |

### CoherenceSpec

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

| 欄位 ||
|---|---|
| `version` | `integer` 選填。 要用於評估的版本。 |

### CoherenceInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |

### SafetyInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetyInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetySpec`)`` 必填。safety 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SafetyInstance`)`` 必填。Safety 執行個體。 |

### SafetySpec

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

| 欄位 ||
|---|---|
| `version` | `integer` 選填。 要用於評估的版本。 |

### SafetyInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |

### GroundednessInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessSpec`)`` 必填。groundedness 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GroundednessInstance`)`` 必填。Groundedness 執行個體。 |

### GroundednessSpec

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

| 欄位 ||
|---|---|
| `version` | `integer` 選填。 要用於評估的版本。 |

### GroundednessInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 內容中提供的背景資訊，用來與預測結果比較。 |

### FulfillmentInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentSpec`)`` 必填。fulfillment score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FulfillmentInstance`)`` 必填。Fulfillment 執行個體。 |

### FulfillmentSpec

| JSON 表示法 |
|---|
| ``` { "version": integer } ``` |

| 欄位 ||
|---|---|
| `version` | `integer` 選填。 要用於評估的版本。 |

### FulfillmentInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 用來與預測結果比較的推論指令提示詞。 |

### SummarizationQualityInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualityInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualitySpec`)`` 必填。summarization quality score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationQualityInstance`)`` 必填。Summarization quality 執行個體。 |

### SummarizationQualitySpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 summarization quality。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### SummarizationQualityInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 要摘要的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 LLM 摘要提示詞。 |

### PairwiseSummarizationQualityInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualityInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualitySpec`)`` 必填。pairwise summarization quality score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseSummarizationQualityInstance`)`` 必填。Pairwise summarization quality 執行個體。 |

### PairwiseSummarizationQualitySpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 pairwise summarization quality。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### PairwiseSummarizationQualityInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_baseline_prediction` can be only one of the following: "baselinePrediction": string // End of list of possible types for union field `_baseline_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 候選模型的輸出。 |
| Union field `_baseline_prediction`。  `_baseline_prediction` 只能是下列其中一項：||
| `baselinePrediction` | `string` 必填。 基準模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 要摘要的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 LLM 摘要提示詞。 |

### SummarizationHelpfulnessInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessSpec`)`` 必填。summarization helpfulness score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationHelpfulnessInstance`)`` 必填。Summarization helpfulness 執行個體。 |

### SummarizationHelpfulnessSpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 summarization helpfulness。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### SummarizationHelpfulnessInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 要摘要的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 選填。 LLM 摘要提示詞。 |

### SummarizationVerbosityInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbositySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbosityInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbositySpec`)`` 必填。summarization verbosity score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SummarizationVerbosityInstance`)`` 必填。Summarization verbosity 執行個體。 |

### SummarizationVerbositySpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 summarization verbosity。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### SummarizationVerbosityInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 要摘要的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 選填。 LLM 摘要提示詞。 |

### QuestionAnsweringQualityInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualityInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualitySpec`)`` 必填。question answering quality score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringQualityInstance`)`` 必填。Question answering quality 執行個體。 |

### QuestionAnsweringQualitySpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 question answering quality。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### QuestionAnsweringQualityInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 用來回答問題的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 LLM 問答提示詞。 |

### PairwiseQuestionAnsweringQualityInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualitySpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualityInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualitySpec`)`` 必填。pairwise question answering quality score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseQuestionAnsweringQualityInstance`)`` 必填。Pairwise question answering quality 執行個體。 |

### PairwiseQuestionAnsweringQualitySpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 question answering quality。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### PairwiseQuestionAnsweringQualityInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_baseline_prediction` can be only one of the following: "baselinePrediction": string // End of list of possible types for union field `_baseline_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 候選模型的輸出。 |
| Union field `_baseline_prediction`。  `_baseline_prediction` 只能是下列其中一項：||
| `baselinePrediction` | `string` 必填。 基準模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 必填。 用來回答問題的文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 LLM 問答提示詞。 |

### QuestionAnsweringRelevanceInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceSpec`)`` 必填。question answering relevance score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringRelevanceInstance`)`` 必填。Question answering relevance 執行個體。 |

### QuestionAnsweringRelevanceSpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 question answering relevance。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### QuestionAnsweringRelevanceInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 選填。 為回答問題而提供的上下文文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指令。 |

### QuestionAnsweringHelpfulnessInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessSpec`)`` 必填。question answering helpfulness score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringHelpfulnessInstance`)`` 必填。Question answering helpfulness 執行個體。 |

### QuestionAnsweringHelpfulnessSpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 question answering helpfulness。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### QuestionAnsweringHelpfulnessInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 選填。 為回答問題而提供的上下文文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指令。 |

### QuestionAnsweringCorrectnessInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessSpec`)`` 必填。question answering correctness score 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.QuestionAnsweringCorrectnessInstance`)`` 必填。Question answering correctness 執行個體。 |

### QuestionAnsweringCorrectnessSpec

| JSON 表示法 |
|---|
| ``` { "useReference": boolean, "version": integer } ``` |

| 欄位 ||
|---|---|
| `useReference` | `boolean` 選填。是否使用 instance.reference 來計算 question answering correctness。 |
| `version` | `integer` 選填。 要用於評估的版本。 |

### QuestionAnsweringCorrectnessInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_context` can be only one of the following: "context": string // End of list of possible types for union field `_context`. // Union field `_instruction` can be only one of the following: "instruction": string // End of list of possible types for union field `_instruction`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_context`。  `_context` 只能是下列其中一項：||
| `context` | `string` 選填。 為回答問題而提供的上下文文字。 |
| Union field `_instruction`。  `_instruction` 只能是下列其中一項：||
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指令。 |

### PointwiseMetricInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricSpec`)`` 必填。pointwise 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PointwiseMetricInstance`)`` 必填。Pointwise metric 執行個體。 |

### PointwiseMetricSpec

| JSON 表示法 |
|---|
| ``` { "customOutputFormatConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CustomOutputFormatConfig`) }, // Union field `_metric_prompt_template` can be only one of the following: "metricPromptTemplate": string // End of list of possible types for union field `_metric_prompt_template`. // Union field `_system_instruction` can be only one of the following: "systemInstruction": string // End of list of possible types for union field `_system_instruction`. } ``` |

| 欄位 ||
|---|---|
| `customOutputFormatConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CustomOutputFormatConfig`)`` 選填。 CustomOutputFormatConfig 可自訂指標輸出。根據預設，指標會傳回分數與說明。設定此設定後，預設輸出會由下列其中一項取代：- 原始輸出字串。- 根據使用者定義結構描述解析的輸出。如果選擇自訂格式，`score` 和 `explanation` 欄位在對應的指標結果中會是空的。 |
| Union field `_metric_prompt_template`。  `_metric_prompt_template` 只能是下列其中一項：||
| `metricPromptTemplate` | `string` 必填。pointwise 指標的指標提示詞範本。 |
| Union field `_system_instruction`。  `_system_instruction` 只能是下列其中一項：||
| `systemInstruction` | `string` 選填。pointwise 指標的系統指令。 |

### CustomOutputFormatConfig

| JSON 表示法 |
|---|
| ``` { // Union field `custom_output_format_config` can be only one of the following: "returnRawOutput": boolean // End of list of possible types for union field `custom_output_format_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `custom_output_format_config`。自訂輸出格式設定。 `custom_output_format_config` 只能是下列其中一項： ||
| `returnRawOutput` | `boolean` 選填。 是否傳回原始輸出。 |

### PointwiseMetricInstance

| JSON 表示法 |
|---|
| ``` { // Union field `instance` can be only one of the following: "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ContentMap`) } // End of list of possible types for union field `instance`. } ``` |

| 欄位 ||
|---|---|
| Union field `instance`。逐點指標的執行個體。 `instance` 只能是下列其中一項： ||
| `jsonInstance` | `string` 以 JSON 字串指定的執行個體。json_instance 中應有字串鍵值對，以渲染 PointwiseMetricSpec.instance_prompt_template。 |
| `contentMapInstance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊和 pdf 等。鍵是 metric 提示詞範本中的預留位置，值則是多模態內容。 |

### ContentMap

| JSON 表示法 |
|---|
| ``` { "values": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Contents`) }, ... } } ``` |

| 欄位 ||
|---|---|
| `values` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Contents`))`` 選填。 預留位置到內容的對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### ValuesEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Contents`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Contents`)`` |

### Contents

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`) } ] } ``` |

| 欄位 ||
|---|---|
| `contents[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Content`)`` 選填。 重複的內容。 |

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。如果未設定，服務預設會使用 'user'。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Part`)`` 必填。組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息至少必須有一個 `Part`。 |

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示 `part` 是否代表模型的思考過程或推理。 |
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。思考內容的不透明簽名，可在後續請求中重複使用。Base64 編碼的字串。 |
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MediaResolution`)`` 每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| Union field `data`。  `data` 只能是下列其中一項：||
| `text` | `string` 選填。 此部分的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會轉換為並傳送為 `**my-repo**`，由 IDE 代理傳送。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Blob`)`` 選填。此部分的內嵌資料內容。可用來在請求中加入圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FileData`)`` 選填。此部分的 URI 式資料。可用來加入來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionCall`)`` 選填。模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞給該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ExecutableCode`)`` 選填。模型產生的程式碼，預計會被執行。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CodeExecutionResult`)`` 選填。執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中一項：||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VideoMetadata`)`` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 形式呈現時，才應指定中繼資料。 |

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。函式呼叫的唯一 ID。如果已填入，用戶端會執行 `function_call`，並傳回具有相符 `id` 的回應。 |
| `name` | `string` 選填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 物件格式的函式參數與值。請參閱 `FunctionDeclaration.parameters`，瞭解參數詳細資料。 |
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。如果提供，代表以增量方式串流的引數／欄位。 |
| `willContinue` | `boolean` 選填。是否為 FunctionCall 的最後一部分。如果為 true，預期接著會有另一個針對目前 FunctionCall 的部分訊息。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中一項： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。此外也無法表示較大的 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。要串流之引數的 JSON Path (RFC 9535)。<https://datatracker.ietf.org/doc/html/rfc9535>。例如："$.foo.bar\[0\].data"。 |
| `willContinue` | `boolean` 選填。是否不是相同 json_path 的最後一部分。如果為 true，預期接著會有另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中一項：||
| `nullValue` | `null` 選填。代表 Null 值。 |
| `numberValue` | `number` 選填。代表雙精度浮點數值。 |
| `stringValue` | `string` 選填。代表字串值。 |
| `boolValue` | `boolean` 選填。代表布林值。 |

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "id": string, "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 選填。此回應所對應之函式呼叫的 ID。由用戶端填入，以與對應的函式呼叫 `id` 相符。 |
| `name` | `string` 必填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳細資料（如有）。如果未指定 "output" 和 "error" 索引鍵，則整個 "response" 會被視為函式輸出。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponsePart`)`` 選填。構成函式回應的有序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中一項：||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.FunctionResponseFileData`)`` URI 式資料。 |

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。URI。 |
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。`code` 的程式設計語言。 |
| `code` | `string` 必填。要執行的程式碼。 |

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行的結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `fps` | `number` 選填。傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0\]。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)`  時間範圍的有號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含端點）。注意：這些界限是根據以下算式得出：60 秒/分 \* 60 分/時 \* 24 時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。  `value` 只能是下列其中一項：||
| `level` | ``enum (`Level`)`` 指定媒體所用的 tokenization 品質。 |

### PairwiseMetricInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricSpec`)`` 必填。pairwise 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PairwiseMetricInstance`)`` 必填。Pairwise metric 執行個體。 |

### PairwiseMetricSpec

| JSON 表示法 |
|---|
| ``` { "candidateResponseFieldName": string, "baselineResponseFieldName": string, "customOutputFormatConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CustomOutputFormatConfig`) }, // Union field `_metric_prompt_template` can be only one of the following: "metricPromptTemplate": string // End of list of possible types for union field `_metric_prompt_template`. // Union field `_system_instruction` can be only one of the following: "systemInstruction": string // End of list of possible types for union field `_system_instruction`. } ``` |

| 欄位 ||
|---|---|
| `candidateResponseFieldName` | `string` 選填。 候選回應的欄位名稱。 |
| `baselineResponseFieldName` | `string` 選填。 基準回應的欄位名稱。 |
| `customOutputFormatConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CustomOutputFormatConfig`)`` 選填。 CustomOutputFormatConfig 可自訂指標輸出。設定此設定後，預設輸出會由原始輸出字串取代。 如果選擇自訂格式，`pairwise_choice` 和 `explanation` 欄位在對應的指標結果中會是空的。 |
| Union field `_metric_prompt_template`。  `_metric_prompt_template` 只能是下列其中一項：||
| `metricPromptTemplate` | `string` 必填。pairwise 指標的指標提示詞範本。 |
| Union field `_system_instruction`。  `_system_instruction` 只能是下列其中一項：||
| `systemInstruction` | `string` 選填。pairwise 指標的系統指令。 |

### PairwiseMetricInstance

| JSON 表示法 |
|---|
| ``` { // Union field `instance` can be only one of the following: "jsonInstance": string, "contentMapInstance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ContentMap`) } // End of list of possible types for union field `instance`. } ``` |

| 欄位 ||
|---|---|
| Union field `instance`。成對指標的執行個體。 `instance` 只能是下列其中一項： ||
| `jsonInstance` | `string` 以 JSON 字串指定的執行個體。json_instance 中應有字串鍵值對，以渲染 PairwiseMetricSpec.instance_prompt_template。 |
| `contentMapInstance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ContentMap`)`` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊和 pdf 等。鍵是 metric 提示詞範本中的預留位置，值則是多模態內容。 |

### ToolCallValidInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`ToolCallValidSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCallValidInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`ToolCallValidSpec`)`` 必填。tool call valid 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCallValidInstance`)`` 必填。重複的 tool call valid 執行個體。 |

### ToolCallValidInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### ToolNameMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`ToolNameMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolNameMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`ToolNameMatchSpec`)`` 必填。tool name match 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolNameMatchInstance`)`` 必填。重複的 tool name match 執行個體。 |

### ToolNameMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### ToolParameterKeyMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`ToolParameterKeyMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKeyMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`ToolParameterKeyMatchSpec`)`` 必填。tool parameter key match 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKeyMatchInstance`)`` 必填。重複的 tool parameter key match 執行個體。 |

### ToolParameterKeyMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### ToolParameterKVMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchSpec`)`` 必填。tool parameter key value match 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolParameterKVMatchInstance`)`` 必填。重複的 tool parameter key value match 執行個體。 |

### ToolParameterKVMatchSpec

| JSON 表示法 |
|---|
| ``` { "useStrictStringMatch": boolean } ``` |

| 欄位 ||
|---|---|
| `useStrictStringMatch` | `boolean` 選填。 是否對參數值使用 STRICT 字串比對。 |

### ToolParameterKVMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

### CometInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometSpec`)`` 必填。comet 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.CometInstance`)`` 必填。Comet 執行個體。 |

### CometSpec

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, // Union field `_version` can be only one of the following: "version": enum (`CometVersion`) // End of list of possible types for union field `_version`. } ``` |

| 欄位 ||
|---|---|
| `sourceLanguage` | `string` 選填。 BCP-47 格式的來源語言。 |
| `targetLanguage` | `string` 選填。 BCP-47 格式的目標語言。 涵蓋預測結果與參考內容。 |
| Union field `_version`。  `_version` 只能是下列其中一項：||
| `version` | ``enum (`CometVersion`)`` 必填。 要用於評估的版本。 |

### CometInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_source` can be only one of the following: "source": string // End of list of possible types for union field `_source`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_source`。  `_source` 只能是下列其中一項：||
| `source` | `string` 選填。 原始語言的來源文字。 |

### MetricxInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxSpec`)`` 必填。Metricx 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MetricxInstance`)`` 必填。Metricx 執行個體。 |

### MetricxSpec

| JSON 表示法 |
|---|
| ``` { "sourceLanguage": string, "targetLanguage": string, // Union field `_version` can be only one of the following: "version": enum (`MetricxVersion`) // End of list of possible types for union field `_version`. } ``` |

| 欄位 ||
|---|---|
| `sourceLanguage` | `string` 選填。 BCP-47 格式的來源語言。 |
| `targetLanguage` | `string` 選填。 BCP-47 格式的目標語言。 涵蓋預測結果與參考內容。 |
| Union field `_version`。  `_version` 只能是下列其中一項：||
| `version` | ``enum (`MetricxVersion`)`` 必填。 要用於評估的版本。 |

### MetricxInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_prediction` can be only one of the following: "prediction": string // End of list of possible types for union field `_prediction`. // Union field `_reference` can be only one of the following: "reference": string // End of list of possible types for union field `_reference`. // Union field `_source` can be only one of the following: "source": string // End of list of possible types for union field `_source`. } ``` |

| 欄位 ||
|---|---|
| Union field `_prediction`。  `_prediction` 只能是下列其中一項：||
| `prediction` | `string` 必填。 受評模型的輸出。 |
| Union field `_reference`。  `_reference` 只能是下列其中一項：||
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| Union field `_source`。  `_source` 只能是下列其中一項：||
| `source` | `string` 選填。 原始語言的來源文字。 |

### TrajectoryExactMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`TrajectoryExactMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryExactMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`TrajectoryExactMatchSpec`)`` 必填。TrajectoryExactMatch 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryExactMatchInstance`)`` 必填。Repeated TrajectoryExactMatch 執行個體。 |

### TrajectoryExactMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. // Union field `_reference_trajectory` can be only one of the following: "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_reference_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |
| Union field `_reference_trajectory`。  `_reference_trajectory` 只能是下列其中一項：||
| `referenceTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 參考工具呼叫軌跡的規格。 |

### Trajectory

| JSON 表示法 |
|---|
| ``` { "toolCalls": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCall`) } ] } ``` |

| 欄位 ||
|---|---|
| `toolCalls[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ToolCall`)`` 必填。 軌跡中的工具呼叫。 |

### ToolCall

| JSON 表示法 |
|---|
| ``` { // Union field `_tool_name` can be only one of the following: "toolName": string // End of list of possible types for union field `_tool_name`. // Union field `_tool_input` can be only one of the following: "toolInput": string // End of list of possible types for union field `_tool_input`. } ``` |

| 欄位 ||
|---|---|
| Union field `_tool_name`。  `_tool_name` 只能是下列其中一項：||
| `toolName` | `string` 必填。 工具名稱規格 |
| Union field `_tool_input`。  `_tool_input` 只能是下列其中一項：||
| `toolInput` | `string` 選填。 工具輸入的規格 |

### TrajectoryInOrderMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`TrajectoryInOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryInOrderMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`TrajectoryInOrderMatchSpec`)`` 必填。TrajectoryInOrderMatch 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryInOrderMatchInstance`)`` 必填。Repeated TrajectoryInOrderMatch 執行個體。 |

### TrajectoryInOrderMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. // Union field `_reference_trajectory` can be only one of the following: "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_reference_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |
| Union field `_reference_trajectory`。  `_reference_trajectory` 只能是下列其中一項：||
| `referenceTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 參考工具呼叫軌跡的規格。 |

### TrajectoryAnyOrderMatchInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`TrajectoryAnyOrderMatchSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryAnyOrderMatchInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`TrajectoryAnyOrderMatchSpec`)`` 必填。TrajectoryAnyOrderMatch 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryAnyOrderMatchInstance`)`` 必填。Repeated TrajectoryAnyOrderMatch 執行個體。 |

### TrajectoryAnyOrderMatchInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. // Union field `_reference_trajectory` can be only one of the following: "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_reference_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |
| Union field `_reference_trajectory`。  `_reference_trajectory` 只能是下列其中一項：||
| `referenceTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 參考工具呼叫軌跡的規格。 |

### TrajectoryPrecisionInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`TrajectoryPrecisionSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryPrecisionInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`TrajectoryPrecisionSpec`)`` 必填。TrajectoryPrecision 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryPrecisionInstance`)`` 必填。Repeated TrajectoryPrecision 執行個體。 |

### TrajectoryPrecisionInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. // Union field `_reference_trajectory` can be only one of the following: "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_reference_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |
| Union field `_reference_trajectory`。  `_reference_trajectory` 只能是下列其中一項：||
| `referenceTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 參考工具呼叫軌跡的規格。 |

### TrajectoryRecallInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`TrajectoryRecallSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryRecallInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`TrajectoryRecallSpec`)`` 必填。TrajectoryRecall 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectoryRecallInstance`)`` 必填。Repeated TrajectoryRecall 執行個體。 |

### TrajectoryRecallInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. // Union field `_reference_trajectory` can be only one of the following: "referenceTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_reference_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |
| Union field `_reference_trajectory`。  `_reference_trajectory` 只能是下列其中一項：||
| `referenceTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 參考工具呼叫軌跡的規格。 |

### TrajectorySingleToolUseInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseSpec`) }, "instances": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseInstance`) } ] } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseSpec`)`` 必填。TrajectorySingleToolUse 指標的規格。 |
| `instances[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.TrajectorySingleToolUseInstance`)`` 必填。Repeated TrajectorySingleToolUse 執行個體。 |

### TrajectorySingleToolUseSpec

| JSON 表示法 |
|---|
| ``` { // Union field `_tool_name` can be only one of the following: "toolName": string // End of list of possible types for union field `_tool_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_tool_name`。  `_tool_name` 只能是下列其中一項：||
| `toolName` | `string` 必填。 要在預測軌跡中檢查的工具名稱規格。 |

### TrajectorySingleToolUseInstance

| JSON 表示法 |
|---|
| ``` { // Union field `_predicted_trajectory` can be only one of the following: "predictedTrajectory": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`) } // End of list of possible types for union field `_predicted_trajectory`. } ``` |

| 欄位 ||
|---|---|
| Union field `_predicted_trajectory`。  `_predicted_trajectory` 只能是下列其中一項：||
| `predictedTrajectory` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Trajectory`)`` 必填。 預測工具呼叫軌跡的規格。 |

### RubricBasedInstructionFollowingInput

| JSON 表示法 |
|---|
| ``` { "metricSpec": { object (`RubricBasedInstructionFollowingSpec`) }, "instance": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RubricBasedInstructionFollowingInstance`) } } ``` |

| 欄位 ||
|---|---|
| `metricSpec` | ``object (`RubricBasedInstructionFollowingSpec`)`` 必填。RubricBasedInstructionFollowing 指標的規格。 |
| `instance` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RubricBasedInstructionFollowingInstance`)`` 必填。 RubricBasedInstructionFollowing 指標的執行個體。 |

### RubricBasedInstructionFollowingInstance

| JSON 表示法 |
|---|
| ``` { // Union field `instance` can be only one of the following: "jsonInstance": string // End of list of possible types for union field `instance`. } ``` |

| 欄位 ||
|---|---|
| Union field `instance`。RubricBasedInstructionFollowing 指標的執行個體。 `instance` 只能是下列其中一項： ||
| `jsonInstance` | `string` 必填。 以 JSON 字串指定的執行個體。json_instance 中應有字串鍵值對，以渲染 RubricBasedInstructionFollowing 提示詞範本。 |

### AutoraterConfig

| JSON 表示法 |
|---|
| ``` { "autoraterModel": string, "generationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`) }, // Union field `_sampling_count` can be only one of the following: "samplingCount": integer // End of list of possible types for union field `_sampling_count`. // Union field `_flip_enabled` can be only one of the following: "flipEnabled": boolean // End of list of possible types for union field `_flip_enabled`. } ``` |

| 欄位 ||
|---|---|
| `autoraterModel` | `string` 選填。 要使用的發布者模型或微調 autorater 端點完整名稱。發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*` 微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `generationConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.GenerationConfig`)`` 選填。 模型產生與輸出的設定選項。 |
| Union field `_sampling_count`。  `_sampling_count` 只能是下列其中一項：||
| `samplingCount` | `integer` 選填。 資料集中每個執行個體的樣本數。如果未指定，預設值為 4。最小值為 1，最大值為 32。 |
| Union field `_flip_enabled`。  `_flip_enabled` 只能是下列其中一項：||
| `flipEnabled` | `boolean` 選填。 預設值為 true。是否對調候選回應與基準回應。僅適用於成對指標。如果啟用，請一併提供 PairwiseMetricSpec.candidate_response_field_name 和 PairwiseMetricSpec.baseline_response_field_name。渲染 PairwiseMetricSpec.metric_prompt_template 時，候選與基準欄位會在半數樣本中對調，以減少偏差。 |

### GenerationConfig

| JSON 表示法 |
|---|
| ``` { "stopSequences": [ string ], "responseMimeType": string, "responseModalities": [ enum (`Modality`) ], "thinkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`) }, "modelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`) }, // Union field `_temperature` can be only one of the following: "temperature": number // End of list of possible types for union field `_temperature`. // Union field `_top_p` can be only one of the following: "topP": number // End of list of possible types for union field `_top_p`. // Union field `_top_k` can be only one of the following: "topK": number // End of list of possible types for union field `_top_k`. // Union field `_candidate_count` can be only one of the following: "candidateCount": integer // End of list of possible types for union field `_candidate_count`. // Union field `_max_output_tokens` can be only one of the following: "maxOutputTokens": integer // End of list of possible types for union field `_max_output_tokens`. // Union field `_response_logprobs` can be only one of the following: "responseLogprobs": boolean // End of list of possible types for union field `_response_logprobs`. // Union field `_logprobs` can be only one of the following: "logprobs": integer // End of list of possible types for union field `_logprobs`. // Union field `_presence_penalty` can be only one of the following: "presencePenalty": number // End of list of possible types for union field `_presence_penalty`. // Union field `_frequency_penalty` can be only one of the following: "frequencyPenalty": number // End of list of possible types for union field `_frequency_penalty`. // Union field `_seed` can be only one of the following: "seed": integer // End of list of possible types for union field `_seed`. // Union field `_response_schema` can be only one of the following: "responseSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } // End of list of possible types for union field `_response_schema`. // Union field `_response_json_schema` can be only one of the following: "responseJsonSchema": value // End of list of possible types for union field `_response_json_schema`. // Union field `_routing_config` can be only one of the following: "routingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`) } // End of list of possible types for union field `_routing_config`. // Union field `_audio_timestamp` can be only one of the following: "audioTimestamp": boolean // End of list of possible types for union field `_audio_timestamp`. // Union field `_media_resolution` can be only one of the following: "mediaResolution": enum (`MediaResolution`) // End of list of possible types for union field `_media_resolution`. // Union field `_speech_config` can be only one of the following: "speechConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`) } // End of list of possible types for union field `_speech_config`. // Union field `_enable_affective_dialog` can be only one of the following: "enableAffectiveDialog": boolean // End of list of possible types for union field `_enable_affective_dialog`. // Union field `_image_config` can be only one of the following: "imageConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`) } // End of list of possible types for union field `_image_config`. } ``` |

| 欄位 ||
|---|---|
| `stopSequences[]` | `string` 選填。 會讓模型停止產生更多 token 的字元序列清單。 如果產生停止序列，輸出會在該處結束。 這有助於控制輸出的長度與結構。 例如，您可以使用 \["\\n", "###"\]，以在換行處或特定標記處停止產生。 |
| `responseMimeType` | `string` 選填。回應的 IANA 標準 MIME 類型。模型會產生符合此 MIME 類型的輸出。支援的值包括 'text/plain'（預設）和 'application/json'。必須提示模型輸出適當的回應類型，否則行為未定義。 |
| `responseModalities[]` | ``enum (`Modality`)`` 選填。回應的模態。模型會產生包含所有指定模態的回應。例如，如果此欄位設為 `[TEXT, IMAGE]`，回應會同時包含文字和圖片。 |
| `thinkingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ThinkingConfig`)`` 選填。思考功能的設定。如果為不支援思考功能的模型設定此欄位，系統會傳回錯誤。 |
| `modelConfig (deprecated)` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ModelConfig`)`` > [!WARNING] > 選填。`model_config` 欄位已淘汰，不再支援。請改用 `routing_config`。選填。模型選擇的設定。 |
| Union field `_temperature`。  `_temperature` 只能是下列其中一項：||
| `temperature` | `number` 選填。控制輸出隨機性。較高的溫度會產生更有創意、更多樣化的回應，較低的溫度則會讓輸出更可預測、更聚焦。有效範圍為 (0.0, 2.0\]。 |
| Union field `_top_p`。  `_top_p` 只能是下列其中一項：||
| `topP` | `number` 選填。 指定 nucleus sampling 門檻。模型只考慮累積機率至少為 `top_p` 的最小 token 集合。這有助於產生更多元、較不重複的回應。例如，`top_p` 為 0.9 時，表示模型會考慮 token，直到可選 token 的累積機率達到 0.9。建議調整 temperature 或 `top_p`，但不要同時調整兩者。 |
| Union field `_top_k`。  `_top_k` 只能是下列其中一項：||
| `topK` | `number` 選填。指定 top-k 取樣的門檻。模型只會考慮下一個 token 最可能的 k 個 token。這有助於產生更連貫、較不隨機的文字。例如，`top_k` 為 40 表示模型會從 40 個最可能的單字中選擇下一個單字。 |
| Union field `_candidate_count`。  `_candidate_count` 只能是下列其中一項：||
| `candidateCount` | `integer` 選填。要產生的候選回應數量。較高的 `candidate_count` 可以提供更多選項，但也會消耗更多資源。這有助於產生多種回應並從中選擇最佳回應。 |
| Union field `_max_output_tokens`。  `_max_output_tokens` 只能是下列其中一項：||
| `maxOutputTokens` | `integer` 選填。回應中要產生的最大 token 數量。一個 token 約為四個字元。預設值因模型而異。此參數可用來控制產生文字的長度，避免回應過長。 |
| Union field `_response_logprobs`。  `_response_logprobs` 只能是下列其中一項：||
| `responseLogprobs` | `boolean` 選填。如果設為 true，系統會傳回輸出 token 的對數機率。對數機率是 token 出現在輸出中的機率的對數。對數機率越高，表示 token 越有可能被產生。這有助於分析模型對自身輸出的信心，並協助偵錯。 |
| Union field `_logprobs`。  `_logprobs` 只能是下列其中一項：||
| `logprobs` | `integer` 選填。要為每個 token 傳回的前幾大對數機率數量。可用來查看在特定位置上，哪些其他 token 被視為可能的候選 token。較高的值會傳回更多選項，但也會增加回應的大小。 |
| Union field `_presence_penalty`。  `_presence_penalty` 只能是下列其中一項：||
| `presencePenalty` | `number` 選填。 懲罰已在產生的文字中出現過的 token。 正值會鼓勵模型產生更多樣且較不重複的文字。 有效值範圍為 \[-2.0, 2.0\]。 |
| Union field `_frequency_penalty`。  `_frequency_penalty` 只能是下列其中一項：||
| `frequencyPenalty` | `number` 選填。 根據 token 在產生文字中的出現頻率進行懲罰。 正值有助於減少字詞與片語的重複。 有效值範圍為 \[-2.0, 2.0\]。 |
| Union field `_seed`。  `_seed` 只能是下列其中一項：||
| `seed` | `integer` 選填。隨機數產生器的種子。設定種子後，可以讓模型的輸出大致具有確定性。對於指定的提示詞與參數（例如 temperature、top_p 等），模型每次都會產生相同的回應。不過，這並不保證絕對確定的行為。這與 `temperature` 等參數不同，後者控制隨機性的*程度*。`seed` 可確保模型做出的「隨機」選擇在每次執行時都相同，因此對於測試與確保可重現的結果至關重要。 |
| Union field `_response_schema`。  `_response_schema` 只能是下列其中一項：||
| `responseSchema` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。讓您可以為模型的回應指定結構描述，確保輸出符合特定結構。這有助於產生結構化資料，例如 JSON。結構描述是 [OpenAPI 3.0 結構描述物件](https://spec.openapis.org/oas/v3.0.3#schema)物件的子集。設定此欄位時，您也必須將 `response_mime_type` 設為 `application/json`。 |
| Union field `_response_json_schema`。  `_response_json_schema` 只能是下列其中一項：||
| `responseJsonSchema` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。設定此欄位時，必須省略 `response_schema`，且必須將 `response_mime_type` 設為 `application/json`。 |
| Union field `_routing_config`。  `_routing_config` 只能是下列其中一項：||
| `routingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.RoutingConfig`)`` 選填。路由設定。 |
| Union field `_audio_timestamp`。  `_audio_timestamp` 只能是下列其中一項：||
| `audioTimestamp` | `boolean` 選填。如果啟用，音訊時間戳記會包含在傳送給模型的請求中。這有助於將音訊與回應中的其他模態同步。 |
| Union field `_media_resolution`。  `_media_resolution` 只能是下列其中一項：||
| `mediaResolution` | ``enum (`MediaResolution`)`` 選填。輸入媒體內容取樣的 token 解析度。用於控制回應品質與用來表示媒體的 token 數量之間的取捨。較高的解析度可讓模型感知更多細節，進而產生更細緻的回應，但也會使用更多 token。這不會影響傳送給模型的圖片尺寸。 |
| Union field `_speech_config`。  `_speech_config` 只能是下列其中一項：||
| `speechConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeechConfig`)`` 選填。語音生成設定。 |
| Union field `_enable_affective_dialog`。  `_enable_affective_dialog` 只能是下列其中一項：||
| `enableAffectiveDialog` | `boolean` 選填。如果啟用，模型會偵測情緒並據此調整回應。例如，如果模型偵測到使用者感到沮喪，可能會提供更有同理心的回應。 |
| Union field `_image_config`。  `_image_config` 只能是下列其中一項：||
| `imageConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageConfig`)`` 選填。圖片生成功能的設定。 |

### Schema

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "format": string, "title": string, "description": string, "nullable": boolean, "default": value, "items": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, "minItems": string, "maxItems": string, "enum": [ string ], "properties": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... }, "propertyOrdering": [ string ], "required": [ string ], "minProperties": string, "maxProperties": string, "minimum": number, "maximum": number, "minLength": string, "maxLength": string, "pattern": string, "example": value, "anyOf": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } ], "additionalProperties": value, "ref": string, "defs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) }, ... } } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 選填。結構描述欄位的資料類型。 |
| `format` | `string` 選填。資料的格式。對於 `NUMBER` 類型，格式可以是 `float` 或 `double`。對於 `INTEGER` 類型，格式可以是 `int32` 或 `int64`。對於 `STRING` 類型，格式可以是 `email`、`byte`、`date`、`date-time`、`password`，以及其他可用於進一步細化資料類型的格式。 |
| `title` | `string` 選填。結構描述的標題。 |
| `description` | `string` 選填。說明資料。模型會使用此欄位來瞭解結構描述的用途與使用方式。最佳做法是在此處為結構描述及其屬性提供清楚且具描述性的說明，而不是寫在提示詞中。 |
| `nullable` | `boolean` 選填。表示此欄位的值是否可以為 Null。 |
| `default` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。如果未指定欄位，要使用的預設值。 |
| `items` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。如果類型為 `ARRAY`，`items` 會指定陣列中元素的結構描述。 |
| `minItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `ARRAY`，`min_items` 會指定陣列中項目的最小數量。 |
| `maxItems` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `ARRAY`，`max_items` 會指定陣列中項目的最大數量。 |
| `enum[]` | `string` 選填。欄位的可能值。這個欄位可用來將值限制為一組固定值。如要將欄位標記為列舉，請將 `format` 設為 `enum`，並在 `enum` 中提供可能值的清單。例如：1. 定義方向：`{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 定義公寓號碼：`{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `properties` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。 如果類型為 `OBJECT`, `properties` 是屬性名稱對應至物件各屬性結構描述定義的對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `propertyOrdering[]` | `string` 選填。屬性顯示或使用的順序（在順序重要的情況下）。這不是 OpenAPI 規格中的標準欄位，但可用來控制屬性的順序。 |
| `required[]` | `string` 選填。如果類型為 `OBJECT`，`required` 會列出必須提供的屬性名稱。 |
| `minProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `OBJECT`，`min_properties` 會指定可提供的屬性最小數量。 |
| `maxProperties` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `OBJECT`，`max_properties` 會指定可提供的屬性最大數量。 |
| `minimum` | `number` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`minimum` 會指定允許的最小值。 |
| `maximum` | `number` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`maximum` 會指定允許的最大值。 |
| `minLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `STRING`，`min_length` 會指定字串的最小長度。 |
| `maxLength` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。如果類型為 `STRING`，`max_length` 會指定字串的最大長度。 |
| `pattern` | `string` 選填。如果類型為 `STRING`，`pattern` 會指定字串必須符合的規則運算式。 |
| `example` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。此結構描述的執行個體範例。 |
| `anyOf[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` 選填。執行個體必須對 `any_of` 中列出的任一（一個或多個）子結構描述有效。 |
| `additionalProperties` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。如果 `type` 為 `OBJECT`，會指定如何處理 `properties` 中未定義的屬性。如果是布林值 `false`，則不允許有其他屬性。如果是結構描述，則只要其他屬性符合該結構描述，即允許有其他屬性。 |
| `ref` | `string` 選填。 允許參照另一個結構描述定義，以取代此結構描述。 值必須是對 `defs` 中結構描述的有效參照。 例如，下列結構描述定義了對名為 "Pet": type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string 「pet」屬性的值是對名為「Pet」的結構描述節點的參照。 詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring> |
| `defs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`))`` 選填。 `defs` 提供結構描述定義的對應表，可供 `ref` 在結構描述的其他位置重複使用。僅允許在結構描述的根層級。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### PropertiesEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` |

### DefsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.Schema`)`` |

### RoutingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `routing_config` can be only one of the following: "autoMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`) }, "manualMode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`) } // End of list of possible types for union field `routing_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `routing_config`。 請求的路由模式。 `routing_config` 只能是下列其中一項：||
| `autoMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.AutoRoutingMode`)`` 在此模式下，模型會根據請求內容自動選定。 |
| `manualMode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ManualRoutingMode`)`` 在此模式下，模型由使用者手動指定。 |

### AutoRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_routing_preference` can be only one of the following: "modelRoutingPreference": enum (`ModelRoutingPreference`) // End of list of possible types for union field `_model_routing_preference`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_routing_preference`。  `_model_routing_preference` 只能是下列其中一項：||
| `modelRoutingPreference` | ``enum (`ModelRoutingPreference`)`` 模型路由偏好設定。 |

### ManualRoutingMode

| JSON 表示法 |
|---|
| ``` { // Union field `_model_name` can be only one of the following: "modelName": string // End of list of possible types for union field `_model_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_model_name`。  `_model_name` 只能是下列其中一項：||
| `modelName` | `string` 要使用的模型名稱。僅接受公開的 LLM 模型。 |

### SpeechConfig

| JSON 表示法 |
|---|
| ``` { "voiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`) }, "languageCode": string, "multiSpeakerVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 要使用的語音設定。 |
| `languageCode` | `string` 選填。語音合成的語言代碼 (ISO 639-1)。 |
| `multiSpeakerVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.MultiSpeakerVoiceConfig`)`` 多位說話者文字轉語音請求的設定。此欄位與 `voice_config` 互斥。 |

### VoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `voice_config` can be only one of the following: "prebuiltVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`) }, "replicatedVoiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`) } // End of list of possible types for union field `voice_config`. } ``` |

| 欄位 ||
|---|---|
| Union field `voice_config`。 要使用的說話者設定。 `voice_config` 只能是下列其中一項：||
| `prebuiltVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.PrebuiltVoiceConfig`)`` 預建語音的設定。 |
| `replicatedVoiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ReplicatedVoiceConfig`)`` 選填。複製語音的設定。可讓使用者從音訊樣本複製語音。 |

### PrebuiltVoiceConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_voice_name` can be only one of the following: "voiceName": string // End of list of possible types for union field `_voice_name`. } ``` |

| 欄位 ||
|---|---|
| Union field `_voice_name`。  `_voice_name` 只能是下列其中一項：||
| `voiceName` | `string` 要使用的預建語音名稱。 |

### ReplicatedVoiceConfig

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "voiceSampleAudio": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 選填。語音樣本的 MIME 類型。目前唯一支援的值為 `audio/wav`。這表示 16 位元有符號小端序 WAV 資料，取樣率為 24kHz。如果未設定，`mime_type` 預設為 `audio/wav`。 |
| `voiceSampleAudio` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。自訂語音的樣本。Base64 編碼的字串。 |

### MultiSpeakerVoiceConfig

| JSON 表示法 |
|---|
| ``` { "speakerVoiceConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeakerVoiceConfig`) } ] } ``` |

| 欄位 ||
|---|---|
| `speakerVoiceConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.SpeakerVoiceConfig`)`` 必填。說話者語音的設定清單。必須提供恰好兩個說話者語音設定。 |

### SpeakerVoiceConfig

| JSON 表示法 |
|---|
| ``` { "speaker": string, "voiceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `speaker` | `string` 必填。說話者的名稱。應與提示詞中使用的說話者名稱相同。 |
| `voiceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.VoiceConfig`)`` 必填。此說話者語音的設定。 |

### ThinkingConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_include_thoughts` can be only one of the following: "includeThoughts": boolean // End of list of possible types for union field `_include_thoughts`. // Union field `_thinking_budget` can be only one of the following: "thinkingBudget": integer // End of list of possible types for union field `_thinking_budget`. // Union field `_thinking_level` can be only one of the following: "thinkingLevel": enum (`ThinkingLevel`) // End of list of possible types for union field `_thinking_level`. } ``` |

| 欄位 ||
|---|---|
| Union field `_include_thoughts`。  `_include_thoughts` 只能是下列其中一項：||
| `includeThoughts` | `boolean` 選填。如果為 true，模型會在回應中包含其思考內容。「思考內容」是模型得出最終回應所採取的中間步驟。這些內容可以深入瞭解模型的推理過程，並協助偵錯。如果此值為 true，只有在可用時才會傳回思考內容。 |
| Union field `_thinking_budget`。  `_thinking_budget` 只能是下列其中一項：||
| `thinkingBudget` | `integer` 選填。模型思考過程的 token 預算。模型會盡力維持在此預算內。可用來控制回應品質與延遲之間的取捨。 |
| Union field `_thinking_level`。  `_thinking_level` 只能是下列其中一項：||
| `thinkingLevel` | ``enum (`ThinkingLevel`)`` 選填。 模型應產生的 thoughts token 數量。 |

### ModelConfig

| JSON 表示法 |
|---|
| ``` { "featureSelectionPreference": enum (`FeatureSelectionPreference`) } ``` |

| 欄位 ||
|---|---|
| `featureSelectionPreference` | ``enum (`FeatureSelectionPreference`)`` 必填。功能選擇偏好設定。 |

### ImageConfig

| JSON 表示法 |
|---|
| ``` { // Union field `_image_output_options` can be only one of the following: "imageOutputOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`) } // End of list of possible types for union field `_image_output_options`. // Union field `_aspect_ratio` can be only one of the following: "aspectRatio": string // End of list of possible types for union field `_aspect_ratio`. // Union field `_person_generation` can be only one of the following: "personGeneration": enum (`PersonGeneration`) // End of list of possible types for union field `_person_generation`. // Union field `_image_size` can be only one of the following: "imageSize": string // End of list of possible types for union field `_image_size`. } ``` |

| 欄位 ||
|---|---|
| Union field `_image_output_options`。  `_image_output_options` 只能是下列其中一項：||
| `imageOutputOptions` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Input.Schema.ImageOutputOptions`)`` 選填。產生圖片的圖片輸出格式。 |
| Union field `_aspect_ratio`。  `_aspect_ratio` 只能是下列其中一項：||
| `aspectRatio` | `string` 選填。產生圖片的期望長寬比。支援下列長寬比："1:1" "2:3"、"3:2" "3:4"、"4:3" "4:5"、"5:4" "9:16"、"16:9" "21:9" |
| Union field `_person_generation`。  `_person_generation` 只能是下列其中一項：||
| `personGeneration` | ``enum (`PersonGeneration`)`` 選填。控制模型是否可以產生人物。 |
| Union field `_image_size`。  `_image_size` 只能是下列其中一項：||
| `imageSize` | `string` 選填。指定產生圖片的大小。支援的值為 `1K`、`2K`、`4K`。如果未指定，模型會使用預設值 `1K`。 |

### ImageOutputOptions

| JSON 表示法 |
|---|
| ``` { // Union field `_mime_type` can be only one of the following: "mimeType": string // End of list of possible types for union field `_mime_type`. // Union field `_compression_quality` can be only one of the following: "compressionQuality": integer // End of list of possible types for union field `_compression_quality`. } ``` |

| 欄位 ||
|---|---|
| Union field `_mime_type`。  `_mime_type` 只能是下列其中一項：||
| `mimeType` | `string` 選填。輸出應儲存為的圖片格式。 |
| Union field `_compression_quality`。  `_compression_quality` 只能是下列其中一項：||
| `compressionQuality` | `integer` 選填。輸出圖片的壓縮品質。 |

## 輸出結構描述

EvaluationService.EvaluateInstances 的回應訊息。

### EvaluateInstancesResponse

| JSON 表示法 |
|---|
| ``` { "metricResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.MetricResult`) } ], // Union field `evaluation_results` can be only one of the following: "exactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ExactMatchResults`) }, "bleuResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.BleuResults`) }, "rougeResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RougeResults`) }, "fluencyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.FluencyResult`) }, "coherenceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CoherenceResult`) }, "safetyResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SafetyResult`) }, "groundednessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.GroundednessResult`) }, "fulfillmentResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.FulfillmentResult`) }, "summarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationQualityResult`) }, "pairwiseSummarizationQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseSummarizationQualityResult`) }, "summarizationHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationHelpfulnessResult`) }, "summarizationVerbosityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationVerbosityResult`) }, "questionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringQualityResult`) }, "pairwiseQuestionAnsweringQualityResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseQuestionAnsweringQualityResult`) }, "questionAnsweringRelevanceResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringRelevanceResult`) }, "questionAnsweringHelpfulnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringHelpfulnessResult`) }, "questionAnsweringCorrectnessResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringCorrectnessResult`) }, "pointwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PointwiseMetricResult`) }, "pairwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseMetricResult`) }, "toolCallValidResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolCallValidResults`) }, "toolNameMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolNameMatchResults`) }, "toolParameterKeyMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKeyMatchResults`) }, "toolParameterKvMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKVMatchResults`) }, "cometResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CometResult`) }, "metricxResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.MetricxResult`) }, "trajectoryExactMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryExactMatchResults`) }, "trajectoryInOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryInOrderMatchResults`) }, "trajectoryAnyOrderMatchResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryAnyOrderMatchResults`) }, "trajectoryPrecisionResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryPrecisionResults`) }, "trajectoryRecallResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryRecallResults`) }, "trajectorySingleToolUseResults": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectorySingleToolUseResults`) }, "rubricBasedInstructionFollowingResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RubricBasedInstructionFollowingResult`) } // End of list of possible types for union field `evaluation_results`. } ``` |

| 欄位 ||
|---|---|
| `metricResults[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.MetricResult`)`` 每個執行個體的指標結果。指標結果的順序保證與請求中執行個體的順序相同。 |
| Union field `evaluation_results`。評估結果會依 EvaluationRequest.instances 中呈現的相同順序提供。 `evaluation_results` 只能是下列其中一項： ||
| `exactMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ExactMatchResults`)`` 自動指標評估結果。exact match 指標的結果。 |
| `bleuResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.BleuResults`)`` bleu 指標的結果。 |
| `rougeResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RougeResults`)`` rouge 指標的結果。 |
| `fluencyResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.FluencyResult`)`` LLM 指標評估結果。一般文字產生指標，適用於其他類別。fluency 指標的結果。 |
| `coherenceResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CoherenceResult`)`` coherence 指標的結果。 |
| `safetyResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SafetyResult`)`` safety 指標的結果。 |
| `groundednessResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.GroundednessResult`)`` groundedness 指標的結果。 |
| `fulfillmentResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.FulfillmentResult`)`` fulfillment 指標的結果。 |
| `summarizationQualityResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationQualityResult`)`` 僅限摘要的指標。summarization quality 指標的結果。 |
| `pairwiseSummarizationQualityResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseSummarizationQualityResult`)`` pairwise summarization quality 指標的結果。 |
| `summarizationHelpfulnessResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationHelpfulnessResult`)`` summarization helpfulness 指標的結果。 |
| `summarizationVerbosityResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.SummarizationVerbosityResult`)`` summarization verbosity 指標的結果。 |
| `questionAnsweringQualityResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringQualityResult`)`` 僅限問答的指標。question answering quality 指標的結果。 |
| `pairwiseQuestionAnsweringQualityResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseQuestionAnsweringQualityResult`)`` pairwise question answering quality 指標的結果。 |
| `questionAnsweringRelevanceResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringRelevanceResult`)`` question answering relevance 指標的結果。 |
| `questionAnsweringHelpfulnessResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringHelpfulnessResult`)`` question answering helpfulness 指標的結果。 |
| `questionAnsweringCorrectnessResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.QuestionAnsweringCorrectnessResult`)`` question answering correctness 指標的結果。 |
| `pointwiseMetricResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PointwiseMetricResult`)`` 通用指標。pointwise 指標的結果。 |
| `pairwiseMetricResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.PairwiseMetricResult`)`` pairwise 指標的結果。 |
| `toolCallValidResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolCallValidResults`)`` 工具呼叫指標。tool call valid 指標的結果。 |
| `toolNameMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolNameMatchResults`)`` tool name match 指標的結果。 |
| `toolParameterKeyMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKeyMatchResults`)`` tool parameter key match 指標的結果。 |
| `toolParameterKvMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKVMatchResults`)`` tool parameter key value match 指標的結果。 |
| `cometResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CometResult`)`` 翻譯指標。Comet 指標的結果。 |
| `metricxResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.MetricxResult`)`` Metricx 指標的結果。 |
| `trajectoryExactMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryExactMatchResults`)`` trajectory exact match 指標的結果。 |
| `trajectoryInOrderMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryInOrderMatchResults`)`` trajectory in order match 指標的結果。 |
| `trajectoryAnyOrderMatchResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryAnyOrderMatchResults`)`` trajectory any order match 指標的結果。 |
| `trajectoryPrecisionResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryPrecisionResults`)`` trajectory precision 指標的結果。 |
| `trajectoryRecallResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryRecallResults`)`` trajectory recall 指標的結果。 |
| `trajectorySingleToolUseResults` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectorySingleToolUseResults`)`` trajectory single tool use 指標的結果。 |
| `rubricBasedInstructionFollowingResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RubricBasedInstructionFollowingResult`)`` rubric based instruction following 指標的結果。 |

### ExactMatchResults

| JSON 表示法 |
|---|
| ``` { "exactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ExactMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `exactMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ExactMatchMetricValue`)`` 僅供輸出。Exact match 指標值。 |

### ExactMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Exact match 分數。 |

### BleuResults

| JSON 表示法 |
|---|
| ``` { "bleuMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.BleuMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `bleuMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.BleuMetricValue`)`` 僅供輸出。Bleu 指標值。 |

### BleuMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Bleu 分數。 |

### RougeResults

| JSON 表示法 |
|---|
| ``` { "rougeMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RougeMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `rougeMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RougeMetricValue`)`` 僅供輸出。Rouge 指標值。 |

### RougeMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Rouge 分數。 |

### FluencyResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。fluency 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Fluency 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。fluency 分數的信賴度。 |

### CoherenceResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。coherence 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Coherence 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。coherence 分數的信賴度。 |

### SafetyResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。safety 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Safety 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。safety 分數的信賴度。 |

### GroundednessResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。groundedness 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Groundedness 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。groundedness 分數的信賴度。 |

### FulfillmentResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。fulfillment 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Fulfillment 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。fulfillment 分數的信賴度。 |

### SummarizationQualityResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization quality 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Summarization Quality 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。summarization quality 分數的信賴度。 |

### PairwiseSummarizationQualityResult

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`PairwiseChoice`), "explanation": string, // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `pairwiseChoice` | ``enum (`PairwiseChoice`)`` 僅供輸出。 成對摘要預測的選擇。 |
| `explanation` | `string` 僅供輸出。summarization quality 分數的說明。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。summarization quality 分數的信賴度。 |

### SummarizationHelpfulnessResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization helpfulness 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Summarization Helpfulness 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。summarization helpfulness 分數的信賴度。 |

### SummarizationVerbosityResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization verbosity 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Summarization Verbosity 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。summarization verbosity 分數的信賴度。 |

### QuestionAnsweringQualityResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering quality 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Question Answering Quality 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。question answering quality 分數的信賴度。 |

### PairwiseQuestionAnsweringQualityResult

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`PairwiseChoice`), "explanation": string, // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `pairwiseChoice` | ``enum (`PairwiseChoice`)`` 僅供輸出。 成對問答預測的選擇。 |
| `explanation` | `string` 僅供輸出。question answering quality 分數的說明。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。question answering quality 分數的信賴度。 |

### QuestionAnsweringRelevanceResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering relevance 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Question Answering Relevance 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。question answering relevance 分數的信賴度。 |

### QuestionAnsweringHelpfulnessResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering helpfulness 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Question Answering Helpfulness 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。question answering helpfulness 分數的信賴度。 |

### QuestionAnsweringCorrectnessResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_confidence` can be only one of the following: "confidence": number // End of list of possible types for union field `_confidence`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering correctness 分數的說明。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Question Answering Correctness 分數。 |
| Union field `_confidence`。  `_confidence` 只能是下列其中一項：||
| `confidence` | `number` 僅供輸出。question answering correctness 分數的信賴度。 |

### PointwiseMetricResult

| JSON 表示法 |
|---|
| ``` { "explanation": string, "customOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CustomOutput`) }, // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| `explanation` | `string` 僅供輸出。pointwise metric 分數的說明。 |
| `customOutput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CustomOutput`)`` 僅供輸出。 自訂輸出的規格。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Pointwise metric 分數。 |

### CustomOutput

| JSON 表示法 |
|---|
| ``` { // Union field `custom_output` can be only one of the following: "rawOutputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RawOutput`) } // End of list of possible types for union field `custom_output`. } ``` |

| 欄位 ||
|---|---|
| Union field `custom_output`。自訂輸出。 `custom_output` 只能是下列其中一項： ||
| `rawOutputs` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RawOutput`)`` 僅供輸出。 原始輸出字串清單。 |

### RawOutput

| JSON 表示法 |
|---|
| ``` { "rawOutput": [ string ] } ``` |

| 欄位 ||
|---|---|
| `rawOutput[]` | `string` 僅供輸出。 原始輸出字串。 |

### PairwiseMetricResult

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`PairwiseChoice`), "explanation": string, "customOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CustomOutput`) } } ``` |

| 欄位 ||
|---|---|
| `pairwiseChoice` | ``enum (`PairwiseChoice`)`` 僅供輸出。 成對指標的選擇。 |
| `explanation` | `string` 僅供輸出。pairwise metric 分數的說明。 |
| `customOutput` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.CustomOutput`)`` 僅供輸出。 自訂輸出的規格。 |

### ToolCallValidResults

| JSON 表示法 |
|---|
| ``` { "toolCallValidMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolCallValidMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `toolCallValidMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolCallValidMetricValue`)`` 僅供輸出。Tool call valid 指標值。 |

### ToolCallValidMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Tool call valid 分數。 |

### ToolNameMatchResults

| JSON 表示法 |
|---|
| ``` { "toolNameMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolNameMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `toolNameMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolNameMatchMetricValue`)`` 僅供輸出。Tool name match 指標值。 |

### ToolNameMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Tool name match 分數。 |

### ToolParameterKeyMatchResults

| JSON 表示法 |
|---|
| ``` { "toolParameterKeyMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKeyMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `toolParameterKeyMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKeyMatchMetricValue`)`` 僅供輸出。Tool parameter key match 指標值。 |

### ToolParameterKeyMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Tool parameter key match 分數。 |

### ToolParameterKVMatchResults

| JSON 表示法 |
|---|
| ``` { "toolParameterKvMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKVMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `toolParameterKvMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.ToolParameterKVMatchMetricValue`)`` 僅供輸出。Tool parameter key value match 指標值。 |

### ToolParameterKVMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Tool parameter key value match 分數。 |

### CometResult

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。Comet 分數。範圍取決於版本。 |

### MetricxResult

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。MetricX 分數。範圍取決於版本。 |

### TrajectoryExactMatchResults

| JSON 表示法 |
|---|
| ``` { "trajectoryExactMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryExactMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectoryExactMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryExactMatchMetricValue`)`` 僅供輸出。TrajectoryExactMatch 指標值。 |

### TrajectoryExactMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectoryExactMatch 分數。 |

### TrajectoryInOrderMatchResults

| JSON 表示法 |
|---|
| ``` { "trajectoryInOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryInOrderMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectoryInOrderMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryInOrderMatchMetricValue`)`` 僅供輸出。TrajectoryInOrderMatch 指標值。 |

### TrajectoryInOrderMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectoryInOrderMatch 分數。 |

### TrajectoryAnyOrderMatchResults

| JSON 表示法 |
|---|
| ``` { "trajectoryAnyOrderMatchMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryAnyOrderMatchMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectoryAnyOrderMatchMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryAnyOrderMatchMetricValue`)`` 僅供輸出。TrajectoryAnyOrderMatch 指標值。 |

### TrajectoryAnyOrderMatchMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectoryAnyOrderMatch 分數。 |

### TrajectoryPrecisionResults

| JSON 表示法 |
|---|
| ``` { "trajectoryPrecisionMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryPrecisionMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectoryPrecisionMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryPrecisionMetricValue`)`` 僅供輸出。TrajectoryPrecision 指標值。 |

### TrajectoryPrecisionMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectoryPrecision 分數。 |

### TrajectoryRecallResults

| JSON 表示法 |
|---|
| ``` { "trajectoryRecallMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryRecallMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectoryRecallMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectoryRecallMetricValue`)`` 僅供輸出。TrajectoryRecall 指標值。 |

### TrajectoryRecallMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectoryRecall 分數。 |

### TrajectorySingleToolUseResults

| JSON 表示法 |
|---|
| ``` { "trajectorySingleToolUseMetricValues": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectorySingleToolUseMetricValue`) } ] } ``` |

| 欄位 ||
|---|---|
| `trajectorySingleToolUseMetricValues[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.TrajectorySingleToolUseMetricValue`)`` 僅供輸出。TrajectorySingleToolUse 指標值。 |

### TrajectorySingleToolUseMetricValue

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。TrajectorySingleToolUse 分數。 |

### RubricBasedInstructionFollowingResult

| JSON 表示法 |
|---|
| ``` { "rubricCritiqueResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RubricCritiqueResult`) } ], // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. } ``` |

| 欄位 ||
|---|---|
| `rubricCritiqueResults[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/evaluate_instances#Output.Schema.RubricCritiqueResult`)`` 僅供輸出。 每個 rubric 的評論結果清單。 |
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。 遵循指令的整體分數。 |

### RubricCritiqueResult

| JSON 表示法 |
|---|
| ``` { "rubric": string, "verdict": boolean } ``` |

| 欄位 ||
|---|---|
| `rubric` | `string` 僅供輸出。 要評估的 rubric。 |
| `verdict` | `boolean` 僅供輸出。 rubric 的判定結果——符合 rubric 時為 true，否則為 false。 |

### MetricResult

| JSON 表示法 |
|---|
| ``` { // Union field `_score` can be only one of the following: "score": number // End of list of possible types for union field `_score`. // Union field `_explanation` can be only one of the following: "explanation": string // End of list of possible types for union field `_explanation`. // Union field `_error` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) } // End of list of possible types for union field `_error`. } ``` |

| 欄位 ||
|---|---|
| Union field `_score`。  `_score` 只能是下列其中一項：||
| `score` | `number` 僅供輸出。 該指標的分數。請參閱各指標的文件，了解分數的含義。 |
| Union field `_explanation`。  `_explanation` 只能是下列其中一項：||
| `explanation` | `string` 僅供輸出。 指標結果的說明。 |
| Union field `_error`。  `_error` 只能是下列其中一項：||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。 指標結果的錯誤狀態。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### 工具註解

破壞性提示： ❌ \| 冪等性提示： ❌ \| 唯讀提示： ❌ \| 開放世界提示： ❌