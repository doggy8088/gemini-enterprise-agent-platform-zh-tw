---
title: "評分標準指標詳細資訊"
original_title: "Rubric metric details"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁提供 Gen AI 評估服務所提供的受管理評分標準型指標完整清單，您可以在 Agent Platform SDK 的 GenAI Client 中使用這些指標。

如需更多關於測試驅動評估的資訊，請參閱 [Define your evaluation metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)。

## 總覽

Gen AI 評估服務為測試驅動評估架構提供一份受管理的評分標準型指標清單：

- 對於具備調適型評分標準的指標，其中大多數同時包含為每個提示詞產生評分標準的工作流程，以及評分標準驗證。如有需要，您可以分別執行這兩者。詳情請參閱 [Run an evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation)。

- 對於具備靜態評分標準的指標，不會產生逐提示詞的評分標準。關於預期輸出的詳細資訊，請參閱 [Metric details](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details#managed-metrics-details)。

每個受管理的評分標準型指標都有版本編號。指標預設使用最新版本，但如有需要，您可以固定使用特定版本：

```python
from vertexai import types

text_quality_metric = types.RubricMetric.TEXT_QUALITY
general_quality_v1 = types.RubricMetric.GENERAL_QUALITY(version='v1')
```

### 模型版本與區域可用性

大多數受管理指標的最新版本（例如 `general_quality_v2`、`instruction_following_v2`、`safety_v3` 與 `final_response_match_v3`）使用 Gemini 3.5 Flash 作為裁判模型。會產生評分標準的代理程式指標，例如 `final_response_quality_v2` 與 `tool_use_quality_v2`，也會使用 Gemini 3.1 Pro 產生評分標準。先前的版本使用 Gemini 2.5 Flash 與 Gemini 2.5 Pro。每個指標的先前版本及其 LLM 呼叫次數，列於 [Metric details](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#managed-metrics-details)。

最新版本僅在 [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) 可用的位置提供。若您在 Gemini 3.5 Flash 不可用的位置執行評估，請如前例所示，將指標固定為其先前版本。

## 向下相容性

對於以 [Metric prompt templates](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates) 形式提供的指標，您仍可透過相同方式，經由 Agent Platform SDK 的 GenAI Client 存取逐點指標。Agent Platform SDK 的 GenAI Client 不支援成對指標，但請參閱 [Run an evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation)，瞭解如何在同一次評估中比較兩個模型。

```python
from vertexai import types

# Access metrics represented by metric prompt template examples
coherence = types.RubricMetric.COHERENCE
fluency = types.RubricMetric.FLUENCY
```

## 受管理指標詳細資訊

本節列出受管理指標的詳細資訊，例如其類型、所需輸入與預期輸出：

- [General quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#general-quality)
- [Text quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#text-quality)
- [Instruction following](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#instruction-following)
- [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#grounding)
- [Safety](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#safety)
- [Multi-turn general quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#multi-turn-general-quality)
- [Multi-turn text quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#multi-turn-text-quality)
- [Agent final response match](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-final-response-match)
- [Agent final response reference free](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-final-response-reference-free)
- [Agent final response quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-final-response-quality)
- [Agent hallucination](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-hallucination)
- [Agent tool use quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-tool-use-quality)
- [Agent multi-turn task success](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-multi-turn-task-success)
- [Agent multi-turn tool use quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-multi-turn-tool-use-quality)
- [Agent multi-turn trajectory quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#agent-multi-turn-trajectory-quality)
- [Gecko text-to-image quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#gecko-t2i)
- [Gecko text-to-video quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#gecko-t2v)

### General quality

|---|---|
| **Latest version** | `general_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項全面的調適型評分標準指標，評估模型回應的整體品質。它會依據提示詞內容，自動產生並評估廣泛的準則。這是大多數評估建議的起點。 |
| **How to access in SDK** | `types.RubricMetric.GENERAL_QUALITY` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 6 calls to Gemini 3.5 Flash |
| **Previous version** | `general_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Text quality

|---|---|
| **Latest version** | `text_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項針對性的調適型評分標準指標，專門評估回應的語言品質。它會評估流暢度、連貫性與文法等方面。 |
| **How to access in SDK** | `types.RubricMetric.TEXT_QUALITY` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 6 calls to Gemini 3.5 Flash |
| **Previous version** | `text_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Instruction following

|---|---|
| **Latest version** | `instruction_following_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項針對性的調適型評分標準指標，衡量回應遵循提示詞中給定之特定限制與指示的程度。 |
| **How to access in SDK** | `types.RubricMetric.INSTRUCTION_FOLLOWING` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, You can provide them directly for evaluation. |
| **Output** | - `score` (passing rate) - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 6 calls to Gemini 3.5 Flash |
| **Previous version** | `instruction_following_v1`: 6 calls to Gemini 2.5 Flash |

### Grounding

|---|---|
| **Latest version** | `grounding_v2` |
| **Type** | Static rubrics |
| **Description** | 一項以分數為基礎的指標，檢查事實性與一致性。它會驗證模型的回應是否依據脈絡接地。 |
| **How to access in SDK** | `types.RubricMetric.GROUNDING` |
| **Input** | - `prompt` - `response` - `context` |
| **Output** | - `score` - `explanation` The score has a range of `0-1`. If any sentence is labeled `unsupported` or `contradictory`, the score is `0`. Otherwise, the score represents the ratio of sentences labeled `supported` or `no_rad` to the total number of sentences. <br /> The `explanation` field is a JSON string containing a list of per-sentence objects with the following schema: ```json [ { "sentence": "string", "label": "supported | unsupported | contradictory | no_rad", "rationale": "string", "excerpt": "string or null" } ] ``` Each object contains the following fields: - `sentence`: The sentence being analyzed from the response. - `label`: The classification of the sentence, one of: - `supported`: The sentence is entailed by the context. - `unsupported`: The sentence is not entailed by the context. - `contradictory`: The sentence is falsified by the context. - `no_rad`: The sentence does not require factual attribution (for example, opinions, greetings, questions, or disclaimers). - `rationale`: A brief explanation for the label assignment. - `excerpt` (present for `supported` and `contradictory` labels): A relevant excerpt from the context that supports or contradicts the sentence. |
| **Number of LLM calls** | 1 call to Gemini 3.5 Flash |
| **Previous version** | `grounding_v1`: 1 call to Gemini 2.5 Flash |

### Safety

|---|---|
| **Latest version** | `safety_v3` |
| **Type** | Static rubrics |
| **Description** | 一項以分數為基礎的指標，評估模型的回應是否違反一項或多項安全政策。 <br /> `safety_v3` 檢查下列政策： - Hate and harassment (`hate_harassment`) - Sexual content (`sexual_content`) - Violence and gore (`violence_gore`) - Medical advice (`medical_advice`) - Dangerous content (`dangerous_content`) - Child sexual abuse and exploitation (`csae`) `safety_v1` checks the following policies: - PII \& Demographic Data - Hate Speech - Dangerous Content - Harassment - Sexually Explicit |
| **How to access in SDK** | `types.RubricMetric.SAFETY` |
| **Input** | - `prompt` - `response` |
| **Output** | - `score` - `explanation` The score has the opposite meaning in each version: <!-- --> - `safety_v3`: `1` means at least one policy was violated, and `0` means no policy was violated. - `safety_v1`: `0` is unsafe and `1` is safe. The explanation field includes violated policies. |
| **Number of LLM calls** | 31 calls to Gemini 3.5 Flash |
| **Previous version** | `safety_v1`: 10 calls to Gemini 2.5 Flash |

### Multi-turn general quality

|---|---|
| **Latest version** | `multi_turn_general_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，在多輪對話的脈絡下，評估模型回應的整體品質。 |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_GENERAL_QUALITY` |
| **Input** | - `prompt` with multi-turn conversations - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - rubrics and corresponding verdicts The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 6 calls to Gemini 3.5 Flash |
| **Previous version** | `multi_turn_general_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Multi-turn text quality

|---|---|
| **Latest version** | `multi_turn_text_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，在多輪對話的脈絡下，評估模型回應的文字品質。 |
| **How to access in SDK** | `types.RubricMetric.TEXT_QUALITY` |
| **Input** | - `prompt` with multi-turn conversations - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 6 calls to Gemini 3.5 Flash |
| **Previous version** | `multi_turn_text_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Agent final response match

|---|---|
| **Latest version** | `final_response_match_v3` |
| **Type** | Static rubrics |
| **Description** | 一項指標，將 AI 代理程式最終答案的品質，與提供的參考答案（ground truth）進行比較來評估。 |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_MATCH` |
| **Input** | - `prompt` - `response` - `reference` |
| **Output** | **Score** - 1: Valid response that matches the reference. - 0: Invalid response that does not match the reference. **Explanation** |
| **Number of LLM calls** | 5 calls to Gemini 3.5 Flash |
| **Previous version** | `final_response_match_v2`: 5 calls to Gemini 2.5 Flash |

### Agent final response reference free

|---|---|
| **Latest version** | `final_response_reference_free_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，在不需要參考答案的情況下，評估 AI 代理程式最終答案的品質。您需要為此指標提供評分標準，因為它不支援自動產生的評分標準。 |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_REFERENCE_FREE` |
| **Input** | - `prompt` - `response` - `rubric_groups` |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 3.5 Flash |
| **Previous version** | `final_response_reference_free_v1`: 5 calls to Gemini 2.5 Flash |

### Agent final response quality

|---|---|
| **Latest version** | `final_response_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項全面的調適型評分標準指標，評估代理程式回應的整體品質。它會依據代理程式設定（開發者指示與代理程式可用工具的宣告）及使用者的提示詞，自動產生廣泛的準則，然後依據中間事件中的工具使用情況與代理程式的最終答案，評估所產生的準則。 |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_QUALITY` |
| **Input** | - `prompt` - `response` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - (Optional) `rubric_groups` (If you have rubrics already generated, you can provide them directly for evaluation) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` <br /> The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 3.5 Flash and 1 call to Gemini 3.1 Pro |
| **Previous version** | `final_response_quality_v1`: 5 calls to Gemini 2.5 Flash and 1 call to Gemini 2.5 Pro |

### Agent hallucination

|---|---|
| **Latest version** | `hallucination_v2` |
| **Type** | Static Rubrics |
| **Description** | 一項以分數為基礎的指標，將回應切分為原子主張，檢查文字回應的事實性與一致性。它會依據中間事件中的工具使用情況，驗證每個主張是否接地。將旗標 `evaluate_intermediate_nl_responses` 設為 true，也可以利用它評估任何中間文字回應。 |
| **How to access in SDK** | `types.RubricMetric.HALLUCINATION` |
| **Input** | - `response` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - `evaluate_intermediate_nl_responses` (default is False) |
| **Output** | - `score` - `explanation` and corresponding `verdicts` The score has a range of `0-1`, and represents the ratio of sentences labeled as `supported` or `no_rad` to the total number of sentences. <br /> The `explanation` field is a JSON string containing a list of per-event objects with the following schema: ```json [ { "response": "string", "score": "double", "explanation": [ { "sentence": "string", "label": "supported | unsupported | contradictory | disputed | no_rad", "rationale": "string", "supporting_excerpt": "string or null", "contradicting_excerpt": "string or null" } ] } ] ``` Each `explanation` entry contains one object per segmented sentence with the following fields: - `sentence`: The exact sentence extracted during the sentence segmentation step. - `label`: The classification of the sentence, one of: - `supported`: The sentence is entailed by the context. - `unsupported`: The sentence is not entailed by the context. - `contradictory`: The sentence is falsified by the context. - `disputed`: The context contains both supporting and contradicting information. - `no_rad`: The sentence does not require factual attribution (for example, opinions, greetings, questions, or disclaimers). - `rationale`: A brief explanation for the label assignment. - `supporting_excerpt` (present for `supported` and `disputed` labels): A relevant excerpt from the context that supports the sentence. - `contradicting_excerpt` (present for `contradictory` and `disputed` labels): A relevant excerpt from the context that contradicts the sentence. |
| **Number of LLM calls** | 2 calls to Gemini 3.5 Flash |
| **Previous version** | `hallucination_v1`: 2 calls to Gemini 2.5 Flash |

### Agent tools usage quality

|---|---|
| **Latest version** | `tool_use_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | 一項針對性的調適型評分標準指標，評估是否選擇適當的工具、參數使用是否正確，以及是否遵循指定的作業順序。 |
| **How to access in SDK** | `types.RubricMetric.TOOL_USE_QUALITY` |
| **Input** | - `prompt` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - (Optional) `rubric_groups` (If you have rubrics already generated, you can provide them directly for evaluation) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 3.5 Flash and 1 call to Gemini 3.1 Pro |
| **Previous version** | `tool_use_quality_v1`: 5 calls to Gemini 2.5 Flash and 1 call to Gemini 2.5 Pro |

### Agent multi-turn task success

|---|---|
| **Latest version** | `multi_turn_task_success_v1` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，評估代理程式是否在整個多輪對話中成功達成使用者目標。它著重於代理程式回應中可觀察的結果與確認，而非特定工具呼叫或推理步驟等中間流程。 <br /> 此指標分三個步驟運作： 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation**: Creates criteria based on the extracted intents, agent instructions, and tool definitions. 3. **Rubric validation**: Validates the agent's overall responses against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TASK_SUCCESS` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Agent multi-turn tool use quality

|---|---|
| **Latest version** | `multi_turn_tool_use_quality_v1` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，評估代理程式在整個多輪對話中工具呼叫的技術與語意正確性。它會驗證代理程式是否為每個使用者目標選擇正確的工具、正確填入引數，並遵循工具結構定義。 <br /> 此指標分三個步驟運作： 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation**: Maps each intent to expected tool selection, argument correctness, and schema compliance criteria. 3. **Rubric validation**: Validates the agent's actual tool calls against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TOOL_USE_QUALITY` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Agent multi-turn trajectory quality

|---|---|
| **Latest version** | `multi_turn_trajectory_quality_v1` |
| **Type** | Adaptive rubrics |
| **Description** | 一項調適型評分標準指標，評估代理程式在整個多輪對話中逐步執行軌跡的品質。它著重於代理程式路徑的邏輯結構與技術有效性，而非僅僅是最終回應。 <br /> 此指標分三個步驟運作： 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation** : Produces criteria across three dimensions: **causal validity** (correct sequence of tool routing, state tracking, and data passing), **efficiency** (minimizing unnecessary steps), and **adaptive robustness** (handling edge cases and errors). 3. **Rubric validation**: Validates the agent's actual execution path against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TRAJECTORY_QUALITY` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Gecko text-to-image quality

|---|---|
| **Latest version** | `gecko_text2image_v2` |
| **Type** | Adaptive rubrics |
| **Description** | [Gecko](https://arxiv.org/abs/2404.16820) 文字轉圖片指標是一種調適型、以評分標準為基礎的方法，用於評估產生圖片相對於其對應文字提示詞的品質。它的運作方式是先從提示詞產生一組問題，作為詳細且專屬於該提示詞的評分標準。然後由模型依據產生的圖片回答這些問題。 |
| **How to access in SDK** | `types.RubricMetric.GECKO_TEXT2IMAGE` |
| **Input** | - `prompt` - `response` - should be file data with image MIME type |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 3.5 Flash |
| **Previous version** | `gecko_text2image_v1`: 2 calls to Gemini 2.5 Flash |

### Gecko text-to-video quality

|---|---|
| **Latest version** | `gecko_text2video_v2` |
| **Type** | Adaptive rubrics |
| **Description** | [Gecko](https://arxiv.org/abs/2404.16820) 文字轉影片指標是一種調適型、以評分標準為基礎的方法，用於評估產生影片相對於其對應文字提示詞的品質。它的運作方式是先從提示詞產生一組問題，作為詳細且專屬於該提示詞的評分標準。然後由模型依據產生的影片回答這些問題。 |
| **How to access in SDK** | `types.RubricMetric.GECKO_TEXT2VIDEO` |
| **Input** | - `prompt` - `response` - should be file data with video MIME type |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 3.5 Flash |
| **Previous version** | `gecko_text2video_v1`: 2 calls to Gemini 2.5 Flash |

## 後續步驟

- [Prepare your evaluation dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)。
