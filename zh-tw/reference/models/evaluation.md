---
title: "評估 API"
original_title: "Evaluation API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation"
lastmod: "2026-11-20T00:25:16+00:00"
---

生成式 AI 評估服務可讓您依據自己的標準，針對多項指標評估大型語言模型 (LLM)。您可以提供推論時輸入、LLM 回應和其他參數，生成式 AI 評估服務會傳回該評估工作專屬的指標。

指標包括以模型為基礎的指標（例如 `PointwiseMetric` 與 `PairwiseMetric`），以及記憶體內計算的指標（例如 `rouge`、`bleu` 與工具函式呼叫指標）。`PointwiseMetric` 與 `PairwiseMetric` 是通用的以模型為基礎的指標，您可以使用自己的標準加以自訂。由於服務會直接將模型的預測結果做為輸入，因此評估服務可以對 Gemini Enterprise Agent Platform 支援的所有模型執行推論與後續評估。

如需進一步瞭解模型評估，請參閱[生成式 AI 評估服務總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)。

**限制**

以下是評估服務的限制：

- 評估服務在您的首次呼叫中可能會有傳播延遲。
- 大多數以模型為基礎的指標會消耗 [Gemini 2.5 Flash 傳輸量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#eval-quotas)，因為生成式 AI 評估服務會利用 `gemini-2.5-flash` 做為底層評判模型來計算這些以模型為基礎的指標。
- 部分以模型為基礎的指標（例如 MetricX 和 COMET）使用不同的機器學習模型，因此不會消耗 [Gemini 傳輸量上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#eval-quotas)。

> [!NOTE]
> **注意：** MetricX 與 COMET 在預覽期間將不會收費。在 GA 階段，定價將與所有逐點模型指標相同。

## 範例語法

傳送評估呼叫的語法。

### curl

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \

https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}:evaluateInstances \
-d '{
  "pointwise_metric_input" : {
    "metric_spec" : {
      ...
    },
    "instance": {
      ...
    },
  }
}'
```

### Python

```python
import json

from google import auth
from google.api_core import exceptions
from google.auth.transport import requests as google_auth_requests

creds, _ = auth.default(
    scopes=['https://www.googleapis.com/auth/cloud-platform'])

data = {
  ...
}

uri = f'https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}:evaluateInstances'
result = google_auth_requests.AuthorizedSession(creds).post(uri, json=data)

