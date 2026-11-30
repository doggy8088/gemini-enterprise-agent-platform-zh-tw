---
title: "Metric"
original_title: "Metric"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric"
lastmod: "2026-09-26T03:40:45+00:00"
---

用於執行評估的指標。
欄位 `aggregationMetrics[]` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AggregationMetric`)`` 選填。 要使用的彙整指標。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#MetricMetadata`)`` 選填。 關於此指標的中繼資料，用於視覺化與整理。
`metric_spec` `Union type` 此指標的規格。它可能是預先定義的指標，或是內嵌指標規格。 以下是互斥欄位的清單。回應中最多只會設定其中一個欄位： `predefinedMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PredefinedMetricSpec`)`` 預先定義指標的規格。
`computationBasedMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ComputationBasedMetricSpec`)`` 以計算為基礎的指標規格。
`llmBasedMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#LLMBasedMetricSpec`)`` 以 LLM 為基礎的指標規格。
`customCodeExecutionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomCodeExecutionSpec`)`` 自訂程式碼執行指標的規格。
`pointwiseMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PointwiseMetricSpec`)`` 逐點指標的規格。
`pairwiseMetricSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PairwiseMetricSpec`)`` 成對指標的規格。
`exactMatchSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ExactMatchSpec`)`` 精確比對指標的規格。
`bleuSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#BleuSpec`)`` bleu 指標的規格。
`rougeSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RougeSpec`)`` rouge 指標的規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "aggregationMetrics": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AggregationMetric`) ], "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#MetricMetadata`) }, // metric_spec "predefinedMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PredefinedMetricSpec`) }, "computationBasedMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ComputationBasedMetricSpec`) }, "llmBasedMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#LLMBasedMetricSpec`) }, "customCodeExecutionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomCodeExecutionSpec`) }, "pointwiseMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PointwiseMetricSpec`) }, "pairwiseMetricSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PairwiseMetricSpec`) }, "exactMatchSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ExactMatchSpec`) }, "bleuSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#BleuSpec`) }, "rougeSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RougeSpec`) } // Union type } ``` |

## PredefinedMetricSpec

預先定義指標的規格。
欄位 `metricSpecName` `string` 必填。 預先定義指標的名稱，例如 "instruction_following_v1" 或 "text_quality_v1"。
`metricSpecParameters` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 執行預先定義指標所需的參數。

| JSON 表示法 |
|---|
| ``` { "metricSpecName": string, "metricSpecParameters": { object } } ``` |

## ComputationBasedMetricSpec

以計算為基礎的指標規格。
欄位 `type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ComputationBasedMetricType`)`` 必填。 以計算為基礎的指標類型。
`parameters` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 此指標的參數對應，例如 {"rougeType": "rougeL"}。

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ComputationBasedMetricType`), "parameters": { object } } ``` |

## ComputationBasedMetricType

以計算為基礎的指標類型。

| 列舉 ||
|---|---|
| `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED` | 未指定以計算為基礎的指標類型。 |
| `EXACT_MATCH` | 精確比對指標。 |
| `BLEU` | BLEU 指標。 |
| `ROUGE` | ROUGE 指標。 |

## LLMBasedMetricSpec

以 LLM 為基礎的指標規格。
欄位 `resultParserConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#EvaluationParserConfig`)`` 選填。 此指標結果的剖析器設定。
`rubrics_source` `Union type` 要用於評估的評分標準來源。 以下是互斥欄位的清單。回應中最多只會設定其中一個欄位： `rubricGroupKey` `string` 使用與輸入相關聯的預先定義評分標準群組。指 EvaluationInstance 的 rubricGroups 對應中的鍵。
`rubricGenerationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RubricGenerationSpec`)`` 使用此規格動態產生評分標準。
`predefinedRubricGenerationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PredefinedMetricSpec`)`` 使用預先定義的規格動態產生評分標準。
互斥欄位結束。 `metricPromptTemplate` `string` 必填。 傳送給評審模型的提示詞範本。
`systemInstruction` `string` 選填。 評審模型的系統指示。
`judgeAutoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 選填。 評審 LLM（Autorater）的選填設定。
`additionalConfig` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 此指標的選填額外設定。

| JSON 表示法 |
|---|
| ``` { "resultParserConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#EvaluationParserConfig`) }, // rubrics_source "rubricGroupKey": string, "rubricGenerationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RubricGenerationSpec`) }, "predefinedRubricGenerationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PredefinedMetricSpec`) } // Union type "metricPromptTemplate": string, "systemInstruction": string, "judgeAutoraterConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`) }, "additionalConfig": { object } } ``` |

## RubricGenerationSpec

