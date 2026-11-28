---
title: "評估資料集"
original_title: "Evaluation Dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/evaluation-dataset"
lastmod: "2026-11-20T00:25:24+00:00"
---

對於 Gen AI 評估服務而言，評估資料集通常由您想要評估的模型回應、產生回應所用的輸入資料，以及可能包含的真實回應（ground truth）所組成。

## 評估資料集結構定義

對於典型的以模型為基礎的指標使用案例，您的資料集需要提供下列資訊：

| 輸入類型 | 輸入欄位內容 |
|---|---|
| prompt | 供生成式 AI 模型或應用程式使用的使用者輸入。在某些情況下為選填。 |
| response | 待評估的 LLM 推論回應。 |
| baseline_model_response（成對指標必填） | 在成對評估中，用來與 `response` 比較的基準 LLM 推論回應。 |

如果您使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 的 [Gen AI Evaluation 模組](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.evaluation.md.txt)，Gen AI 評估服務可以自動以您指定的模型產生 `response` 與 `baseline_model_response`。

對於其他評估使用案例，您可能需要提供更多資訊：

### 多輪對話或聊天

| 輸入類型 | 輸入欄位內容 |
|---|---|
| history | 目前這一輪之前，使用者與模型之間的對話記錄。 |
| prompt | 目前這一輪中，供生成式 AI 模型或應用程式使用的使用者輸入。 |
| response | 待評估的 LLM 推論回應，其依據為對話記錄與目前這一輪的提示詞。 |
| baseline_model_response（成對指標必填） | 在成對評估中用來與 `response` 比較的基準 LLM 推論回應，其依據為對話記錄與目前這一輪的提示詞。 |

### 以運算為基礎的指標

您的資料集需要提供大型語言模型的回應，以及一個供比較的參考值。

| 輸入類型 | 輸入欄位內容 |
|---|---|
| response | 待評估的 LLM 推論回應。 |
| reference | 用來與您的 LLM 回應比較的真實值（ground truth）。 |

### 翻譯指標


> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

<br />

您的資料集需要提供模型的回應。視您的使用案例而定，您還需要提供一個供比較的參考值、原文語言的輸入，或兩者兼具。

| 輸入類型 | 輸入欄位內容 |
|---|---|
| source | 原文文字，也就是預測結果翻譯前的原始語言文字。 |
| response | 待評估的 LLM 推論回應。 |
| reference | 用來與您的 LLM 回應比較的真實值。與回應為相同語言。 |

視您的使用案例而定，您也可以將使用者輸入提示詞拆解為更細緻的組成部分，例如 `instruction` 與 `context`，並提供提示詞範本將它們組裝起來進行推論。如有需要，您也可以提供參考值或真實值資訊：

| 輸入類型 | 輸入欄位內容 |
|---|---|
| instruction | 使用者輸入提示詞的一部分。指的是傳送給 LLM 的推論指示。例如：「Please summarize the following text」就是一項指示。 |
| context | 目前這一輪中，供生成式 AI 模型或應用程式使用的使用者輸入。 |
| reference | 用來與您的 LLM 回應比較的真實值。 |

