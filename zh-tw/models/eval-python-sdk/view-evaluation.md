---
title: "查看評估結果"
original_title: "View evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/view-evaluation"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何在執行模型評估後，查看並解讀您的模型評估結果。

## 查看評估結果

定義評估工作後，請如下執行該工作以取得
評估結果：

```python
from vertexai.evaluation import EvalTask

eval_result = EvalTask(
    dataset=DATASET,
    metrics=[METRIC_1, METRIC_2, METRIC_3],
    experiment=EXPERIMENT_NAME,
).evaluate(
    model=MODEL,
    experiment_run=EXPERIMENT_RUN_NAME,
)
```

`EvalResult` 類別代表一次評估執行的結果，具有下列屬性：

- **`summary_metrics`**：一次評估執行彙總後的評估指標字典。
- **`metrics_table`**：一個 `pandas.DataFrame` 表格，逐列包含評估資料集輸入、回應、說明與指標結果。
- **`metadata`**：該次評估執行的實驗名稱與實驗執行名稱。

`EvalResult` 類別的定義如下：

```python
@dataclasses.dataclass
class EvalResult:
    """Evaluation result.

    Attributes:
      summary_metrics: A dictionary of aggregated evaluation metrics for an evaluation run.
      metrics_table: A pandas.DataFrame table containing evaluation dataset inputs,
        responses, explanations, and metric results per row.
      metadata: The experiment name and experiment run name for the evaluation run.
    """

    summary_metrics: Dict[str, float]
    metrics_table: Optional["pd.DataFrame"] = None
    metadata: Optional[Dict[str, str]] = None
```

透過輔助函式，評估結果可以在
[Colab 筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)中如下顯示：

![彙總指標與逐列指標的表格](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/summary-quality.png)

## 將評估結果視覺化

您可以將彙總指標繪製成雷達圖或長條圖，以便視覺化呈現並
比較不同評估執行的結果。這種視覺化方式
有助於評估不同的模型與不同的提示詞範本。

在下列範例中，我們將使用四種不同提示詞範本所產生的回應，在四項指標（連貫性、流暢度、指令遵循與整體文字品質）上視覺化呈現。從雷達圖與長條圖可以推斷，提示詞範本 #2 在全部四項指標上都持續優於其他範本，尤其在指令遵循與文字品質方面的分數明顯更高。根據這項分析，提示詞範本 #2 似乎是四個選項中最有效的選擇。

![雷達圖，顯示所有提示詞範本的 coherence、instruction_following、text_quality 與 fluency 分數](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/visualized-results.png)

![長條圖，顯示所有提示詞範本的 coherence、instruction_following、text_quality 與 fluency 平均值](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/barplot-metrics.png)

## 瞭解指標結果

下列表格列出 `PointwiseMetric`、`PairwiseMetric` 與以運算為基礎的指標，分別在 `metrics_table` 與 `summary_metrics` 中所包含的執行個體層級與彙總結果的各個組成部分：

### `PointwiseMetric`

### 執行個體層級結果

| 欄位 | 說明 |
|---|---|
| response | 模型針對提示詞產生的回應。 |
| score | 依標準與評分量表給予該回應的評分。分數可以是二元（0 與 1）、李克特量表（1 到 5，或 -2 到 2），或浮點數（0.0 到 1.0）。 |
| explanation | 評審模型給予該分數的理由。我們使用思維鏈推理來引導評審模型說明每個判定背後的理由。研究顯示，強制評審模型進行推理能提升評估準確率。 |

> [!NOTE]
> **注意：** 翻譯指標的結果只包含 `score`。

### 彙總結果

| 欄位 | 說明 |
|---|---|
| mean score | 所有執行個體的平均分數。 |
| standard deviation | 所有分數的標準差。 |

### `PairwiseMetric`

### 執行個體層級結果