評分標準產生方式的規格。
欄位 `promptTemplate` `string` 用於產生評分標準的提示詞範本。詳細資料應根據最新的配方需求更新。
`rubricContentType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RubricContentType`)`` 要產生的評分標準內容類型。
`rubricTypeOntology[]` `string` 選填。 產生的評分標準允許類型的選填預先定義清單。若提供此欄位，即表示 `include_rubric_type` 應為 true，且產生的評分標準類型應從此本體中選擇。
`modelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 用於產生評分標準的模型設定。可在此指定取樣次數與基礎模型等設定。不支援翻轉以產生評分標準。

| JSON 表示法 |
|---|
| ``` { "promptTemplate": string, "rubricContentType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RubricContentType`), "rubricTypeOntology": [ string ], "modelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`) } } ``` |

## RubricContentType

指定要產生的評分標準內容類型。

| 列舉 ||
|---|---|
| `RUBRIC_CONTENT_TYPE_UNSPECIFIED` | 要產生的內容類型未指定。 |
| `PROPERTY` | 根據屬性產生評分標準。 |
| `NL_QUESTION_ANSWER` | 以自然語言問答格式產生評分標準。 |
| `PYTHON_CODE_ASSERTION` | 以單元測試格式產生評分標準。 |

## EvaluationParserConfig

剖析 LLM 回應的設定。可用於剖析要評估的 LLM 回應，或剖析以 LLM 為基礎的指標／Autorater 所產生的 LLM 回應。
欄位 `parser` `Union type` 要使用的剖析器。 以下是互斥欄位的清單。回應中最多只會設定其中一個欄位： `customCodeParserConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomCodeParserConfig`)`` 選填。 使用自訂程式碼剖析 LLM 回應。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // parser "customCodeParserConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomCodeParserConfig`) } // Union type } ``` |

## CustomCodeParserConfig

使用自訂程式碼剖析 LLM 回應的設定。
欄位 `codeExecutionRegion` `string` 選填。 要用於程式碼執行的區域。若已設定，則不論請求的來源區域為何，都會在指定的區域叫用程式碼執行沙箱。必須是程式碼執行沙箱可用的區域。目前的 [支援區域](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/locations) 清單。 若未設定，則使用請求的來源區域。
`parsingFunction` `string` 必填。 用於剖析結果的 Python 函式。此函式應在此字串內定義。

此函式接受字串清單（LLM 回應），並應傳回字典清單（用於評分標準）或單一字典（用於指標結果）。

範例函式簽名： def parse(responses: list\[str\]) -\> list\[dict\[str, Any\]\] \| dict\[str, Any\]:

剖析評分標準時，傳回字典清單，其中每個字典代表一個 Rubric。評分標準範例： \[ { "content": {"property": {"description": "The response is factual."}}, "type": "FACTUALITY", "importance": "HIGH" }, { "content": {"property": {"description": "The response is fluent."}}, "type": "FLUENCY", "importance": "MEDIUM" } \]

剖析評論結果時，傳回代表 MetricResult 的字典。指標結果範例： { "score": 0.8, "explanation": "The model followed most instructions.", "rubricVerdicts": \[...\] }

... 用於結果擷取與彙整的程式碼

| JSON 表示法 |
|---|
| ``` { "codeExecutionRegion": string, "parsingFunction": string } ``` |

## CustomCodeExecutionSpec

指定一種指標，該指標是透過評估使用者定義的 Python 程式碼來填入。
欄位 `codeExecutionRegion` `string` 選填。 要用於程式碼執行的區域。若已設定，則不論請求的來源區域為何，都會在指定的區域叫用程式碼執行沙箱。必須是程式碼執行沙箱可用的區域。目前的 [支援區域](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/locations) 清單。 若未設定，則使用請求的來源區域； 來自沙箱不可用區域的請求將失敗並傳回 UNIMPLEMENTED。
`evaluationFunction` `string` 必填。 Python 函式。預期使用者定義下列函式，例如： def evaluate(instance: dict\[str, Any\]) -\> float: 請在程式碼片段中包含此函式簽名。Instance 是評估執行個體，執行個體中填入的任何欄位都可透過 instance\[fieldName\] 提供給此函式。

範例：範例輸入：

`
instance= EvaluationInstance(
response=EvaluationInstance.InstanceData(text="The answer is 4."),
reference=EvaluationInstance.InstanceData(text="4")
)
`

轉換後的範例輸入：

`
{
'response': {'text': 'The answer is 4.'},
'reference': {'text': '4'}
}
`

Python 函式範例：

`
def evaluate(instance: dict[str, Any]) -> float:
if instance['response']['text'] == instance['reference']['text']:
return 1.0
return 0.0
`