評估資料集所需的輸入應與您的指標一致。如需自訂指標的更多詳情，請參閱[定義您的評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt)與[執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。如需如何在以模型為基礎的指標中納入參考資料的更多詳情，請參閱[將指標提示詞範本調整為您的輸入資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#adapt-template)。

## 匯入您的評估資料集

您可以用下列格式匯入資料集：

- 儲存在 Cloud Storage 中的 JSONL 或 CSV 檔案

- BigQuery 資料表

- Pandas DataFrame

## 評估資料集範例

本節以 Pandas Dataframe 格式展示資料集範例。請注意，這裡僅展示數筆資料記錄作為範例，而評估資料集通常有 100 個以上的資料點。如需準備資料集的最佳做法，請參閱[最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/evaluation-dataset.md.txt#best-practices)一節。

### 逐點以模型為基礎的指標

以下是一個摘要案例，用來展示逐點以模型為基礎的指標的範例資料集：

```python
prompts = [
    # Example 1
    (
        "Summarize the text in one sentence: As part of a comprehensive"
        " initiative to tackle urban congestion and foster sustainable urban"
        " living, a major city has revealed ambitious plans for an extensive"
        " overhaul of its public transportation system. The project aims not"
        " only to improve the efficiency and reliability of public transit but"
        " also to reduce the city's carbon footprint and promote eco-friendly"
        " commuting options. City officials anticipate that this strategic"
        " investment will enhance accessibility for residents and visitors"
        " alike, ushering in a new era of efficient, environmentally conscious"
        " urban transportation."
    ),
    # Example 2
    (
        "Summarize the text such that a five-year-old can understand: A team of"
        " archaeologists has unearthed ancient artifacts shedding light on a"
        " previously unknown civilization. The findings challenge existing"
        " historical narratives and provide valuable insights into human"
        " history."
    ),
]

responses = [
    # Example 1
    (
        "A major city is revamping its public transportation system to fight"
        " congestion, reduce emissions, and make getting around greener and"
        " easier."
    ),
    # Example 2
    (
        "Some people who dig for old things found some very special tools and"
        " objects that tell us about people who lived a long, long time ago!"
        " What they found is like a new puzzle piece that helps us understand"
        " how people used to live."
    ),
]

eval_dataset_df = pd.DataFrame({
    "prompt": prompts,
    "response": responses,
})

# Define the eval dataset
eval_dataset = types.common.EvaluationDataset()

# Reference the pandas dataframe
eval_dataset.eval_dataset_df=eval_dataset_df
```

### 成對以模型為基礎的指標

下列範例展示一個開放式書本問答案例，用來呈現成對以模型為基礎的指標的範例資料集。

```python
prompts = [
    # Example 1
    (
        "Based on the context provided, what is the hardest material? Context:"
        " Some might think that steel is the hardest material, or even"
        " titanium. However, diamond is actually the hardest material."
    ),
    # Example 2
    (
        "Based on the context provided, who directed The Godfather? Context:"
        " Mario Puzo and Francis Ford Coppola co-wrote the screenplay for The"
        " Godfather, and the latter directed it as well."
    ),
]

responses = [
    # Example 1
    "Diamond is the hardest material. It is harder than steel or titanium.",
    # Example 2
    "Francis Ford Coppola directed The Godfather.",
]

baseline_model_responses = [
    # Example 1
    "Steel is the hardest material.",
    # Example 2
    "John Smith.",
]

eval_dataset_df = pd.DataFrame(
  {
    "prompt":  prompts,
    "response":  responses,
    "baseline_model_response": baseline_model_responses,
  }
)

# Define the eval dataset
eval_dataset = types.common.EvaluationDataset()

# Reference the pandas dataframe
eval_dataset.eval_dataset_df=eval_dataset_df
```

### 以運算為基礎的指標

對於以運算為基礎的指標，通常需要提供 `reference`。

```python
eval_dataset_df = pd.DataFrame({
  "response": ["The Roman Senate was filled with exuberance due to Pompey's defeat in Asia."],
  "reference": ["The Roman Senate was filled with exuberance due to successes against Catiline."],
})

# Define the eval dataset
eval_dataset = types.common.EvaluationDataset()

# Reference the pandas dataframe
eval_dataset.eval_dataset_df=eval_dataset_df
```

#### 工具使用（函式呼叫）指標

下列範例展示以運算為基礎的工具使用指標的輸入資料：

```python
json_responses = ["""{
    "content": "",
    "tool_calls":[{
      "name":"get_movie_info",
      "arguments": {"movie":"Mission Impossible", "time": "today 7:30PM"}
    }]
  }"""]

json_references = ["""{
    "content": "",
    "tool_calls":[{
      "name":"book_tickets",
      "arguments":{"movie":"Mission Impossible", "time": "today 7:30PM"}
      }]
  }"""]

eval_dataset_df = pd.DataFrame({
    "response": json_responses,
    "reference": json_references,
})

# Define the eval dataset
eval_dataset = types.common.EvaluationDataset()

# Reference the pandas dataframe
eval_dataset.eval_dataset_df=eval_dataset_df
```

### 翻譯使用案例

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

下列範例展示翻譯指標的輸入資料：

```python
  source = [
      "Dem Feuer konnte Einhalt geboten werden",
      "Schulen und Kindergärten wurden eröffnet.",
  ]

  response = [
      "The fire could be stopped",
      "Schools and kindergartens were open",
  ]

  reference = [
      "They were able to control the fire.",
      "Schools and kindergartens opened",
  ]

  eval_dataset_df = pd.DataFrame({
      "source": source,
      "response": response,
      "reference": reference,
  })

  # Define the eval dataset
  eval_dataset = types.common.EvaluationDataset()

  # Reference the pandas dataframe
  eval_dataset.eval_dataset_df=eval_dataset_df
```

## 最佳做法

定義評估資料集時，請遵循下列最佳做法：

- 提供能代表您的模型在正式環境中處理的輸入類型的範例。
- 您的資料集必須至少包含一個評估範例。我們建議使用約 100 個範例，以確保匯總指標的品質高且結果具有統計顯著性。這樣的規模有助於提高匯總評估結果的可信度，減少離群值的影響，並確保效能指標能反映模型在多種情境下的真實能力。當提供的範例超過 400 個時，匯總指標品質的改善幅度往往會遞減。

## 後續步驟

- [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。

- 試用
  [評估範例筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#use-cases)。
