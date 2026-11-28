---
title: "設定評審模型"
original_title: "Configure a judge model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model"
lastmod: "2026-11-20T00:24:58+00:00"
---

以模型為基礎的指標提供多種自訂方式，協助您依據自身的評判標準與使用情境產生評估指標。本頁說明如何針對您的理想使用情境設定評審模型。

基本評估工作流程請參閱 [Gen AI 評估服務快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-quickstart)。*進階評審模型自訂系列*包含以下頁面：

1. [評估評審模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluate-judge-model.md.txt)
2. 設定評審模型（本頁）

## 總覽

您可以透過下列選項設定評審模型，以提升品質：

- [**系統指令**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#system-instructions)：評審模型可在處理評估提示詞之前，先處理一組指令。
- **評審模型設定**：
  - [**回應翻轉**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#response-flipping)：翻轉基準模型與候選模型的回應，減少評估時評審模型的偏誤。
  - [**多次取樣**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#multi-sampling)：調整呼叫評審模型取得評估分數的次數，以提升一致性。
  - [**微調後的評審模型**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#tuned-model)：使用微調後的 LLM 作為評審模型。

## 系統指令

Gemini 模型可接受[系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)，這是一組會影響模型處理提示詞方式的指令。您可以在初始化模型或使用模型產生內容時使用系統指令，指定產品層級的行為，例如角色或人物設定、脈絡資訊，以及說明風格與語氣。評審模型通常會將系統指令的重要性看得比輸入提示詞更高。

下列使用 Vertex AI SDK 的範例，會在 `PointwiseMetric` 的指標層級加入 `system_instruction`：

```python
system_instruction = "You are an expert evaluator."
linguistic_acceptability = PointwiseMetric(
    metric="linguistic_acceptability",
    metric_prompt_template=linguistic_acceptability_metric_prompt_template,
    system_instruction=system_instruction,
)

eval_result = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[linguistic_acceptability]
).evaluate()
```

您也可以對 `PairwiseMetric` 採用相同做法。

## 評審模型設定

您可以透過 `autorater_config` 進一步自訂評審模型：

- [**回應翻轉**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#response-flipping)：翻轉基準模型與候選模型的回應，減少評估時評審模型的偏誤。

- [**多次取樣**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#multi-sampling)：調整呼叫評審模型取得評估分數的次數，以提升一致性。

- [**微調後的評審模型**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt#tuned-model)：使用微調後的 LLM 作為評審模型。

### 回應翻轉

對於 `PairwiseMetrics`，Gen AI 評估服務會接收基準模型與候選模型的回應。評審模型會評估哪個回應更符合 `metric_prompt_template` 中的評判標準。不過，在某些設定下，評審模型可能偏向基準模型或候選模型。

為了減少評估結果的偏誤，您可以啟用回應翻轉：使用 Vertex AI SDK 時，半數對評審模型的呼叫會翻轉基準模型與候選模型的回應：

```python
from vertexai.preview.evaluation import AutoraterConfig

pairwise_relevance_prompt_template = """
    # Instruction
    ...

    ### Response A
    {baseline_model_response}

    ### Response B
    {candidate_model_response}
"""

my_pairwise_metric = PairwiseMetric(
    metric="my_pairwise_metric",
    metric_prompt_template=pairwise_relevance_prompt_template,
    candidate_response_field_name = "candidate_model_response",
    baseline_response_field_name = "baseline_model_response"
)


# Define an AutoraterConfig with flip_enabled
my_autorater_config = AutoraterConfig(flip_enabled=True)

# Define an EvalTask with autorater_config
flip_enabled_eval_result = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[my_pairwise_metric],
    autorater_config=my_autorater_config,
).evaluate()
```

### 多次取樣

執行評估時，評審模型的回應可能帶有一定隨機性。額外的取樣有助於抵銷評審模型固有的隨機性，讓結果更一致。

不過，增加取樣次數也會提高完成請求的延遲。您可以使用 `AutoraterConfig` 將取樣次數更新為 1 到 32 之間的整數。建議使用預設的 `sampling_count` 值 4，在隨機性與延遲這兩個因素之間取得平衡。

使用 Vertex AI SDK，您可以指定每個請求執行的取樣數量：

```python
from vertexai.preview.evaluation import AutoraterConfig

# Define customized sampling count in AutoraterConfig
autorater_config = AutoraterConfig(sampling_count=6)

# Run evaluation with the sampling count.
eval_result = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[METRICS],
    autorater_config=autorater_config
).evaluate()
```

### 微調後的評審模型

如果您的評估使用情境有良好的微調資料，您可以使用 Vertex AI SDK 將 Gemini 模型微調為評審模型，並使用微調後的模型進行評估。您可以透過 `AutoraterConfig` 指定微調後的模型作為評審模型：

```python
from vertexai.preview.evaluation import {
   AutoraterConfig,
   PairwiseMetric,
   tune_autorater,
   evaluate_autorater,
}

# Tune a model to be the judge model. The tune_autorater helper function returns an AutoraterConfig with the judge model set as the tuned model.
autorater_config: AutoRaterConfig = tune_autorater(
    base_model="gemini-2.0-flash",
    train_dataset=f"{BUCKET_URI}/train/sft_train_samples.jsonl",
    validation_dataset=f"{BUCKET_URI}/val/sft_val_samples.jsonl",
    tuned_model_display_name=tuned_model_display_name,
)

# Alternatively, you can set up the judge model with an existing tuned model endpoint
autorater_config = AutoraterConfig(autorater_model=TUNED_MODEL)

# Use the tuned judge model
eval_result = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[METRICS],
    autorater_config=autorater_config,
).evaluate()
```

## 後續步驟

- [評估生成式 AI 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents.md.txt)