CustomCodeExecutionSpec 也支援批次評估（EvalDataset RPC）與微調評估。輸入 jsonl 檔案中的每一行都會轉換為 dict\[str, Any\] 並傳遞給評估函式。

| JSON 表示法 |
|---|
| ``` { "codeExecutionRegion": string, "evaluationFunction": string } ``` |

## PointwiseMetricSpec

逐點指標的規格。
欄位 `customOutputFormatConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomOutputFormatConfig`)`` 選填。 CustomOutputFormatConfig 可自訂指標輸出。根據預設，指標會傳回分數與說明。設定此設定後，預設輸出會由下列其中一項取代： - 原始輸出字串。 - 根據使用者定義的結構描述剖析的輸出。若選擇自訂格式，對應指標結果中的 `score` 與 `explanation` 欄位將為空。
`metricPromptTemplate` `string` 必填。 逐點指標的指標提示詞範本。
`systemInstruction` `string` 選填。 逐點指標的系統指示。

| JSON 表示法 |
|---|
| ``` { "customOutputFormatConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomOutputFormatConfig`) }, "metricPromptTemplate": string, "systemInstruction": string } ``` |

## CustomOutputFormatConfig

自訂輸出格式設定的規格。
欄位 `custom_output_format_config` `Union type` 自訂輸出格式設定。 以下是互斥欄位的清單。回應中最多只會設定其中一個欄位： `returnRawOutput` `boolean` 選填。 是否傳回原始輸出。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // custom_output_format_config "returnRawOutput": boolean // Union type } ``` |

## PairwiseMetricSpec

成對指標的規格。
欄位 `candidateResponseFieldName` `string` 選填。 候選回應的欄位名稱。
`baselineResponseFieldName` `string` 選填。 基準回應的欄位名稱。
`customOutputFormatConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomOutputFormatConfig`)`` 選填。 CustomOutputFormatConfig 可自訂指標輸出。設定此設定後，預設輸出會由原始輸出字串取代。若選擇自訂格式，對應指標結果中的 `pairwiseChoice` 與 `explanation` 欄位將為空。
`metricPromptTemplate` `string` 必填。 成對指標的指標提示詞範本。
`systemInstruction` `string` 選填。 成對指標的系統指示。

| JSON 表示法 |
|---|
| ``` { "candidateResponseFieldName": string, "baselineResponseFieldName": string, "customOutputFormatConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#CustomOutputFormatConfig`) }, "metricPromptTemplate": string, "systemInstruction": string } ``` |

## ExactMatchSpec

此類型沒有欄位。
精確比對指標的規格 - 若預測與參考完全相符則傳回 1，否則傳回 0。

## BleuSpec

bleu 分數指標的規格 - 計算預測中 n-gram 相對於參考的精確率 - 傳回的分數範圍介於 0 到 1 之間。
欄位 `useEffectiveOrder` `boolean` 選填。 是否使用 useEffectiveOrder 來計算 bleu 分數。

| JSON 表示法 |
|---|
| ``` { "useEffectiveOrder": boolean } ``` |

## RougeSpec

rouge 分數指標的規格 - 計算預測中 n-gram 相對於參考的召回率 - 傳回的分數範圍介於 0 到 1 之間。
欄位 `rougeType` `string` 選填。 支援的 rouge 類型有 rougen\[1-9\]、rougeL 和 rougeLsum。
`useStemmer` `boolean` 選填。 是否使用詞幹提取器計算 rouge 分數。
`splitSummaries` `boolean` 選填。 使用 rougeLsum 時是否拆分摘要。

| JSON 表示法 |
|---|
| ``` { "rougeType": string, "useStemmer": boolean, "splitSummaries": boolean } ``` |

## MetricMetadata

關於此指標的中繼資料，用於視覺化與整理。
欄位 `title` `string` 選填。 此指標的使用者友善名稱。若未為已註冊的指標設定，則預設為該指標的顯示名稱。
`scoreRange` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ScoreRange`)`` 選填。 此指標可能的分數範圍，用於繪圖。
`otherMetadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 使用者定義屬性的彈性中繼資料。

| JSON 表示法 |
|---|
| ``` { "title": string, "scoreRange": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#ScoreRange`) }, "otherMetadata": { object } } ``` |

## ScoreRange

此指標可能的分數範圍，用於繪圖。
欄位 `description` `string` 選填。 分數的說明，解釋方向性等。
`min` `number` 必填。 分數範圍的最小值（包含此值）。
`max` `number` 必填。 分數範圍的最大值（包含此值）。
`step` `number` 選填。 範圍中離散步驟之間的距離。若未設定，則假設範圍是連續的。

| JSON 表示法 |
|---|
| ``` { "description": string, "min": number, "max": number, "step": number } ``` |
