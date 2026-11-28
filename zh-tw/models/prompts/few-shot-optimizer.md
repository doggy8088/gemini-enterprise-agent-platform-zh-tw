---
title: "少樣本最佳化工具"
original_title: "Few-shot optimizer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-optimizer"
lastmod: "2026-11-20T00:25:24+00:00"
---

*少樣本提示詞最佳化工具*可協助您透過分析模型回應未達預期的範例，來精進系統指令。您提供提示詞、模型回應，以及對這些回應的意見回饋等具體範例，最佳化工具便會改善系統指令。提供意見回饋的方式有兩種：評分標準與以評分標準為基礎的評估，或目標回應。

少樣本最佳化需要您以 Pandas DataFrame 的形式提供範例，並可透過 [Agent Platform
SDK](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/libraries) 使用。

## 使用以評分標準為基礎的評估進行最佳化

這個方法適用於您為每個範例備有評分標準（rubrics，也稱為評分準則），並記錄模型是否符合這些準則的情境。您的 DataFrame 必須包含以下四個欄位：

- `prompt`：原始使用者提示詞。
- `model_response`：模型實際產生的輸出。
- `rubrics`：該範例的一組具體準則，以字串清單的字串表示法呈現。
- `rubrics_evaluations`：一組布林值，表示每項評分標準是否達成，以布林值清單的字串表示法呈現。

評分標準可以對所有資料列保持一致，也可以依每個範例量身訂做。

```python
import pandas as pd
import vertexai
from vertexai import types

PROJECT_NAME = "YOUR_PROJECT_NAME"
LOCATION = "YOUR_LOCATION" # e.g. "us-central1"
client = vertexai.Client(project=PROJECT_NAME, location=LOCATION)

system_instructions = "You are an AI assistant skilled in analyzing articles. Your task is to extract key arguments, evaluate evidence quality, identify potential biases, and summarize core findings into a concise, actionable, and objective report. Make sure the response is less than 50 words"
df = pd.DataFrame(
    [
        {
            "prompt": "prompt1",
            "model_response": "response1",
            "rubrics": "['Response is in English', 'Under 50 words']",
            "rubrics_evaluations": "[True, True]",
        },
        {
            "prompt": "prompt2",
            "model_response": "response2",
            "rubrics": "['Response is in English', 'Under 50 words']",
            "rubrics_evaluations": "[True, False]",
        },
    ]
)

config = vertexai.types.OptimizeConfig(
    optimization_target=vertexai.types.OptimizeTarget.OPTIMIZATION_TARGET_FEW_SHOT_RUBRICS,
    examples_dataframe=df,
)

response = client.prompts.optimize(prompt=system_instructions, config=config)

print(response.parsed_response.suggested_prompt)
```

## 使用目標回應進行最佳化

如果您沒有具體的評分標準，但為每個提示詞備有理想的「黃金標準」回應，可以使用以目標回應為基礎的最佳化。最佳化工具會將模型輸出與理想輸出相互比較，並調整指令以縮小差距。

您的 DataFrame 必須包含以下三個欄位：

- `prompt`：原始使用者指令。
- `model_response`：目前需要改善的模型輸出。
- `target_response`：您希望模型產生的理想回應。

```python
import pandas as pd
import vertexai
from vertexai import types

PROJECT_NAME = "PROJECT"
LOCATION = "YOUR_LOCATION" # e.g. "us-central1"
client = vertexai.Client(project=YOUR_PROJECT_NAME, location=LOCATION)

system_instructions = "You are an AI assistant skilled in analyzing articles. Your task is to extract key arguments, evaluate evidence quality, identify potential biases, and summarize core findings into a concise, actionable, and objective report. Make sure the response is less than 50 words"
df = pd.DataFrame(
    {
        "prompt": ["prompt1", "prompt2"],
        "model_response": ["response1", "response2"],
        "target_response": ["target1", "target2"],
    }
)
config = vertexai.types.OptimizeConfig(
    optimization_target=vertexai.types.OptimizeTarget.OPTIMIZATION_TARGET_FEW_SHOT_TARGET_RESPONSE,
    examples_dataframe=df,
)
response = client.prompts.optimize(
    prompt=system_instructions,
    config=config,
)

print(response.parsed_response.suggested_prompt)
```
