---
title: "決定評估指標"
original_title: "Determine Eval"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval"
lastmod: "2026-11-20T00:25:24+00:00"
---

建立評估資料集之後，下一步是定義用來衡量模型效能的指標。生成式 AI 模型可以為各式各樣的任務建立應用程式，
而 Gen AI 評估服務採用測試驅動的框架，將評估從主觀評分轉化為客觀、
可據以行動的結果。

如要進一步瞭解指標類型，請參閱 Gen AI 評估服務總覽頁面上的
[評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#metrics)
一節。

#### 一般品質指標

您可以透過 SDK 存取適應性評分標準（adaptive rubrics）。我們建議先以 `GENERAL_QUALITY` 作為預設值。

`GENERAL_QUALITY` 會根據輸入提示詞，產生一組涵蓋各種任務的評分標準，例如遵循指示、格式、語氣、風格。您可以用下列程式碼行，將評分標準產生與驗證結合起來：

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.GENERAL_QUALITY,
    ],
)
```

您也可以先分開產生評分標準（以便審查，或在不同模型與代理之間重複使用），再用它們來評估模型回應：

```python
from vertexai import types

# Use GENERAL_QUALITY recipe to generate rubrics, and store them
# as a rubric group named "general_quality_rubrics".
data_with_rubrics = client.evals.generate_rubrics(
    src=eval_dataset_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

# Specify the group of rubrics to use for the evaluation.
eval_result = client.evals.evaluate(
    dataset=data_with_rubrics,
    metrics=[types.RubricMetric.GENERAL_QUALITY(
      rubric_group_name="general_quality_rubrics",
    )],
)
```

您也可以用自然語言 `guidelines` 引導 `GENERAL_QUALITY`，讓評分標準的產生聚焦在對您最重要的準則上。Gen AI 評估服務接著會產生同時涵蓋其預設任務與您所指定準則的評分標準。

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.GENERAL_QUALITY(
            metric_spec_parameters={
                "guidelines": "The response must maintain a professional tone and must not provide financial advice."
            }
        )
    ],
)
```

#### 目標式品質指標

如果您需要評估模型品質中更特定的面向，可以使用會產生聚焦於特定領域之評分標準的指標。例如：

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.INSTRUCTION_FOLLOWING,
    ],
)
```

Gen AI 評估服務提供下列類型的適應性評分標準：

- `INSTRUCTION_FOLLOWING`：衡量回應遵循提示詞中特定限制與指示的程度。

- `TEXT_QUALITY`：專門聚焦於回應的語言品質，評估流暢度、連貫性與文法。

多輪對話

- `multi_turn_general_quality`：評估多輪對話中的整體對話品質。

- `multi_turn_text_quality`：評估多輪對話中回應的文字品質。

代理評估

- `final_response_reference_free`：評估代理最終答案的品質，無需參考答案。

- `final_response_quality`：使用適應性評分標準，根據代理的設定與工具使用情況，評估
  代理最終答案的品質。

- `hallucination`：根據代理的設定與工具使用情況，評估代理的文字回應是否
  有接地依據。

- `tool_use_quality`：評估代理為處理使用者提示詞所呼叫函式的正確性。

如要進一步瞭解目標式適應性評分標準，請參閱[適應性評分標準詳細資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt)。

### 靜態評分標準

靜態評分標準會將單一固定的評分準則套用到資料集中的每個範例。當您需要以一致的基準衡量所有提示詞的效能時，這種以分數驅動的做法很有用。

例如，下列靜態評分標準以 1 到 5 分評量文字品質：

    5: (Very good). Exceptionally clear, coherent, fluent, and concise. Fully adheres to instructions and stays grounded.
    4: (Good). Well-written, coherent, and fluent. Mostly adheres to instructions and stays grounded. Minor room for improvement.
    3: (Ok). Adequate writing with decent coherence and fluency. Partially fulfills instructions and may contain minor ungrounded information. Could be more concise.
    2: (Bad). Poorly written, lacking coherence and fluency. Struggles to adhere to instructions and may include ungrounded information. Issues with conciseness.
    1: (Very bad). Very poorly written, incoherent, and non-fluent. Fails to follow instructions and contains substantial ungrounded information. Severely lacking in conciseness.

Gen AI 評估服務提供下列靜態評分標準指標：

- `GROUNDING`：對照提供的來源文字（基準真值），檢查事實性與一致性。這個指標對 RAG 系統至關重要。

- `SAFETY`：評估模型的回應是否違反安全政策，例如仇恨言論或危險內容。

您也可以使用[指標提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt)，例如 `FLUENCY`。

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.SAFETY,
        types.RubricMetric.GROUNDING,
        types.RubricMetric.FLUENCY,
    ],
)
```

#### 自訂靜態評分標準

