---
title: "決定評估指標"
original_title: "Determine Eval"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval"
lastmod: "2026-11-20T00:25:16+00:00"
---

評估您的生成式模型或應用程式的第一步，是找出您的評估目標並定義評估指標。本頁概述與為您的使用案例定義評估指標相關的概念。

## 總覽

生成式 AI 模型可用來建立各式各樣工作的應用程式，例如摘要新聞文章、回應客戶詢問，或協助撰寫程式碼。Gemini Enterprise Agent Platform 中的 Gen AI 評估服務，讓您能以可解釋的指標評估任何模型。

舉例來說，您可能正在開發一個用來摘要文章的應用程式。若要評估您的應用程式在該特定工作上的效能，請思考您想衡量的準則，以及您會用來評分的指標：

- **準則**：您想要評估的單一或多個面向，例如 `conciseness`、`relevance`、`correctness` 或 `appropriate choice of words`。

- **指標**：單一分數，用來衡量模型輸出相對於準則的表現。

Gen AI 評估服務提供兩大類型的指標：

- [**以模型為基礎的指標**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#model-based-metrics)：我們的以模型為基礎的指標，會以評審模型來評估您的候選模型。適用於多數使用案例的評審模型是 Gemini，但您也可以將 [MetricX](https://github.com/google-research/metricx) 或 [COMET](https://huggingface.co/Unbabel/wmt22-comet-da) 等模型用於翻譯使用案例。

  您可以以[成對或逐點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#pointwise-pairwise)方式衡量以模型為基礎的指標：
  - **逐點指標**：讓評審模型依據評估準則評估候選模型的輸出。例如，分數可以是 0\~5，其中 0 表示回應不符合準則，5 表示回應非常符合準則。

  - **成對指標**：讓評審模型比較兩個模型的回應並選出較好的一個。這常用於將候選模型與基準模型比較的情況。成對指標僅支援以 Gemini 作為評審模型。

- [**以運算為基礎的指標**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#computation-based-metrics)：這些指標使用數學公式，將模型輸出與真實值或參考值比較。常用的以運算為基礎的指標包括 ROUGE 與 BLEU。

您可以單獨使用以運算為基礎的指標，或與以模型為基礎的指標搭配使用。請使用下表決定何時該使用以模型為基礎或以運算為基礎的指標：

|   | 評估方法 | 資料 | 成本與速度 |
|---|---|---|---|
| [以模型為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#model-based-metrics) | 使用評審模型，依據敘述性的評估準則評估效能 | 真實值為選填 | 成本略高且速度較慢 |
| [以運算為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#computation-based-metrics) | 使用數學公式評估效能 | 通常需要真實值 | 成本低且速度快 |

如要開始使用，請參閱[準備您的資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)與[執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。

## 定義您的以模型為基礎的指標

以模型為基礎的評估，指的是使用機器學習模型作為評審模型，來評估候選模型的輸出。

Google 專有的評審模型（例如 Gemini）已經過人工評分者校準，以確保其品質。這些模型由 Google 管理且開箱即用。以模型為基礎的評估流程，會依您提供的評估指標而有所不同。

以模型為基礎的評估遵循下列流程：

1. **資料準備**：您以輸入提示詞的形式提供評估資料。候選模型接收提示詞並產生對應的回應。

2. **評估**：評估指標與產生的回應會傳送給評審模型。評審模型逐一評估每個回應，提供以列為單位的評量。

3. **匯總與說明**：Gen AI 評估服務將這些個別評量匯總為一個整體分數。輸出也包含每個判斷的[思維鏈](https://developers.google.com/machine-learning/glossary#chain-of-thought-prompting)說明，闡述選擇背後的理由。

Gen AI 評估服務提供下列選項，讓您以 Vertex AI SDK 設定以模型為基礎的指標：

| 選項 | 說明 | 最適合 |
|---|---|---|
| 使用現有範例 | 使用預先建置的指標提示詞範本快速上手。 | 常見使用案例、節省時間 |
| 以我們的範本介面定義指標 | 在定義指標時獲得引導式協助。我們的範本介面提供結構與建議。 | 在支援下進行自訂 |
| 從頭定義指標 | 完全掌控您的指標定義。 | 非常適合高度特定的使用案例。需要較多技術專業與時間投入。 |

舉例來說，您可能想開發一個能回傳流暢且富娛樂性回應的生成式 AI 應用程式。對於這個應用程式，您可以使用範本介面定義兩個評估準則：

- **流暢度**：句子流暢順暢，避免彆扭的措辭或冗長的句子。想法與句子之間邏輯連貫，並在需要時有效運用轉折詞。

- **娛樂性**：簡短、有趣的文字，融入表情符號、驚嘆號與問題，傳達快速且即興的溝通與消遣。

若要將這兩個準則轉換為指標，您需要一個範圍為 -1 \~ 1、名為 `custom_text_quality` 的整體分數。您可以這樣定義指標：

```python
# Define a pointwise metric with two criteria: Fluency and Entertaining.
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
            "fluency": (
                "Sentences flow smoothly and are easy to read, avoiding awkward"
                " phrasing or run-on sentences. Ideas and sentences connect"
                " logically, using transitions effectively where needed."
            ),
            "entertaining": (
                "Short, amusing text that incorporates emojis, exclamations and"
                " questions to convey quick and spontaneous communication and"
                " diversion."
            ),
        },
        rating_rubric={
            "1": "The response performs well on both criteria.",
            "0": "The response is somewhat aligned with both criteria",
            "-1": "The response falls short on both criteria",
        },
    ),
)
```

如需指標提示詞範本的完整清單，請參閱[評估用的指標提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt)。

### 評估翻譯模型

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

[Gen AI 評估服務](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview)提供下列翻譯工作評估指標：

- [MetricX](https://github.com/google-research/metricx)

- [COMET](https://huggingface.co/Unbabel/wmt22-comet-da)

- BLEU

MetricX 與 COMET 是逐點以模型為基礎的指標，已針對翻譯工作進行訓練。您可以評估您的內容在翻譯模型上的品質與準確度，無論這些結果是 NMT、TranslationLLM 或 Gemini 模型的輸出。

您也可以使用 Gemini 作為評審模型，結合 MetricX、COMET 或 BLEU，評估您的模型在流暢度、連貫性、冗長程度與文字品質方面的表現。

- MetricX 是 Google 開發的以錯誤為基礎的指標，可預測 0 到 25 之間的浮點分數，代表翻譯的品質。MetricX 既有基於參考的方法，也有無參考（QE）方法。使用這個指標時，分數越低越好，因為這表示錯誤較少。

- COMET 採用基於參考的迴歸方法，提供 0 到 1 之間的分數，其中 1 表示完美的翻譯。

- BLEU（Bilingual Evaluation Understudy）是一種[以運算為基礎的指標](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/eval-python-sdk/determine-eval#computation-based-metrics)。BLEU 分數表示候選文字與參考文字的相似程度。BLEU 分數越接近 1，表示翻譯越接近參考文字。

請注意，不建議使用 BLEU 分數跨不同語料庫與語言進行比較。例如，英譯德的 BLEU 分數 50 與日譯英的 BLEU 分數 50 並不可比。許多翻譯專家已轉向以模型為基礎的指標方法，這類方法與人工評分的相關性更高，且在辨識錯誤情境方面更為細緻。

如需瞭解如何為翻譯模型執行評估，請參閱[評估翻譯模型](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/eval-python-sdk/run-evaluation#translation)。

### 在逐點或成對評估之間選擇

請使用下表決定何時該使用逐點或成對評估：

|   | 定義 | 使用時機 | 範例使用案例 |
|---|---|---|---|
| 逐點評估 | 評估單一模型並依準則產生分數 | - 當您需要為每個受評估的模型取得分數時。 - 當每個分數的評分標準不難定義時。 | - 瞭解您的模型在正式環境中的行為。 - 探索單一模型的優點與缺點。 - 找出微調時應著重的行為。 - 取得模型的基準效能。 |
| 成對評估 | 將兩個模型互相比較，並依準則產生偏好 | - 當您想比較兩個模型且不需要分數時。 - 當逐點的分數評分標準難以定義時。例如，逐點文字品質 1\~5 的評分標準可能難以定義，但比較兩個模型並直接輸出偏好則相對容易。 | - 決定要將哪個模型部署到正式環境。 - 在模型類型之間做選擇。例如，Gemini-Pro 與 Claude 3。 - 在不同的提示詞之間做選擇。 - 判斷微調是否讓基準模型有所改進。 |

## 以運算為基礎的指標

以運算為基礎的指標會比較 LLM 產生的結果，是否與由輸入與輸出配對組成的真實資料集一致。常用的指標可分為下列幾組：

- **詞彙型指標**：使用數學方法計算 LLM 產生結果與真實值之間的字串相似度，例如 `Exact Match` 與 `ROUGE`。
- **計數型指標**：匯總命中或未命中特定真實標籤的列數，例如 `F1-score`、`Accuracy` 與 `Tool Name Match`。
- **嵌入型指標**：計算 LLM 產生結果與真實值在嵌入空間中的距離，反映兩者的相似程度。

### 一般文字生成

下列指標可協助您評估模型確保回應對使用者有用、安全且有效的能力。

### 完全相符

`exact_match` 指標會計算模型回應是否與參考值完全相符。

- **token 上限**：無

#### 評估準則

不適用。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `response` | LLM 回應。 |
| `reference` | 供參考的黃金標準 LLM 回應。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 不相符 |
| 1 | 相符 |

### BLEU

`bleu`（BiLingual Evaluation Understudy）指標保存了一種演算法的結果，用來評估已從一種自然語言翻譯為另一種自然語言的回應品質。回應的品質，指的是 `response` 參數與其 `reference` 參數之間的對應程度。

- **token 上限**：無

#### 評估準則

不適用。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `response` | LLM 回應。 |
| `reference` | 供參考的黃金標準 LLM 回應。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數越高表示翻譯越好。分數為 `1` 表示與 `reference` 完全相符。 |

### ROUGE

`ROUGE` 指標用於將提供的 `response` 參數與 `reference` 參數進行比較。所有 `rouge` 指標都回傳 F1 分數。預設會計算 `rouge-l-sum`，但您可以[指定想要使用的 `rouge` 變體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation#rougeinput)。

- **token 上限**：無

#### 評估準則

不適用

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `response` | LLM 回應。 |
| `reference` | 供參考的黃金標準 LLM 回應。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數越接近 `0`，表示 `response` 與 `reference` 之間的相似度越差。分數越接近 `1`，表示 `response` 與 `reference` 之間的相似度越高。 |

### 工具使用與函式呼叫

下列指標可協助您評估模型預測有效[工具（函式）呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)的能力。

### 呼叫有效性

`tool_call_valid` 指標說明模型預測有效工具呼叫的能力。僅檢查第一個工具呼叫。

- **token 上限**：無

#### 評估準則

| 評估準則 | 說明 |
|---|---|
| 有效性 | 模型輸出包含有效的工具呼叫。 |
| 格式 | JSON 字典包含 `name` 與 `arguments` 欄位。 |

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `response` | 候選模型輸出，是一個 JSON 序列化字串，包含 `content` 與 `tool_calls` 鍵。`content` 值是模型輸出的文字。`tool_calls` 值是工具呼叫清單的 JSON 序列化字串。以下是一個範例：`{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 真實參考預測，格式與 `response` 相同。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 工具呼叫無效 |
| 1 | 工具呼叫有效 |

### 名稱相符

`tool_name_match` 指標說明模型以正確的工具名稱預測工具呼叫的能力。僅檢查第一個工具呼叫。

- **token 上限**：無

#### 評估準則

| 評估準則 | 說明 |
|---|---|
| 名稱比對 | 模型預測的工具呼叫與參考工具呼叫的名稱相符。 |

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `prediction` | 候選模型輸出，是一個 JSON 序列化字串，包含 `content` 與 `tool_calls` 鍵。`content` 值是模型輸出的文字。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。以下是一個範例：`{"content": "","tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 真實參考預測，格式與 `prediction` 相同。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 工具呼叫名稱與參考值不相符。 |
| 1 | 工具呼叫名稱與參考值相符。 |

### 參數鍵相符

`tool_parameter_key_match` 指標說明模型以正確的參數名稱預測工具呼叫的能力。

- **token 上限**：無

#### 評估準則

| 評估準則 | 說明 |
|---|---|
| 參數比對比率 | 預測參數中名稱與參考工具呼叫參數名稱相符的數量，相對於參數總數的比率。 |

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `prediction` | 候選模型輸出，是一個 JSON 序列化字串，包含 `content` 與 `tool_calls` 鍵。`content` 值是模型輸出的文字。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。以下是一個範例：`{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 真實參考模型預測，格式與 `prediction` 相同。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數 `1` 越高，表示越多參數與 `reference` 參數的名稱相符。 |

### 參數鍵值相符

`tool_parameter_kv_match` 指標說明模型以正確的參數名稱與鍵值預測工具呼叫的能力。

- **token 上限**：無

#### 評估準則

| 評估準則 | 說明 |
|---|---|
| 參數比對比率 | 預測參數中名稱與值皆與參考工具呼叫相符的數量，相對於參數總數的比率。 |

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `prediction` | 候選模型輸出，是一個 JSON 序列化字串，包含 `content` 與 `tool_calls` 鍵。`content` 值是模型輸出的文字。`tool_call` 值是工具呼叫清單的 JSON 序列化字串。以下是一個範例：`{"content": "", "tool_calls": [{"name": "book_tickets", "arguments": {"movie": "Mission Impossible Dead Reckoning Part 1", "theater":"Regal Edwards 14", "location": "Mountain View CA", "showtime": "7:30", "date": "2024-03-30","num_tix": "2"}}]}` |
| `reference` | 真實參考預測，格式與 `prediction` 相同。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數 `1` 越高，表示越多參數與 `reference` 參數的名稱與值相符。 |

在生成式 AI 評估服務中，您可以透過 Agent Platform SDK for Python [使用以運算為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。

## 生成式工作的基準評估品質

評估生成式 AI 模型的輸出時，請注意評估流程本質上是主觀的，評估品質可能因具體工作與評估準則而有所不同。這種主觀性也同樣適用於人工評估者。如需瞭解為生成式 AI 模型取得一致評估所面臨挑戰的更多資訊，請參閱 [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/pdf/2306.05685) 與 [Learning to summarize from human feedback](https://arxiv.org/pdf/2009.01325)。

## 後續步驟

- 尋找[以模型為基礎的指標範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt)。

- [準備您的評估資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)。

- [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。
