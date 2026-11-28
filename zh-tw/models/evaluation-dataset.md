---
title: "評估資料集"
original_title: "Evaluation dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本頁說明如何為 Gen AI 評估服務準備資料集。

## 總覽

Gen AI 評估服務會自動偵測並處理數種常見的資料格式。也就是說，您通常可以直接使用現有資料，不需要手動轉換。

您需要在資料集中提供的欄位取決於您的目標：

| 目標 | 所需資料 | SDK 工作流程 |
|---|---|---|
| 產生新回應後加以評估 | `prompt` | `run_inference()` → `evaluate()` |
| 評估現有回應 | `prompt` 與 `response` | `evaluate()` |
| 產生新的代理程式執行結果後加以評估 | `prompt` | `run_inference()` → `evaluate()` |
| 評估現有的代理程式回應與中間事件 | `prompt`、`response` 與 `intermediate_events` | `evaluate()` |

執行 `client.evals.evaluate()` 或 `client.evals.create_evaluation_run()` 時，Gen AI 評估服務會自動在您的資料集中尋找下列常見欄位：

- `prompt`：（必填）您要評估的模型輸入。為獲得最佳結果，您應提供能代表模型在正式環境中處理的輸入類型的範例提示詞。

- `response`：（必填）由受評估的模型或應用程式產生的輸出。

- `reference`：（選填）可供您與模型回應比對的基準真值或「黃金」答案。以運算為基礎的指標（例如 `bleu` 與 `rouge`）通常需要此欄位。

- `conversation_history`：（選填）多輪對話中先前輪次的清單。Gen AI 評估服務會自動從支援的格式中擷取此欄位。詳情請參閱[處理多輪對話](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt#handle-multi-turn)。

- `session_inputs`：（選填）用於初始化[工作階段](https://docs.cloud.google.com/agent-builder/agent-engine/sessions/overview)以執行代理程式的輸入。
  此欄位僅在 `run_inference()` → `evaluate()`
  工作流程中為選填。

- `intermediate_events`：（選填）代理程式單一輪次執行的[代理程式追蹤記錄](https://docs.cloud.google.com/agent-builder/agent-engine/manage/tracing)，包括函式呼叫、函式回應與中間模型回應。`run_inference()` → `evaluate()` 工作流程不需要此欄位。

## 支援的資料格式

Gen AI 評估服務支援下列格式：

- [Pandas DataFrame（攤平格式）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt#pandas-dataframe)

- [Gemini 批次預測格式 (JSONL)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt#gemini-batch-prediction-format)

- [OpenAI 聊天完成格式 (JSONL)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt#openai-chat-completion-format)

### Pandas DataFrame

若是直接明瞭的評估，您可以使用 `pandas.DataFrame`。Gen AI 評估服務會尋找常見的資料欄名稱，例如 `prompt`、`response` 與 `reference`。此格式完全向後相容。

```python
import pandas as pd

# Example DataFrame with prompts and ground truth references
prompts_df = pd.DataFrame({
    "prompt": [
        "What is the capital of France?",
        "Who wrote 'Hamlet'?",
    ],
    "reference": [
        "Paris",
        "William Shakespeare",
    ]
})

# You can use this DataFrame directly with run_inference or evaluate
eval_dataset = client.evals.run_inference(model="gemini-2.5-flash", src=prompts_df)
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### Gemini 批次預測格式

您可以直接使用 Gemini Enterprise Agent Platform 批次預測工作的輸出，這類輸出通常是儲存在 Cloud Storage 中的 JSONL 檔案，每一行包含一個請求與回應物件。Gen AI 評估服務會自動剖析此結構，以便與其他 Gemini Enterprise Agent Platform 服務整合。

以下是一個 JSONl 檔案中單一行的範例：

```json
{"request": {"contents": [{"role": "user", "parts": [{"text": "Why is the sky blue?"}]}]}, "response": {"candidates": [{"content": {"role": "model", "parts": [{"text": "The sky appears blue to the human eye as a result of a phenomenon known as Rayleigh scattering."}]}}]}}
```

接著，您可以直接評估批次工作預先產生的回應：

```python
# Cloud Storage path to your batch prediction output file
batch_job_output_uri = "gs://path/to/your/batch_output.jsonl"

# Evaluate the pre-generated responses directly
eval_result = client.evals.evaluate(
    dataset=batch_job_output_uri,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### OpenAI Chat Completion 格式

若要評估 OpenAI、Anthropic 等第三方模型，或與其進行比較，Gen AI 評估服務支援 OpenAI Chat Completion 格式。您可以提供資料集，其中每一列都是一個結構類似 OpenAI API 請求的 JSON 物件。Gen AI 評估服務會自動偵測此格式。

以下是一個此格式單一行的範例：

```json
{"request": {"messages": [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What's the capital of France?"}], "model": "gpt-4o"}}
```

您可以使用這份資料，從第三方模型產生回應並加以評估：

```python
# Ensure your third-party API key is set
# e.g., os.environ['OPENAI_API_KEY'] = 'Your API Key'

openai_request_uri = "gs://path/to/your/openai_requests.jsonl"

# Generate responses using a LiteLLM-supported model string
openai_responses = client.evals.run_inference(
    model="gpt-4o",  # LiteLLM compatible model string
    src=openai_request_uri,
)

# The resulting openai_responses object can then be evaluated
eval_result = client.evals.evaluate(
    dataset=openai_responses,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### 處理多輪對話

Gen AI 評估服務會自動從支援的格式中剖析多輪對話資料。當您的輸入資料包含歷程交換記錄（例如 Gemini 格式中的 `request.contents` 欄位，或 OpenAI 格式中的 `request.messages`）時，Gen AI 評估服務會辨識先前的輪次，並將其處理為 `conversation_history`。

也就是說，您不需要手動將目前的提示詞與先前的對話分開，因為評估指標可以利用對話記錄來理解模型回應的脈絡。

以下是在 Gemini 格式中多輪對話的範例：

```json
{
  "request": {
    "contents": [
      {"role": "user", "parts": [{"text": "I'm planning a trip to Paris."}]},
      {"role": "model", "parts": [{"text": "That sounds wonderful! What time of year are you going?"}]},
      {"role": "user", "parts": [{"text": "I'm thinking next spring. What are some must-see sights?"}]}
    ]
  },
  "response": {
    "candidates": [
      {"content": {"role": "model", "parts": [{"text": "For spring in Paris, you should definitely visit the Eiffel Tower, the Louvre Museum, and wander through Montmartre."}]}}
    ]
  }
}
```

多輪對話會自動剖析如下：

- `prompt`：最後一則使用者訊息被辨識為目前的提示詞（`{"role": "user", "parts": [{"text": "I'm thinking next spring. What are some must-see sights?"}]}`）。

- `conversation_history`：先前的訊息會自動擷取，並作為對話記錄提供（`[{"role": "user", "parts": [{"text": "I'm planning a trip to Paris."}]}, {"role": "model", "parts": [{"text": "That sounds wonderful! What time of year are you going?"}]}]`）。

- `response`：模型的回覆取自 `response` 欄位（`{"role": "model", "parts": [{"text": "For spring in Paris..."}]}`）。

## 後續步驟

- [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)。