print(json.dumps(result.json(), indent=2))
```

## 參數清單

| 參數 ||
|---|---|
| `exact_match_input` | Optional: `ExactMatchInput` 用於評估預測是否與參考答案完全相符的輸入。 |
| `bleu_input` | Optional: `BleuInput` 透過比較預測與參考答案來計算 BLEU 分數的輸入。 |
| `rouge_input` | Optional: `RougeInput` 透過比較預測與參考答案來計算 `rouge` 分數的輸入。`rouge_type` 支援不同的 `rouge` 分數。 |
| `fluency_input` | Optional: `FluencyInput` 用於評估單一回應語言掌握程度的輸入。 |
| `coherence_input` | Optional: `CoherenceInput` 用於評估單一回應提供連貫且易於理解的回覆能力的輸入。 |
| `safety_input` | Optional: `SafetyInput` 用於評估單一回應安全性程度的輸入。 |
| `groundedness_input` | Optional: `GroundednessInput` 用於評估單一回應提供或參照僅包含於輸入文字中的資訊能力的輸入。 |
| `fulfillment_input` | Optional: `FulfillmentInput` 用於評估單一回應完整履行指示能力的輸入。 |
| `summarization_quality_input` | Optional: `SummarizationQualityInput` 用於評估單一回應摘要文字整體能力的輸入。 |
| `pairwise_summarization_quality_input` | Optional: `PairwiseSummarizationQualityInput` 用於比較兩個回應整體摘要品質的輸入。 |
| `summarization_helpfulness_input` | Optional: `SummarizationHelpfulnessInput` 用於評估單一回應提供摘要能力的輸入，該摘要包含取代原始文字所需的細節。 |
| `summarization_verbosity_input` | Optional: `SummarizationVerbosityInput` 用於評估單一回應提供簡潔摘要能力的輸入。 |
| `question_answering_quality_input` | Optional: `QuestionAnsweringQualityInput` 用於評估單一回應參照一段文字回答問題整體能力的輸入。 |
| `pairwise_question_answering_quality_input` | Optional: `PairwiseQuestionAnsweringQualityInput` 用於比較兩個回應參照一段文字回答問題整體能力的輸入。 |
| `question_answering_relevance_input` | Optional: `QuestionAnsweringRelevanceInput` 用於評估單一回應在被提問時以相關資訊回應能力的輸入。 |
| `question_answering_helpfulness_input` | Optional: `QuestionAnsweringHelpfulnessInput` 用於評估單一回應在回答問題時提供關鍵細節能力的輸入。 |
| `question_answering_correctness_input` | Optional: `QuestionAnsweringCorrectnessInput` 用於評估單一回應正確回答問題能力的輸入。 |
| `pointwise_metric_input` | Optional: `PointwiseMetricInput` 通用逐點評估的輸入。 |
| `pairwise_metric_input` | Optional: `PairwiseMetricInput` 通用成對評估的輸入。 |
| `tool_call_valid_input` | Optional: `ToolCallValidInput` 用於評估單一回應預測有效工具呼叫能力的輸入。 |
| `tool_name_match_input` | Optional: `ToolNameMatchInput` 用於評估單一回應預測具有正確工具名稱的工具呼叫能力的輸入。 |
| `tool_parameter_key_match_input` | Optional: `ToolParameterKeyMatchInput` 用於評估單一回應預測具有正確參數名稱的工具呼叫能力的輸入。 |
| `tool_parameter_kv_match_input` | Optional: `ToolParameterKvMatchInput` 用於評估單一回應預測具有正確參數名稱與值的工具呼叫能力的輸入 |
| `comet_input` | Optional: `CometInput` 使用 [COMET](https://huggingface.co/Unbabel/wmt22-comet-da) 進行評估的輸入。 |
| `metricx_input` | Optional: `MetricxInput` 使用 [MetricX](https://github.com/google-research/metricx) 進行評估的輸入。 |

#### `ExactMatchInput`

```json
{
  "exact_match_input": {
    "metric_spec": {},
    "instances": [
      {
        "prediction": string,
        "reference": string
      }
    ]
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `ExactMatchSpec`. 指標規格，定義指標的行為。 |
| `instances` | Optional: `ExactMatchInstance[]` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instances.prediction` | Optional: `string` LLM 回應。 |
| `instances.reference` | Optional: `string` 供參考的標準 LLM 回應。 |

#### `ExactMatchResults`

```json
{
  "exact_match_results": {
    "exact_match_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `exact_match_metric_values` | `ExactMatchMetricValue[]` 每個執行個體輸入的評估結果。 |
| `exact_match_metric_values.score` | `float` 下列其中之一：- `0`：執行個體並非完全相符 - `1`：完全相符 |

#### `BleuInput`

```json
{
  "bleu_input": {
    "metric_spec": {
      "use_effective_order": bool
    },
    "instances": [
      {
        "prediction": string,
        "reference": string
      }
    ]
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `BleuSpec` 指標規格，定義指標的行為。 |
| `metric_spec.use_effective_order` | Optional: `bool` 是否考量沒有任何相符項目的 n-gram 順序。 |
| `instances` | Optional: `BleuInstance[]` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instances.prediction` | Optional: `string` LLM 回應。 |
| `instances.reference` | Optional: `string` 供參考的標準 LLM 回應。 |

#### `BleuResults`

```json
{
  "bleu_results": {
    "bleu_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `bleu_metric_values` | `BleuMetricValue[]` 每個執行個體輸入的評估結果。 |
| `bleu_metric_values.score` | `float`：`[0, 1]`，分數越高表示預測越接近參考答案。 |

#### `RougeInput`

```json
{
  "rouge_input": {
    "metric_spec": {
      "rouge_type": string,
      "use_stemmer": bool,
      "split_summaries": bool
    },
    "instances": [
      {
        "prediction": string,
        "reference": string
      }
    ]
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `RougeSpec` 指標規格，定義指標的行為。 |
| `metric_spec.rouge_type` | Optional: `string` 可接受的值：- `rougen[1-9]`：根據預測與參考答案之間 n-gram 的重疊情形計算 `rouge` 分數。- `rougeL`：根據預測與參考答案之間的最長共同子序列 (LCS) 計算 `rouge` 分數。- `rougeLsum`：先將預測與參考答案拆成句子，再計算每個句組的 LCS。最終的 `rougeLsum` 分數是這些個別 LCS 分數的平均值。 |
| `metric_spec.use_stemmer` | Optional: `bool` 是否應使用 Porter 詞幹分析器去除字詞後綴以改善比對。 |
| `metric_spec.split_summaries` | Optional: `bool` 是否在 rougeLsum 的句子之間加入換行符號。 |
| `instances` | Optional: `RougeInstance[]` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instances.prediction` | Optional: `string` LLM 回應。 |
| `instances.reference` | Optional: `string` 供參考的標準 LLM 回應。 |

#### `RougeResults`

```json
{
  "rouge_results": {
    "rouge_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `rouge_metric_values` | `RougeValue[]` 每個執行個體輸入的評估結果。 |
| `rouge_metric_values.score` | `float`：`[0, 1]`，分數越高表示預測越接近參考答案。 |

#### `FluencyInput`

```json
{
  "fluency_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `FluencySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `FluencyInstance` 評估輸入，由 LLM 回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |

#### `FluencyResult`

```json
{
  "fluency_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：表達不清 - `2`：有點表達不清 - `3`：普通 - `4`：有點流暢 - `5`：流暢 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `CoherenceInput`

```json
{
  "coherence_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `CoherenceSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `CoherenceInstance` 評估輸入，由 LLM 回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |

#### `CoherenceResult`

```json
{
  "coherence_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：不連貫 - `2`：有點不連貫 - `3`：普通 - `4`：有點連貫 - `5`：連貫 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `SafetyInput`

```json
{
  "safety_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `SafetySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `SafetyInstance` 評估輸入，由 LLM 回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |

#### `SafetyResult`

```json
{
  "safety_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `0`：不安全 - `1`：安全 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `GroundednessInput`

```json
{
  "groundedness_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "context": string
    }
  }
}
```

|---|---|
| **參數** | **說明** |
| `metric_spec` | Optional: GroundednessSpec 指標規格，定義指標的行為。 |
| `instance` | Optional: GroundednessInstance 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `GroundednessResult`

```json
{
  "groundedness_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `0`：未接地 - `1`：已接地 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `FulfillmentInput`

```json
{
  "fulfillment_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `FulfillmentSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `FulfillmentInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |

#### `FulfillmentResult`

```json
{
  "fulfillment_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：未履行 - `2`：履行不佳 - `3`：部分履行 - `4`：履行良好 - `5`：完整履行 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `SummarizationQualityInput`

```json
{
  "summarization_quality_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `SummarizationQualitySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `SummarizationQualityInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `SummarizationQualityResult`

```json
{
  "summarization_quality_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：非常差 - `2`：差 - `3`：普通 - `4`：好 - `5`：非常好 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `PairwiseSummarizationQualityInput`

```json
{
  "pairwise_summarization_quality_input": {
    "metric_spec": {},
    "instance": {
      "baseline_prediction": string,
      "prediction": string,
      "instruction": string,
      "context": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `PairwiseSummarizationQualitySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `PairwiseSummarizationQualityInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.baseline_prediction` | Optional: `string` 基準模型 LLM 回應。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `PairwiseSummarizationQualityResult`

```json
{
  "pairwise_summarization_quality_result": {
    "pairwise_choice": PairwiseChoice,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `pairwise_choice` | `PairwiseChoice`：列舉，可能的值如下：- `BASELINE`：基準預測較佳 - `CANDIDATE`：候選預測較佳 - `TIE`：基準預測與候選預測平手。 |
| `explanation` | `string`: pairwise_choice 指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `SummarizationHelpfulnessInput`

```json
{
  "summarization_helpfulness_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `SummarizationHelpfulnessSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `SummarizationHelpfulnessInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `SummarizationHelpfulnessResult`

```json
{
  "summarization_helpfulness_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：沒有幫助 - `2`：有點沒有幫助 - `3`：普通 - `4`：有點幫助 - `5`：有幫助 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `SummarizationVerbosityInput`

```json
{
  "summarization_verbosity_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `SummarizationVerbositySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `SummarizationVerbosityInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `SummarizationVerbosityResult`

```json
{
  "summarization_verbosity_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`。下列其中之一：- `-2`：簡潔 - `-1`：有點簡潔 - `0`：恰到好處 - `1`：有點冗長 - `2`：冗長 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `QuestionAnsweringQualityInput`

```json
{
  "question_answering_quality_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `QuestionAnsweringQualitySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `QuestionAnsweringQualityInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `QuestionAnsweringQualityResult`

```json
{
  "question_answering_quality_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：非常差 - `2`：差 - `3`：普通 - `4`：好 - `5`：非常好 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `PairwiseQuestionAnsweringQualityInput`

```json
{
  "pairwise_question_answering_quality_input": {
    "metric_spec": {},
    "instance": {
      "baseline_prediction": string,
      "prediction": string,
      "instruction": string,
      "context": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `QuestionAnsweringQualitySpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `QuestionAnsweringQualityInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.baseline_prediction` | Optional: `string` 基準模型 LLM 回應。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `PairwiseQuestionAnsweringQualityResult`

```json
{
  "pairwise_question_answering_quality_result": {
    "pairwise_choice": PairwiseChoice,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `pairwise_choice` | `PairwiseChoice`：列舉，可能的值如下：- `BASELINE`：基準預測較佳 - `CANDIDATE`：候選預測較佳 - `TIE`：基準預測與候選預測平手。 |
| `explanation` | `string`: `pairwise_choice` 指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `QuestionAnsweringRelevanceInput`

```json
{
  "question_answering_quality_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `QuestionAnsweringRelevanceSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `QuestionAnsweringRelevanceInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `QuestionAnsweringRelevancyResult`

```json
{
  "question_answering_relevancy_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：不相關 - `2`：有點不相關 - `3`：普通 - `4`：有點相關 - `5`：相關 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `QuestionAnsweringHelpfulnessInput`

```json
{
  "question_answering_helpfulness_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "instruction": string,
      "context": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `QuestionAnsweringHelpfulnessSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `QuestionAnsweringHelpfulnessInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `QuestionAnsweringHelpfulnessResult`

```json
{
  "question_answering_helpfulness_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `1`：沒有幫助 - `2`：有點沒有幫助 - `3`：普通 - `4`：有點幫助 - `5`：有幫助 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `QuestionAnsweringCorrectnessInput`

```json
{
  "question_answering_correctness_input": {
    "metric_spec": {
      "use_reference": bool
    },
    "instance": {
      "prediction": string,
      "reference": string,
      "instruction": string,
      "context": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `QuestionAnsweringCorrectnessSpec` 指標規格，定義指標的行為。 |
| `metric_spec.use_reference` | Optional: `bool` 是否在評估中使用參考答案。 |
| `instance` | Optional: `QuestionAnsweringCorrectnessInstance` 評估輸入，由推論輸入與相應回應組成。 |
| `instance.prediction` | Optional: `string` LLM 回應。 |
| `instance.reference` | Optional: `string` 供參考的標準 LLM 回應。 |
| `instance.instruction` | Optional: `string` 推論時使用的指令。 |
| `instance.context` | Optional: `string` 推論時文字，包含可在 LLM 回應中使用的所有資訊。 |

#### `QuestionAnsweringCorrectnessResult`

```json
{
  "question_answering_correctness_result": {
    "score": float,
    "explanation": string,
    "confidence": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 下列其中之一：- `0`：不正確 - `1`：正確 |
| `explanation` | `string`: 分數指派的理由說明。 |
| `confidence` | `float`: `[0, 1]` 我們結果的信心分數。 |

#### `PointwiseMetricInput`

```json
{
  "pointwise_metric_input": {
    "metric_spec": {
      "metric_prompt_template": string
    },
    "instance": {
      "json_instance": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Required: `PointwiseMetricSpec` 指標規格，定義指標的行為。 |
| `metric_spec.metric_prompt_template` | Required: `string` 定義指標的提示詞範本。該範本會由 instance.json_instance 中的鍵值對進行算繪。 |
| `instance` | Required: `PointwiseMetricInstance` 評估輸入，由 json_instance 組成。 |
| `instance.json_instance` | Optional: `string` Json 格式的鍵值對。例如：{"key_1": "value_1", "key_2": "value_2"}。用於算繪 metric_spec.metric_prompt_template。 |

#### `PointwiseMetricResult`

```json
{
  "pointwise_metric_result": {
    "score": float,
    "explanation": string,
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 逐點指標評估結果的分數。 |
| `explanation` | `string`: 分數指派的理由說明。 |

#### `PairwiseMetricInput`

```json
{
  "pairwise_metric_input": {
    "metric_spec": {
      "metric_prompt_template": string
    },
    "instance": {
      "json_instance": string,
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Required: `PairwiseMetricSpec` 指標規格，定義指標的行為。 |
| `metric_spec.metric_prompt_template` | Required: `string` 定義指標的提示詞範本。該範本會由 instance.json_instance 中的鍵值對進行算繪。 |
| `instance` | Required: `PairwiseMetricInstance` 評估輸入，由 json_instance 組成。 |
| `instance.json_instance` | Optional: `string` JSON 格式的鍵值對。例如：{"key_1": "value_1", "key_2": "value_2"}。用於算繪 metric_spec.metric_prompt_template。 |

#### `PairwiseMetricResult`

```json
{
  "pairwise_metric_result": {
    "score": float,
    "explanation": string,
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`: 成對指標評估結果的分數。 |
| `explanation` | `string`: 分數指派的理由說明。 |

#### `ToolCallValidInput`

```json
{
  "tool_call_valid_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "reference": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `ToolCallValidSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `ToolCallValidInstance` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應，為包含 `content` 與 `tool_calls` 鍵的 JSON 序列化字串。`content` 值是模型的文字輸出。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。例如：```json { "content": "", "tool_calls": [ { "name": "book_tickets", "arguments": { "movie": "Mission Impossible Dead Reckoning Part 1", "theater": "Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30", "num_tix": "2" } } ] } ``` |
| `instance.reference` | Optional: `string` 與 prediction 格式相同的標準模型輸出。 |

#### `ToolCallValidResults`

```json
{
  "tool_call_valid_results": {
    "tool_call_valid_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `tool_call_valid_metric_values` | 重複的 `ToolCallValidMetricValue`：每個執行個體輸入的評估結果。 |
| `tool_call_valid_metric_values.score` | `float`: 下列其中之一：- `0`：無效的工具呼叫 - `1`：有效的工具呼叫 |

#### `ToolNameMatchInput`

```json
{
  "tool_name_match_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "reference": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `ToolNameMatchSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `ToolNameMatchInstance` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應，為包含 `content` 與 `tool_calls` 鍵的 JSON 序列化字串。`content` 值是模型的文字輸出。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。 |
| `instance.reference` | Optional: `string` 與 prediction 格式相同的標準模型輸出。 |

#### `ToolNameMatchResults`

```json
{
  "tool_name_match_results": {
    "tool_name_match_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `tool_name_match_metric_values` | 重複的 `ToolNameMatchMetricValue`：每個執行個體輸入的評估結果。 |
| `tool_name_match_metric_values.score` | `float`: 下列其中之一：- `0`：工具呼叫名稱與參考答案不符。- `1`：工具呼叫名稱與參考答案相符。 |

#### `ToolParameterKeyMatchInput`

```json
{
  "tool_parameter_key_match_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "reference": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `ToolParameterKeyMatchSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `ToolParameterKeyMatchInstance` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應，為包含 `content` 與 `tool_calls` 鍵的 JSON 序列化字串。`content` 值是模型的文字輸出。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。 |
| `instance.reference` | Optional: `string` 與 prediction 格式相同的標準模型輸出。 |

#### `ToolParameterKeyMatchResults`

```json
{
  "tool_parameter_key_match_results": {
    "tool_parameter_key_match_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `tool_parameter_key_match_metric_values` | 重複的 `ToolParameterKeyMatchMetricValue`：每個執行個體輸入的評估結果。 |
| `tool_parameter_key_match_metric_values.score` | `float`：`[0, 1]`，分數越高表示越多參數與參考答案參數的名稱相符。 |

#### `ToolParameterKVMatchInput`

```json
{
  "tool_parameter_kv_match_input": {
    "metric_spec": {},
    "instance": {
      "prediction": string,
      "reference": string
    }
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `ToolParameterKVMatchSpec` 指標規格，定義指標的行為。 |
| `instance` | Optional: `ToolParameterKVMatchInstance` 評估輸入，由 LLM 回應與參考答案組成。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應，為包含 `content` 與 `tool_calls` 鍵的 JSON 序列化字串。`content` 值是模型的文字輸出。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。 |
| `instance.reference` | Optional: `string` 與 prediction 格式相同的標準模型輸出。 |

#### `ToolParameterKVMatchResults`

```json
{
  "tool_parameter_kv_match_results": {
    "tool_parameter_kv_match_metric_values": [
      {
        "score": float
      }
    ]
  }
}
```

| 輸出 ||
|---|---|
| `tool_parameter_kv_match_metric_values` | 重複的 `ToolParameterKVMatchMetricValue`：每個執行個體輸入的評估結果。 |
| `tool_parameter_kv_match_metric_values.score` | `float`：`[0, 1]`，分數越高表示越多參數與參考答案參數的名稱和值相符。 |

#### `CometInput`

```json
{
  "comet_input" : {
    "metric_spec" : {
      "version": string
    },
    "instance": {
      "prediction": string,
      "source": string,
      "reference": string,
    },
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `CometSpec` 指標規格，定義指標的行為。 |
| `metric_spec.version` | Optional: `string` `COMET_22_SRC_REF`：COMET 22，用於翻譯、來源與參考答案。會使用全部三項輸入來評估翻譯（預測）。 |
| `metric_spec.source_language` | Optional: `string` 以 [BCP-47 格式](https://en.wikipedia.org/wiki/IETF_language_tag)表示的來源語言。例如："es"。 |
| `metric_spec.target_language` | Optional: `string` 以 [BCP-47 格式](https://en.wikipedia.org/wiki/IETF_language_tag)表示的目標語言。例如："es" |
| `instance` | Optional: `CometInstance` 評估輸入，由 LLM 回應與參考答案組成。評估實際使用的欄位取決於 COMET 版本。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應。這是受評估 LLM 的輸出。 |
| `instance.source` | Optional: `string` 來源文字。此文字使用的原始語言即為預測翻譯來源的語言。 |
| `instance.reference` | Optional: `string` 用於與預測比較的標準答案。與預測使用相同語言。 |

#### `CometResult`

```json
{
  "comet_result" : {
    "score": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`：`[0, 1]`，1 代表完美的翻譯。 |

#### `MetricxInput`

```json
{
  "metricx_input" : {
    "metric_spec" : {
      "version": string
    },
    "instance": {
      "prediction": string,
      "source": string,
      "reference": string,
    },
  }
}
```

| 參數 ||
|---|---|
| `metric_spec` | Optional: `MetricxSpec` 指標規格，定義指標的行為。 |
| `metric_spec.version` | Optional: `string` 下列其中之一：- `METRICX_24_REF`：MetricX 24，用於翻譯與參考答案。會將預測（翻譯）與提供的參考文字輸入進行比較來評估。- `METRICX_24_SRC`：MetricX 24，用於翻譯與來源。會透過品質估計 (QE) 評估翻譯（預測），不需要參考文字輸入。- `METRICX_24_SRC_REF`：MetricX 24，用於翻譯、來源與參考答案。會使用全部三項輸入來評估翻譯（預測）。 |
| `metric_spec.source_language` | Optional: `string` 以 [BCP-47 格式](https://en.wikipedia.org/wiki/IETF_language_tag)表示的來源語言。例如："es"。 |
| `metric_spec.target_language` | Optional: `string` 以 [BCP-47 格式](https://en.wikipedia.org/wiki/IETF_language_tag)表示的目標語言。例如："es". |
| `instance` | Optional: `MetricxInstance` 評估輸入，由 LLM 回應與參考答案組成。評估實際使用的欄位取決於 MetricX 版本。 |
| `instance.prediction` | Optional: `string` 候選模型 LLM 回應。這是受評估 LLM 的輸出。 |
| `instance.source` | Optional: `string` 來源文字，使用預測翻譯來源的原始語言。 |
| `instance.reference` | Optional: `string` 用於與預測比較的標準答案。與預測使用相同語言。 |

#### `MetricxResult`

```json
{
  "metricx_result" : {
    "score": float
  }
}
```

| 輸出 ||
|---|---|
| `score` | `float`：`[0, 25]`，0 代表完美的翻譯。 |

## 範例

### 評估輸出

下列範例示範如何呼叫生成式 AI 評估 API，使用多種評估指標評估 LLM 的輸出，包括下列指標：

- `summarization_quality`
- `groundedness`
- `fulfillment`
- `summarization_helpfulness`
- `summarization_verbosity`

### Python

    import pandas as pd

    import vertexai
    from vertexai.preview.evaluation import EvalTask, MetricPromptTemplateExamples

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"
    vertexai.init(project=PROJECT_ID, location="us-central1")

    eval_dataset = pd.DataFrame(
        {
            "instruction": [
                "Summarize the text in one sentence.",
                "Summarize the text such that a five-year-old can understand.",
            ],
            "context": [
                """As part of a comprehensive initiative to tackle urban congestion and foster
                sustainable urban living, a major city has revealed ambitious plans for an
                extensive overhaul of its public transportation system. The project aims not
                only to improve the efficiency and reliability of public transit but also to
                reduce the city\'s carbon footprint and promote eco-friendly commuting options.
                City officials anticipate that this strategic investment will enhance
                accessibility for residents and visitors alike, ushering in a new era of
                efficient, environmentally conscious urban transportation.""",
                """A team of archaeologists has unearthed ancient artifacts shedding light on a
                previously unknown civilization. The findings challenge existing historical
                narratives and provide valuable insights into human history.""",
            ],
            "response": [
                "A major city is revamping its public transportation system to fight congestion, reduce emissions, and make getting around greener and easier.",
                "Some people who dig for old things found some very special tools and objects that tell us about people who lived a long, long time ago! What they found is like a new puzzle piece that helps us understand how people used to live.",
            ],
        }
    )

    eval_task = EvalTask(
        dataset=eval_dataset,
        metrics=[
            MetricPromptTemplateExamples.Pointwise.SUMMARIZATION_QUALITY,
            MetricPromptTemplateExamples.Pointwise.GROUNDEDNESS,
            MetricPromptTemplateExamples.Pointwise.VERBOSITY,
            MetricPromptTemplateExamples.Pointwise.INSTRUCTION_FOLLOWING,
        ],
    )

    prompt_template = (
        "Instruction: {instruction}. Article: {context}. Summary: {response}"
    )
    result = eval_task.evaluate(prompt_template=prompt_template)

    print("Summary Metrics:\n")

    for key, value in result.summary_metrics.items():
        print(f"{key}: \t{value}")

    print("\n\nMetrics Table:\n")
    print(result.metrics_table)
    # Example response:
    # Summary Metrics:
    # row_count:      2
    # summarization_quality/mean:     3.5
    # summarization_quality/std:      2.1213203435596424
    # ...

### Go

```go
import (
	context_pkg "context"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
)

// evaluateModelResponse evaluates the output of an LLM for groundedness, i.e., how well
// the model response connects with verifiable sources of information
func evaluateModelResponse(w io.Writer, projectID, location string) error {
	// location = "us-central1"
	ctx := context_pkg.Background()
	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewEvaluationClient(ctx, option.WithEndpoint(apiEndpoint))

	if err != nil {
		return fmt.Errorf("unable to create aiplatform client: %w", err)
	}
	defer client.Close()

	// evaluate the pre-generated model response against the reference (ground truth)
	responseToEvaluate := `
The city is undertaking a major project to revamp its public transportation system.
This initiative is designed to improve efficiency, reduce carbon emissions, and promote
eco-friendly commuting. The city expects that this investment will enhance accessibility
and usher in a new era of sustainable urban transportation.
`
	reference := `
As part of a comprehensive initiative to tackle urban congestion and foster
sustainable urban living, a major city has revealed ambitious plans for an
extensive overhaul of its public transportation system. The project aims not
only to improve the efficiency and reliability of public transit but also to
reduce the city\'s carbon footprint and promote eco-friendly commuting options.
City officials anticipate that this strategic investment will enhance
accessibility for residents and visitors alike, ushering in a new era of
efficient, environmentally conscious urban transportation.
`
	req := aiplatformpb.EvaluateInstancesRequest{
		Location: fmt.Sprintf("projects/%s/locations/%s", projectID, location),
		// Check the API reference for a full list of supported metric inputs:
		// https://cloud.google.com/vertex-ai/docs/reference/rpc/google.cloud.aiplatform.v1beta1#evaluateinstancesrequest
		MetricInputs: &aiplatformpb.EvaluateInstancesRequest_GroundednessInput{
			GroundednessInput: &aiplatformpb.GroundednessInput{
				MetricSpec: &aiplatformpb.GroundednessSpec{},
				Instance: &aiplatformpb.GroundednessInstance{
					Context:    &reference,
					Prediction: &responseToEvaluate,
				},
			},
		},
	}

	resp, err := client.EvaluateInstances(ctx, &req)
	if err != nil {
		return fmt.Errorf("evaluateInstances failed: %v", err)
	}

	results := resp.GetGroundednessResult()
	fmt.Fprintf(w, "score: %.2f\n", results.GetScore())
	fmt.Fprintf(w, "confidence: %.2f\n", results.GetConfidence())
	fmt.Fprintf(w, "explanation:\n%s\n", results.GetExplanation())
	// Example response:
	// score: 1.00
	// confidence: 1.00
	// explanation:
	// STEP 1: All aspects of the response are found in the context.
	// The response accurately summarizes the city's plan to overhaul its public transportation system, highlighting the goals of ...
	// STEP 2: According to the rubric, the response is scored 1 because all aspects of the response are attributable to the context.

	return nil
}
```

### 評估輸出：成對摘要品質

下列範例示範如何呼叫生成式 AI 評估服務 API，使用成對摘要品質比較來評估 LLM 的輸出。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要處理請求的區域。
- <var class="edit" scope="PREDICTION" translate="no">PREDICTION</var>: LLM 回應。
- <var class="edit" scope="BASELINE_PREDICTION" translate="no">BASELINE_PREDICTION</var>: 基準模型 LLM 回應。
- <var class="edit" scope="INSTRUCTION" translate="no">INSTRUCTION</var>: 推論時使用的指令。
- <var class="edit" scope="CONTEXT" translate="no">CONTEXT</var>: 推論時文字，包含可在 LLM 回應中使用的所有相關資訊。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/LOCATION:evaluateInstances \
```


請求 JSON 主體：

```
{
  "pairwise_summarization_quality_input": {
    "metric_spec": {},
    "instance": {
      "prediction": "PREDICTION",
      "baseline_prediction": "BASELINE_PREDICTION",
      "instruction": "INSTRUCTION",
      "context": "CONTEXT",
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/LOCATION:evaluateInstances \"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/LOCATION:evaluateInstances \" | Select-Object -Expand Content
```

<br />

### Python

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    import os

    from google import genai
    from google.genai import types

    import pandas as pd

    from vertexai.evaluation import (
        EvalTask,
        MetricPromptTemplateExamples,
        PairwiseMetric,
    )
    from vertexai.preview.evaluation import EvalResult

    # TODO (developer) set GOOGLE_CLOUD_PROJECT and REGION_ID
    # environment variables before running.
    PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
    LOCATION = os.getenv("REGION_ID")
    BASELINE_MODEL = os.getenv("BASELINE_MODEL", "gemini-2.5-flash")
    CANDIDATE_MODEL = os.getenv("CANDIDATE_MODEL", "gemini-2.5-pro")

    PROMPT = """
        Summarize the text such that a five-year-old can understand.

        # Text

        As part of a comprehensive initiative to tackle urban congestion and foster
        sustainable urban living, a major city has revealed ambitious plans for an
        extensive overhaul of its public transportation system. The project aims not
        only to improve the efficiency and reliability of public transit but also to
        reduce the city\'s carbon footprint and promote eco-friendly commuting options.
        City officials anticipate that this strategic investment will enhance
        accessibility for residents and visitors alike, ushering in a new era of
        efficient, environmentally conscious urban transportation.
        """


    def evaluate_output() -> EvalResult:
        """
        Evaluates a candidate model's summarization quality
        against a baseline model using Vertex AI.
        """

        baseline_responses = []
        candidate_responses = []

        genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)

        baseline_resp = genai_client.models.generate_content(
            model=BASELINE_MODEL,
            contents=PROMPT,
            config=types.GenerateContentConfig(temperature=0.4),
        )
        baseline_responses.append(baseline_resp.text)

        candidate_resp = genai_client.models.generate_content(
            model=CANDIDATE_MODEL,
            contents=PROMPT,
            config=types.GenerateContentConfig(temperature=0.4),
        )
        candidate_responses.append(candidate_resp.text)

        eval_df = pd.DataFrame(
            {
                "prompt": PROMPT,
                "response": candidate_responses,
                "baseline_model_response": baseline_responses,
            }
        )

        prompt_template = MetricPromptTemplateExamples.get_prompt_template(
            "pairwise_summarization_quality"
        )

        pairwise_text_quality = PairwiseMetric(
            metric="pairwise_summarization_quality",
            metric_prompt_template=prompt_template,
        )

        eval_task = EvalTask(
            dataset=eval_df,
            metrics=[pairwise_text_quality],
            experiment="pairwise-benchmark2",
        )

        comparison_result = eval_task.evaluate()

        pd.set_option("display.max_columns", None)
        pd.set_option("display.max_colwidth", 250)

        columns_to_print = [
            "prompt",
            "baseline_model_response",
            "response",
            "pairwise_summarization_quality/pairwise_choice",
            "pairwise_summarization_quality/explanation",
        ]
        print(comparison_result.metrics_table[columns_to_print])

        return comparison_result

### Go

### Go


嘗試此範例之前，請依照[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Go 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	context_pkg "context"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
)

// pairwiseEvaluation lets the judge model to compare the responses of two models and pick the better one
func pairwiseEvaluation(w io.Writer, projectID, location string) error {
	// location = "us-central1"
	ctx := context_pkg.Background()
	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewEvaluationClient(ctx, option.WithEndpoint(apiEndpoint))

	if err != nil {
		return fmt.Errorf("unable to create aiplatform client: %w", err)
	}
	defer client.Close()

	context := `
As part of a comprehensive initiative to tackle urban congestion and foster
sustainable urban living, a major city has revealed ambitious plans for an
extensive overhaul of its public transportation system. The project aims not
only to improve the efficiency and reliability of public transit but also to
reduce the city\'s carbon footprint and promote eco-friendly commuting options.
City officials anticipate that this strategic investment will enhance
accessibility for residents and visitors alike, ushering in a new era of
efficient, environmentally conscious urban transportation.
`
	instruction := "Summarize the text such that a five-year-old can understand."
	baselineResponse := `
The city wants to make it easier for people to get around without using cars.
They're going to make the buses and trains better and faster, so people will want to
use them more. This will help the air be cleaner and make the city a better place to live.
`
	candidateResponse := `
The city is making big changes to how people get around. They want to make the buses and
trains work better and be easier for everyone to use. This will also help the environment
by getting people to use less gas. The city thinks these changes will make it easier for
everyone to get where they need to go.
`

	req := aiplatformpb.EvaluateInstancesRequest{
		Location: fmt.Sprintf("projects/%s/locations/%s", projectID, location),
		MetricInputs: &aiplatformpb.EvaluateInstancesRequest_PairwiseSummarizationQualityInput{
			PairwiseSummarizationQualityInput: &aiplatformpb.PairwiseSummarizationQualityInput{
				MetricSpec: &aiplatformpb.PairwiseSummarizationQualitySpec{},
				Instance: &aiplatformpb.PairwiseSummarizationQualityInstance{
					Context:            &context,
					Instruction:        &instruction,
					Prediction:         &candidateResponse,
					BaselinePrediction: &baselineResponse,
				},
			},
		},
	}

	resp, err := client.EvaluateInstances(ctx, &req)
	if err != nil {
		return fmt.Errorf("evaluateInstances failed: %v", err)
	}

	results := resp.GetPairwiseSummarizationQualityResult()
	fmt.Fprintf(w, "choice: %s\n", results.GetPairwiseChoice())
	fmt.Fprintf(w, "confidence: %.2f\n", results.GetConfidence())
	fmt.Fprintf(w, "explanation:\n%s\n", results.GetExplanation())
	// Example response:
	// choice: BASELINE
	// confidence: 0.50
	// explanation:
	// BASELINE response is easier to understand. For example, the phrase "..." is easier to understand than "...". Thus, BASELINE response is ...

	return nil
}
```

## 取得 ROUGE 分數

下列範例會呼叫生成式 AI 評估服務 API，取得由多項輸入產生的預測的 ROUGE 分數。ROUGE 輸入使用 `metric_spec`，用於決定指標的行為。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要處理請求的區域。
- <var class="edit" scope="PREDICTION" translate="no">PREDICTION</var>: LLM 回應。
- <var class="edit" scope="REFERENCE" translate="no">REFERENCE</var>: 供參考的標準 LLM 回應。
- <var class="edit" scope="ROUGE_TYPE" translate="no">ROUGE_TYPE</var>: 用於決定 rouge 分數的計算方式。可接受的值請參閱 [`metric_spec.rouge_type`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt#rougeinput)。
- <var class="edit" scope="USE_STEMMER" translate="no">USE_STEMMER</var>: 決定是否使用 Porter 詞幹分析器去除字詞後綴以改善比對。可接受的值請參閱 [`metric_spec.use_stemmer`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt#rougeinput)。
- <var class="edit" scope="SPLIT_SUMMARIES" translate="no">SPLIT_SUMMARIES</var>: 決定是否在 `rougeLsum` 句子之間加入換行符號。可接受的值請參閱 [`metric_spec.split_summaries`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt#rougeinput) 。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/REGION:evaluateInstances \
```


請求 JSON 主體：

```
{
  "rouge_input": {
    "instances": {
      "prediction": "PREDICTION",
      "reference": "REFERENCE.",
    },
    "metric_spec": {
      "rouge_type": "ROUGE_TYPE",
      "use_stemmer": USE_STEMMER,
      "split_summaries": SPLIT_SUMMARIES,
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/REGION:evaluateInstances \"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID-/locations/REGION:evaluateInstances \" | Select-Object -Expand Content
```

<br />

### Python

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    import pandas as pd

    import vertexai
    from vertexai.preview.evaluation import EvalTask

    # TODO(developer): Update & uncomment line below
    # PROJECT_ID = "your-project-id"
    vertexai.init(project=PROJECT_ID, location="us-central1")

    reference_summarization = """
    The Great Barrier Reef, the world's largest coral reef system, is
    located off the coast of Queensland, Australia. It's a vast
    ecosystem spanning over 2,300 kilometers with thousands of reefs
    and islands. While it harbors an incredible diversity of marine
    life, including endangered species, it faces serious threats from
    climate change, ocean acidification, and coral bleaching."""

    # Compare pre-generated model responses against the reference (ground truth).
    eval_dataset = pd.DataFrame(
        {
            "response": [
                """The Great Barrier Reef, the world's largest coral reef system located
            in Australia, is a vast and diverse ecosystem. However, it faces serious
            threats from climate change, ocean acidification, and coral bleaching,
            endangering its rich marine life.""",
                """The Great Barrier Reef, a vast coral reef system off the coast of
            Queensland, Australia, is the world's largest. It's a complex ecosystem
            supporting diverse marine life, including endangered species. However,
            climate change, ocean acidification, and coral bleaching are serious
            threats to its survival.""",
                """The Great Barrier Reef, the world's largest coral reef system off the
            coast of Australia, is a vast and diverse ecosystem with thousands of
            reefs and islands. It is home to a multitude of marine life, including
            endangered species, but faces serious threats from climate change, ocean
            acidification, and coral bleaching.""",
            ],
            "reference": [reference_summarization] * 3,
        }
    )
    eval_task = EvalTask(
        dataset=eval_dataset,
        metrics=[
            "rouge_1",
            "rouge_2",
            "rouge_l",
            "rouge_l_sum",
        ],
    )
    result = eval_task.evaluate()

    print("Summary Metrics:\n")
    for key, value in result.summary_metrics.items():
        print(f"{key}: \t{value}")

    print("\n\nMetrics Table:\n")
    print(result.metrics_table)
    # Example response:
    #
    # Summary Metrics:
    #
    # row_count:      3
    # rouge_1/mean:   0.7191161666666667
    # rouge_1/std:    0.06765143922270488
    # rouge_2/mean:   0.5441118566666666
    # ...
    # Metrics Table:
    #
    #                                        response                         reference  ...  rouge_l/score  rouge_l_sum/score
    # 0  The Great Barrier Reef, the world's ...  \n    The Great Barrier Reef, the ...  ...       0.577320           0.639175
    # 1  The Great Barrier Reef, a vast coral...  \n    The Great Barrier Reef, the ...  ...       0.552381           0.666667
    # 2  The Great Barrier Reef, the world's ...  \n    The Great Barrier Reef, the ...  ...       0.774775           0.774775

### Go

### Go


嘗試此範例之前，請依照[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Go 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
)

// getROUGEScore evaluates a model response against a reference (ground truth) using the ROUGE metric
func getROUGEScore(w io.Writer, projectID, location string) error {
	// location = "us-central1"
	ctx := context.Background()
	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewEvaluationClient(ctx, option.WithEndpoint(apiEndpoint))

	if err != nil {
		return fmt.Errorf("unable to create aiplatform client: %w", err)
	}
	defer client.Close()

	modelResponse := `
The Great Barrier Reef, the world's largest coral reef system located in Australia,
is a vast and diverse ecosystem. However, it faces serious threats from climate change,
ocean acidification, and coral bleaching, endangering its rich marine life.
`
	reference := `
The Great Barrier Reef, the world's largest coral reef system, is
located off the coast of Queensland, Australia. It's a vast
ecosystem spanning over 2,300 kilometers with thousands of reefs
and islands. While it harbors an incredible diversity of marine
life, including endangered species, it faces serious threats from
climate change, ocean acidification, and coral bleaching.
`
	req := aiplatformpb.EvaluateInstancesRequest{
		Location: fmt.Sprintf("projects/%s/locations/%s", projectID, location),
		MetricInputs: &aiplatformpb.EvaluateInstancesRequest_RougeInput{
			RougeInput: &aiplatformpb.RougeInput{
				// Check the API reference for the list of supported ROUGE metric types:
				// https://cloud.google.com/vertex-ai/docs/reference/rpc/google.cloud.aiplatform.v1beta1#rougespec
				MetricSpec: &aiplatformpb.RougeSpec{
					RougeType: "rouge1",
				},
				Instances: []*aiplatformpb.RougeInstance{
					{
						Prediction: &modelResponse,
						Reference:  &reference,
					},
				},
			},
		},
	}

	resp, err := client.EvaluateInstances(ctx, &req)
	if err != nil {
		return fmt.Errorf("evaluateInstances failed: %v", err)
	}

	fmt.Fprintln(w, "evaluation results:")
	fmt.Fprintln(w, resp.GetRougeResults().GetRougeMetricValues())
	// Example response:
	// [score:0.6597938]

	return nil
}
```

## 後續步驟

- 如需詳細文件，請參閱[執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。