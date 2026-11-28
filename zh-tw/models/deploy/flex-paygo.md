---
title: "Flex 隨用隨付"
original_title: "Flex Paygo"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/flex-paygo"
lastmod: "2026-09-16T07:54:33+00:00"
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

Flex 隨用隨付（Flex PayGo）是一種具成本效益的選項，適合存取 Gemini 模型，用於可容忍較長回應時間與較高節流的非關鍵工作負載。與 Standard PayGo 相比，Flex PayGo 提供 50% 折扣。

## 何時使用 Flex PayGo

Flex PayGo 非常適合不要求時效的同步、可容忍延遲且非關鍵的任務。下列為範例使用情境：

- 文字、文件、圖片、音訊與影片檔案的離線分析
- 模型品質評估
- 資料註記與標記
- 文件翻譯
- 建置產品型錄

> [!NOTE]
> **注意：** 對於可容忍 24 小時周轉時間、且每天處理數千億 token 的大型工作負載，我們建議使用[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference)，以提升輸送量與成功率。

## 支援的模型與位置

下列[預覽版](https://cloud.google.com/products#product-launch-stages) Gemini 模型僅在 `global` 端點支援 Flex PayGo。Flex PayGo 不支援區域或多區域端點。

## 請求酬載限制

Flex PayGo 請求的總酬載大小上限為 20 MB。對於超過 20 MB 的酬載，請改為提供 Cloud Storage URI。

## 使用 Flex PayGo

如要使用 Flex PayGo 將請求傳送至 Gemini API，您必須在請求中包含 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭。您可以透過兩種方式使用 Flex PayGo：

- 先使用 Provisioned Throughput 配額（若可用），再使用 Flex PayGo。
- 只使用 Flex PayGo。

使用 Flex PayGo 的請求，其預期延遲比 Standard PayGo 更長。

您可以將請求逾時設定為最長 30 分鐘。

### 使用 Flex PayGo，同時以 PT 為預設

如要在使用 Flex PayGo 之前，先運用任何可用的 PT 配額，請在您的請求中包含標頭 `X-Vertex-AI-LLM-Shared-Request-Type: flex`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需更多資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化您的 GenAI 用戶端以使用 Flex PayGo。完成此步驟後，您不需要再對程式碼做進一步調整，即可在同一個用戶端上使用 Flex PayGo 與 Gemini API 互動。

<br />

> [!NOTE]
> 您可以使用 `timeout` 參數覆寫預設逾時。逾時以毫秒為單位指定。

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

使用任何請求資料之前，請先進行下列替換。

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers)。
- `MODEL_ID`：您要為其初始化 Flex PayGo 的模型 ID。
- `PROMPT_TEXT`：要包含在提示詞中的文字指令。JSON。

> [!NOTE]
> 您可以透過設定 `X-Server-Timeout` 標頭覆寫預設逾時。逾時以秒為單位指定。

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

您應該會收到類似下列的 JSON 回應。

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

### 只使用 Flex PayGo

如要只使用 Flex PayGo，請在您的請求中包含標頭 `X-Vertex-AI-LLM-Request-Type: shared` 與 `X-Vertex-AI-LLM-Shared-Request-Type: flex`，如下列範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需更多資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

初始化您的 GenAI 用戶端以使用 Flex PayGo。完成此步驟後，您不需要再對程式碼做進一步調整，即可在同一個用戶端上使用 Flex PayGo 與 Gemini API 互動。

<br />

> [!NOTE]
> 您可以使用 `timeout` 參數覆寫預設逾時。逾時以毫秒為單位指定。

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

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers)。
- `MODEL_ID`：您要為其初始化 Flex PayGo 的模型 ID。
- `PROMPT_TEXT`：要包含在提示詞中的文字指令。JSON。

> [!NOTE]
> 您可以透過設定 `X-Server-Timeout` 標頭覆寫預設逾時。逾時以秒為單位指定。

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

您應該會收到類似下列的 JSON 回應。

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

## 驗證 Flex PayGo 使用情形

您可以從回應中的流量類型驗證請求是否使用了 Flex PayGo，如下列範例所示。


### Python

您可以從回應中的 `traffic_type` 欄位驗證請求是否使用了 Flex PayGo。如果您的請求是使用 Flex PayGo 處理的，`traffic_type` 欄位會設為 `ON_DEMAND_FLEX`。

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

您可以從回應中的 `trafficType` 欄位驗證請求是否使用了 Flex PayGo。如果您的請求是使用 Flex PayGo 處理的，`trafficType` 欄位會設為 `ON_DEMAND_FLEX`。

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

除了內容生成請求的可用配額（包括溢出流量的 PT 配額）之外，使用 Flex PayGo 的請求還受下列配額約束：

| 說明 | 每個專案中每個基礎模型的 QPM |
|---|---|
| 每個專案中每個基礎模型使用 Flex PayGo 的請求配額 | 3000 |
