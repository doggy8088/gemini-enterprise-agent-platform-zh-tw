---
title: "優先按量付費"
original_title: "Priority Paygo"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/priority-paygo"
lastmod: "2026-09-16T07:55:03+00:00"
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

優先按量付費（Priority PayGo）是一種用量選項，效能比 Standard PayGo 更穩定，且不需要像 Provisioned Throughput 那樣預先承諾用量。

使用 Priority PayGo 時，您需依 token 用量付費，費率高於 Standard PayGo。如需定價資訊，請參閱[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 何時使用 Priority PayGo

Priority PayGo 非常適合流量波動或難以預測的業務關鍵工作負載。以下是範例用途：

- 面向顧客的虛擬助理
- 代理工作流程與跨代理互動
- 研究模擬

## 使用 Priority PayGo

若要使用 Priority PayGo 向 Gemini API 傳送請求，您必須在請求中加入 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭。Priority PayGo 有兩種使用方式：

- 使用 Provisioned Throughput 配額（如有），並溢出至 Priority PayGo。

- 僅使用 Priority PayGo。

### 在以 PT 為預設的情況下使用 Priority PayGo

若要在使用 Priority PayGo 之前，先用盡任何可用的 PT 配額，請在請求中加入標頭 `X-Vertex-AI-LLM-Shared-Request-Type: priority`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化您的 GenAI 用戶端以使用 Priority PayGo。完成此步驟後，您不需要再調整程式碼，即可在同一個用戶端上使用 Priority PayGo 與 Gemini API 互動。

<br />

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST

使用任何請求資料之前，請先進行下列替換：

<br />

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers)。.
- `MODEL_ID`：您要為其初始化 Priority PayGo 的模型 ID。
- `PROMPT_TEXT`：要納入提示詞的文字指示。JSON。

    curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
      "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
      $'{
          "contents": {
            "role": "model",
            "parts": { "text": "PROMPT_TEXT" }
        }
      }'

您應該會收到類似以下的 JSON 回應。

    {
      "candidates": [
        {
          "content": {
            "role": "model",
            "parts": [
              {
                "text": "Response to sample request."
              }
            ]
          },
          "finishReason": "STOP"
        }
      ],
      "usageMetadata": {
        "promptTokenCount": 3,
        "candidatesTokenCount": 900,
        "totalTokenCount": 1957,
        "trafficType": "ON_DEMAND_PRIORITY",
        "thoughtsTokenCount": 1054
      }
    }

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent) 方法，要求在回應完整產生後再傳回。若要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent) 方法，在回應產生過程中即時串流傳回。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-2.5-flash`）。此範例可能也支援其他模型。

### 僅使用 Priority PayGo

若要僅使用 Priority PayGo，請在請求中加入標頭 `X-Vertex-AI-LLM-Request-Type: shared` 與 `X-Vertex-AI-LLM-Shared-Request-Type: priority`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化您的 GenAI 用戶端以使用 Priority PayGo。完成此步驟後，您不需要再調整程式碼，即可在同一個用戶端上使用 Priority PayGo 與 Gemini API 互動。

<br />

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "priority"
      },
  )
)
```

### REST

使用任何請求資料之前，請先進行下列替換：

<br />

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers)。.
- `MODEL_ID`：您要為其初始化 Priority PayGo 的模型 ID。
- `PROMPT_TEXT`：要納入提示詞的文字指示。JSON。

    curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -H "X-Vertex-AI-LLM-Request-Type: shared" \
      -H "X-Vertex-AI-LLM-Shared-Request-Type: priority" \
      "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
      $'{
          "contents": {
            "role": "model",
            "parts": { "text": "PROMPT_TEXT" }
        }
      }'

您應該會收到類似以下的 JSON 回應。

    {
      "candidates": [
        {
          "content": {
            "role": "model",
            "parts": [
              {
                "text": "Response to sample request."
              }
            ]
          },
          "finishReason": "STOP"
        }
      ],
      "usageMetadata": {
        "promptTokenCount": 3,
        "candidatesTokenCount": 900,
        "totalTokenCount": 1957,
        "trafficType": "ON_DEMAND_PRIORITY",
        "thoughtsTokenCount": 1054
      }
    }

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent) 方法，要求在回應完整產生後再傳回。若要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent) 方法，在回應產生過程中即時串流傳回。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-2.5-flash`）。此範例可能也支援其他模型。

## 驗證 Priority PayGo 用量

您可以從回應中的流量類型驗證請求是否使用了 Priority PayGo，如下列範例所示。


### Python

您可以從回應中的 `traffic_type` 欄位驗證請求是否使用了 Priority PayGo。若您的請求是使用 Priority PayGo 處理，`traffic_type` 欄位會設為 `ON_DEMAND_PRIORITY`。

```json
sdk_http_response=HttpResponse(
  headers=
) candidates=[Candidate(
  avg_logprobs=-0.539712212302468,
  content=Content(
    parts=[
      Part(
        text="""Response to sample request.
        """
      ),
    ],
    role='model'
  ),
  finish_reason=nishReason.STOP: 'STOP'>
)] create_time=datetime.datetime(2025, 12, 3, 20, 32, 55, 916498, tzinfo=TzInfo(0)) model_version='gemini-2.5-flash' prompt_feedback=None response_id='response_id' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=1408,
  candidates_tokens_details=[
    ModalityTokenCount(
      modality=ty.TEXT: 'TEXT'>,
      token_count=1408
    ),
  ],
  prompt_token_count=5,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=ty.TEXT: 'TEXT'>,
      token_count=5
    ),
  ],
  thoughts_token_count=1356,
  total_token_count=2769,
  traffic_type=fficType.ON_DEMAND_PRIORITY: 'ON_DEMAND_PRIORITY'\>
) automatic_function_calling_history=[] parsed=None
```

### REST

您可以從回應中的 `trafficType` 欄位驗證請求是否使用了 Priority PayGo。若您的請求是使用 Priority PayGo 處理，`trafficType` 欄位會設為 `ON_DEMAND_PRIORITY`。

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "Response to sample request."
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 3,
    "candidatesTokenCount": 900,
    "totalTokenCount": 1957,
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

<br />

## 爬升限制

Priority PayGo 在機構層級設定爬升限制（ramp limits）。爬升限制有助於提供可預測且穩定的效能。起始限制取決於模型，如下所示：

- **Gemini Flash 與 Flash-Lite 模型：** 4M tokens/min。
- **Gemini Pro 模型：** 1M tokens/min。

在持續使用的情況下，爬升限制每 10 分鐘提高 50%。

若請求超過爬升限制，且系統因流量過高而超出容量，該請求會降級為 Standard PayGo，並按 Standard PayGo 費率收費。

若要盡量減少降級，請逐步擴增用量，使其保持在限制範圍內。若您仍需要更好的效能，可考慮[購買額外的 PT 配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput)。

您可以從回應中驗證請求是否遭到降級。對於降級為 Standard PayGo 的請求，流量類型會設為 `ON_DEMAND`。詳情請參閱[驗證 Priority PayGo 用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/priority-paygo#verify-usage)。
