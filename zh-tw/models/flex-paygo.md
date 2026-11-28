---
title: "Flex PayGo 隨用隨付"
original_title: "Flex PayGo"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo"
lastmod: "2026-11-24T18:08:54+00:00"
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

<br />

> [!CAUTION]
> **注意：** Flex PayGo 僅支援特定的
> Gemini 3.8 Flash 與更早的模型，較新的
> Gemini 模型（例如 Gemini 4 Argon）不支援。既有的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt#supported-models)仍可使用。建議考慮
> 改用下列任一選項：
>
> - **[Batch API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)**：最適合可容忍延遲、高流量的離線工作
> - **[Deferred Agentic API](https://docs.google.com/document/d/19WXEk8FPD-QbHzHLfJIV3-cpbep_ZPZjmkrdZNoeXUE/edit?resourcekey=0-oDk0z1zbdv_gAuiQA_zgjg)**：最適合第三方與自訂代理的非同步代理與工具呼叫工作負載

Flex 隨用隨付（Flex PayGo）是
存取 Gemini 模型的高性價比選項，適用於可容忍較長回應時間與較高節流的
非關鍵工作負載。
與 Standard PayGo 相比，Flex PayGo 提供 50% 的折扣。

## 何時使用 Flex PayGo

Flex PayGo 非常適合不具時間敏感性的同步、可容忍延遲且非關鍵的工作。以下是範例使用案例：

- 離線分析文字、文件、圖片、音訊與影片檔案

- 評估模型品質

- 資料標註與標記

- 文件翻譯

- 建立產品型錄

> [!NOTE]
> **注意：** 對於可容忍 24 小時處理時間、且每天處理數千億 token 的大型工作負載，我們建議使用 [Gemini 批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference)，以獲得更好的輸送量與成功率。

## 支援的模型與位置

下列 Gemini 模型僅在 `global` 端點支援
Flex PayGo。
Flex PayGo 不支援區域或多區域端點。

- [`gemini-3.8-flash-cyber`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [`gemini-3.7-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [`gemini-3.6-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [`gemini-3.1-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [`gemini-3.1-pro-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt)
- [`gemini-3-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt)

## 請求酬載上限

對於酬載直接包含在請求主體中的請求，Flex PayGo 請求的總酬載大小上限為 20 MB。如要處理較大的檔案，請在請求中提供 Cloud Storage URI。

## 使用 Flex PayGo

如要使用 Flex PayGo 向 Gemini API 傳送請求，
你必須在請求中加入 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭。你可以用兩種方式使用 Flex PayGo：

- 先使用 Provisioned Throughput 配額（若有），再使用 Flex PayGo。

- 僅使用 Flex PayGo。

請注意，使用 Flex PayGo 的請求預期延遲會比
Standard PayGo 更長。

你可以將請求逾時上限設為 30 分鐘。

### 使用 Flex PayGo，並以 Provisioned Throughput 為預設

如要在使用 Flex PayGo 之前先利用任何可用的 Provisioned Throughput 配額，請在請求中加入標頭
`X-Vertex-AI-LLM-Shared-Request-Type: flex`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化你的 GenAI 用戶端以使用 Flex PayGo。完成
這個步驟後，你就不需要再調整程式碼，即可在同一個
用戶端上使用 Flex PayGo 與 Gemini API 互動。

<br />

> [!NOTE]
> 你可以使用 `timeout` 參數覆寫預設逾時。逾時以毫秒為單位指定。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex"
      },
    # timeout = 600000  # Timeout in milliseconds
  )
)
```

### REST


設定好環境後，你可以使用 REST 測試文字提示詞。
下列範例會向發布者模型端點傳送請求。

使用任何請求資料之前，請先進行下列替換。

<br />

- `PROJECT_ID`：你的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `MODEL_ID`：你要為其初始化 Flex PayGo 的模型 ID。如需支援 Flex PayGo 的模型清單，請參閱[模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt#supported-models)。
- `PROMPT_TEXT`：要包含在提示詞中的文字指示。JSON。

> [!NOTE]
> 你可以設定 `X-Server-Timeout` 標頭來覆寫預設逾時。逾時以秒為單位指定。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Server-Timeout: 600" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: flex" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

你應該會收到類似下列的 JSON 回應。

```bash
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
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```
請注意這個範例 URL 中的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後再傳回。如要降低真人受眾感受的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生時即串流傳回。
- 多模態模型 ID 位於 URL 末端、方法之前（例如 `gemini-3.5-flash`）。這個範例也可能支援其他模型。
- 當你使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

### 僅使用 Flex PayGo

如要僅使用 Flex PayGo，請在請求中加入標頭
`X-Vertex-AI-LLM-Request-Type: shared` 與
`X-Vertex-AI-LLM-Shared-Request-Type: flex`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化你的 GenAI 用戶端以使用 Flex PayGo。完成
這個步驟後，你就不需要再調整程式碼，即可在同一個
用戶端上使用 Flex PayGo 與 Gemini API 互動。

<br />

> [!NOTE]
> 你可以使用 `timeout` 參數覆寫預設逾時。逾時以毫秒為單位指定。

```python
from google import genai
from google.genai.types import HttpOptions
client = genai.Client(
  vertexai=True, project='your_project_id', location='global',
  http_options=HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex"
      },
    # timeout = 600000  # Timeout in milliseconds
  )
)
```

### REST

使用任何請求資料之前，請先進行下列替換：

- `PROJECT_ID`：你的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `MODEL_ID`：你要為其初始化 Flex PayGo 的模型 ID。如需支援 Flex PayGo 的模型清單，請參閱[模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt#supported-models)。
- `PROMPT_TEXT`：要包含在提示詞中的文字指示。JSON。

> [!NOTE]
> 你可以設定 `X-Server-Timeout` 標頭來覆寫預設逾時。逾時以秒為單位指定。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "X-Server-Timeout: 600" \
  -H "X-Vertex-AI-LLM-Request-Type: shared" \
  -H "X-Vertex-AI-LLM-Shared-Request-Type: flex" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" -d \
  $'{
      "contents": {
        "role": "model",
        "parts": { "text": "PROMPT_TEXT" }
    }
  }'
```

你應該會收到類似下列的 JSON 回應。

```bash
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
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```
請注意這個範例 URL 中的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後再傳回。如要降低真人受眾感受的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生時即串流傳回。
- 多模態模型 ID 位於 URL 末端、方法之前（例如 `gemini-3.5-flash`）。這個範例也可能支援其他模型。
- 當你使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

## 驗證 Flex PayGo 使用情況

你可以從回應中的流量類型驗證請求是否使用了 Flex PayGo，如下列範例所示。


### Python

你可以從回應中的 `traffic_type`
欄位驗證請求是否使用了
Flex PayGo。如果你的請求是使用
Flex PayGo 處理的，`traffic_type` 欄位會設為
`ON_DEMAND_FLEX`。

```python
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
  finish_reason=<FinishReason.STOP: 'STOP'>
)] create_time=datetime.datetime(2025, 12, 3, 20, 32, 55, 916498, tzinfo=TzInfo(0)) model_version='gemini-2.5-flash' prompt_feedback=None response_id='response_id' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=1408,
  candidates_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=1408
    ),
  ],
  prompt_token_count=5,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=5
    ),
  ],
  thoughts_token_count=1356,
  total_token_count=2769,
  traffic_type=\<TrafficType.ON_DEMAND_FLEX: 'ON_DEMAND_FLEX'\>
) automatic_function_calling_history=[] parsed=None
```

### REST

你可以從回應中的 `trafficType`
欄位驗證請求是否使用了
Flex PayGo。如果你的請求是使用
Flex PayGo 處理的，`trafficType` 欄位會設為
`ON_DEMAND_FLEX`。

```restructuredtext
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
    "trafficType": "ON_DEMAND_FLEX",
    "thoughtsTokenCount": 1054
  }
}
```

<br />

## Flex PayGo 的額外配額

除了內容產生請求可用的配額（包括溢流流量的 Provisioned Throughput 配額）之外，
使用 Flex PayGo 的請求還受下列配額限制：

| 說明 | 每個專案中每個基礎模型的 QPM |
|---|---|
| 每個專案中使用 Flex PayGo 的每個基礎模型請求配額 | 3000 |

## 後續步驟

資源

### [生成式 AI 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)


與 Agent Platform 特別相關的配額與限制。

資源

### [Agent Platform 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt)


與 Agent Platform 相關的配額與限制，不含產品特定的限制。

總覽

### [Google Cloud 配額](https://docs.cloud.google.com/docs/quotas/overview.md.txt)


瞭解 Google Cloud 如何限制你的 Google Cloud 專案可使用的資源量，以及配額如何適用於包括硬體、軟體與網路元件在內的各種資源類型。