| 欄位 | 說明 |
|---|---|
| response | 候選模型針對提示詞產生的回應。 |
| baseline_model_response | 基準模型針對提示詞產生的回應。 |
| pairwise_choice | 回應較佳的模型。可能的值為 CANDIDATE、BASELINE 或 TIE。 |
| explanation | 評審模型做出該選擇的理由。 |

### 彙總結果

| 欄位 | 說明 |
|---|---|
| candidate_model_win_rate | 評審模型判定候選模型回應較佳的次數占總回應數的比例。範圍為 0 到 1。 |
| baseline_model_win_rate | 評審模型判定基準模型回應較佳的次數占總回應數的比例。範圍為 0 到 1。 |

### 以運算為基礎的指標

### 執行個體層級結果

| 欄位 | 說明 |
|---|---|
| response | 正在接受評估的模型回應。 |
| reference | 參考回應。 |
| score | 針對每一對回應與參考所計算出的分數。 |

### 彙總結果

| 欄位 | 說明 |
|---|---|
| mean score | 所有執行個體的平均分數。 |
| standard deviation | 所有分數的標準差。 |

## 範例

本節的範例示範如何閱讀與理解評估結果。

### 範例 1：逐點評估

下列範例顯示 `TEXT_QUALITY` 的一個逐點評估執行個體。`TEXT_QUALITY` 指標的逐點評估分數為 4（量表為 1 到 5），表示該回應品質良好。此外，評估結果中的說明呈現了評審模型為何認為該預測值得 4 分，而不是更高或更低分數的原因。

#### 資料集

- `prompt`: "Summarize the following text in a way that a five-year-old can understand: Social Media Platform Faces Backlash Over Content Moderation Policies\\nA prominent social media platform finds itself embroiled in controversy as users and content creators express discontent over its content moderation policies. Allegations of biased censorship, inconsistent enforcement, and suppression of certain viewpoints have sparked outrage among users who claim that the platform is stifling free speech. On the other hand, the platform asserts that its policies are designed to maintain a safe and inclusive online environment. This controversy raises broader questions about the role of social media in shaping public discourse and the responsibilities of platforms in curating online content."

- `response`: "People are upset with a website because they think it's not being fair with what people can post. Some people say the website is stopping them from saying what they want. But the website says it's trying to keep everyone safe. This makes people wonder if websites should control what people can say online."

#### 結果

- `score`: 4,
- `explanation`: The summary in the response follows the instruction to summarize the context in a way that a five-year old can understand. It is grounded in the context and provides important details in its summarization. However, the language used in the response is a bit verbose.

### 範例 2：成對評估

本範例是針對 `PAIRWISE_QUESTION_ANSWERING_QUALITY` 的成對比較評估。`pairwise_choice` 結果顯示，與基準回應 "France is a country." 相比，評審模型更偏好候選回應 "France is a country located in Western Europe." 來回答提示詞中的問題。與逐點結果類似，這裡也提供了說明，解釋候選回應為何優於基準回應（本例中候選回應更有幫助）。

#### 資料集

- `prompt`: "Can you answer where France is based on the following paragraph? France is a country located in Western Europe. It's bordered by Belgium, Luxembourg, Germany, Switzerland, Italy, Monaco, Spain, and Andorra. France's coastline stretches along the English Channel, the North Sea, the Atlantic Ocean, and the Mediterranean Sea. Known for its rich history, iconic landmarks like the Eiffel Tower, and delicious cuisine, France is a major cultural and economic power in Europe and throughout the world."

- `response`: "France is a country located in Western Europe.",

- `baseline_model_response`: "France is a country.",

#### 結果

- `pairwise_choice`: CANDIDATE,
- `explanation`: BASELINE response is grounded but does not fully answer the question. CANDIDATE response, however, is correct and provides helpful details on the location of France.

## 後續步驟

- 試用
  [評估範例筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#use_cases)。

- 瞭解[生成式 AI 評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)。