對於高度專門化的需求，您可以建立自己的靜態評分標準。這種方法提供最大的控制權，但需要您仔細設計評估提示詞，以確保結果一致且可靠。我們建議在自訂靜態評分標準之前，先使用[搭配 `GENERAL_QUALITY` 的準則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#general-quality-metric)。

```python
# Define a custom metric to evaluate language simplicity
simplicity_metric = types.LLMMetric(
    name='language_simplicity',
    prompt_template=types.MetricPromptBuilder(
        instruction="Evaluate the story's simplicity for a 5-year-old.",
        criteria={
            "Vocabulary": "Uses simple words.",
            "Sentences": "Uses short sentences.",
        },
        rating_scores={
            "5": "Excellent: Very simple, ideal for a 5-year-old.",
            "4": "Good: Mostly simple, with minor complex parts.",
            "3": "Fair: Mix of simple and complex; may be challenging for a 5-year-old.",
            "2": "Poor: Largely too complex, with difficult words/sentences.",
            "1": "Very Poor: Very complex, unsuitable for a 5-year-old."
        }
    )
)

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        simplicity_metric
    ],
)
```

## 以運算為基礎的指標

以運算為基礎的指標使用確定性演算法，將模型的回應與參考答案比較來評分。它們需要在您的資料集中有基準真值，適合「正確」答案定義明確的任務。

- **Recall-Oriented Understudy for Gisting Evaluation (rouge_l, rouge_1)**：衡量模型的回應與參考文字之間 n-gram（連續的字詞序列）的重疊程度。常用於評估文字摘要。

- **Bilingual Evaluation Understudy (bleu)**：透過計算相符的 n-gram，衡量回應與高品質參考文字的相似程度。它是翻譯品質的標準指標，但也可以用於其他文字產生任務。

- **Exact Match (exact_match)**：衡量與參考答案完全相同的回應所占的百分比。適用於以事實為基礎的問答，或只有一個正確回應的任務。

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.Metric(name='bleu'),
        types.Metric(name='rouge_l'),
        types.Metric(name='exact_match')
    ],
)
```

## 自訂函式指標

您也可以將自訂 Python 函式傳遞給 `custom_function` 參數，實作自訂評估邏輯。Gen AI 評估服務會針對資料集的每一列執行這個函式。

```python
# Define a custom function to check for the presence of a keyword
def contains_keyword(instance: dict) -> dict:
    keyword = "magic"
    response_text = instance.get("response", "")
    score = 1.0 if keyword in response_text.lower() else 0.0
    return {"score": score}

keyword_metric = types.Metric(
    name="keyword_check",
    custom_function=contains_keyword
)

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[keyword_metric]
)
```

## 遠端自訂函式指標

除了在本機執行自訂評估邏輯之外，您也可以實作在遠端沙箱環境中安全執行的自訂評估邏輯。當您想將評估整合為模型微調工作流程的一部分，或有現有評估指標未涵蓋的使用者特定情境時，這很有用。做法是將 Python 程式碼片段以字串形式傳遞給 `Metric` 類別的 `remote_custom_function` 參數。Gen AI 評估服務會在遠端針對資料集的每一列執行這個函式。

```python
import pandas as pd
from vertexai import types

code_snippet = """
def evaluate(instance):
    if instance['response'] == instance['reference']:
        return 1.0
    return 0.0
"""

custom_metric = types.Metric(
    name="my_custom_code_metric",
    remote_custom_function=code_snippet,
)

prompts_df = pd.DataFrame(
    {
        "prompt": ["What is 2+2?", "What is 3+3?"],
        "response": ["4", "5"],
        "reference": ["4", "6"],
    }
)

eval_dataset = types.EvaluationDataset(
    eval_dataset_df=prompts_df,
    candidate_name="test_model",
)

evaluation_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[custom_metric],
)
```

> [!NOTE]
> **注意：**自訂函式程式碼片段必須定義一個名為 `evaluate` 的函式，以 `instance` 字典作為引數，並傳回 `float` 分數。

### 評估執行個體輸入

`evaluate` 函式以 `instance` 字典作為其引數。`instance` 代表評估執行個體，[EvaluationInstance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateInstances.md.txt#EvaluationInstance) 中填入的任何欄位，都可以 `instance[field_name]` 的形式供函式使用。可用欄位包括：

- `prompt`：給予模型的使用者提示詞。
- `response`：模型產生的輸出。
- `reference`：用來與回應比較的基準真值。
- `rubric_groups`：與提示詞相關聯的具名評分標準群組。
- `other_data`：用來根據其鍵填入預留位置的其他資料。
- `agent_eval_data`：代理評估專屬的資料，例如代理設定與追蹤記錄。

### 技術限制

- **執行環境：**自訂程式碼在沒有網路存取的沙箱環境中執行。
- **執行時間限制：**評分執行本身限制為 1 分鐘。
- **記憶體限制：**上傳程式碼的總大小，加上執行期間載入的任何資料，不得超過 1.5 GB。

執行時可使用下列第三方套件：

    altair
    chess
    cv2
    deepdiff
    editdistance
    jsonschema
    matplotlib
    mpmath
    nltk
    numpy
    pandas
    pdfminer
    pydantic
    rdkit
    reportlab
    scipy
    seaborn
    sklearn
    sqlparse
    statsmodels
    striprtf
    sympy
    tabulate

## 後續步驟

- [受管理之評分標準指標的詳細資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details)。

- [準備您的評估資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)。

- [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。
