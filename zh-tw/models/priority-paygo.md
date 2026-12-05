---
title: "優先按量付費"
original_title: "Priority Paygo"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo"
lastmod: "2026-12-04T00:47:36+00:00"
---

優先按量付費（Priority PayGo）是一種用量選項，
效能比 Standard PayGo 更穩定，
且不需要像 Provisioned Throughput 那樣預先承諾用量。

使用 Priority PayGo 時，您會依 token 用量計費，費率
高於 Standard PayGo。如要瞭解定價資訊，請參閱
[Gemini Enterprise Agent Platform 定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 何時使用 Priority PayGo

Priority PayGo 非常適合流量波動或難以預測的
業務關鍵工作負載。以下是範例用途：

- 面向客戶的虛擬助理
- 代理工作流程與跨代理互動
- 研究模擬

## 支援的模型與位置

一般而言，Priority PayGo 支援 `global`、`us`
與 `eu` 端點。不過，部分模型（例如 Gemini 2.5 模型）可能不
支援全部三個端點。請查看從
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 連結的各模型頁面，瞭解
使用 Priority PayGo 時支援哪些端點。

當您將 Priority PayGo 請求傳送至 `us` 或 `eu` 多區域端點時，機器學習（ML）處理會在該端點轄區的[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing)承諾下，保留在該轄區內。這項承諾在下列情況也適用：

- 請求因該多區域沒有多餘的優先容量而降級至 Standard PayGo（`trafficType: ON_DEMAND`）。
- Provisioned Throughput 溢出流量以 `X-Vertex-AI-LLM-Shared-Request-Type: priority` 標頭傳送。

如需支援區域與多區域 ML 處理的功能清單，請參閱[支援的功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt)。

下列模型支援 Priority PayGo：

- [`gemini-4-neon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [`gemini-4-neon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [`gemini-4-carbon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [`gemini-4-carbon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [`gemini-4-argon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [`gemini-4-argon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [`gemini-3.8-flash-cyber`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [`gemini-3.7-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [`gemini-3.6-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [`gemini-3.1-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [`gemini-3.1-pro-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt)
- [`gemini-3-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt)
- [`gemini-2.5-pro`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)
- [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)

## 使用 Priority PayGo

如要使用 Priority PayGo 向 Gemini API 傳送請求，
您必須在請求中加入 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭。您可以用兩種方式使用 Priority PayGo：

- 使用 Provisioned Throughput 配額（如有），並溢出至 Priority PayGo。

- 僅使用 Priority PayGo。

下列範例使用 `global` 端點。如要改將請求傳送至
多區域端點，請將 `global` 換成 `us` 或 `eu`。對於 REST
請求，您也必須將 `aiplatform.googleapis.com` 主機名稱換成
`aiplatform.us.rep.googleapis.com` 或 `aiplatform.eu.rep.googleapis.com`。如要
進一步瞭解，請參閱
[多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#multi-region_endpoints)。

### 使用 Priority PayGo，並以 Provisioned Throughput 為預設

如要在使用 Priority PayGo 之前先用盡任何可用的 Provisioned Throughput 配額，
請在請求中加入
`X-Vertex-AI-LLM-Shared-Request-Type: priority` 標頭，如下列
範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱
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

初始化您的 GenAI 用戶端以使用 Priority PayGo。完成
這個步驟後，您就不需要再調整程式碼，即可使用同一個
用戶端透過 Priority PayGo 與 Gemini API 互動。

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


設定好環境之後，您可以使用 REST 測試文字提示詞。下列
範例會向發布者模型端點傳送請求。

使用任何請求資料之前，請先進行下列替換：

<br />

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `MODEL_ID`：您要為其初始化 Priority PayGo 的模型 ID。如需支援 Priority PayGo 的模型清單，請參閱[模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#supported-models)。
- `PROMPT_TEXT`：要包含在提示詞中的文字指令。JSON。

```bash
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
```

您應該會收到類似下列的 JSON 回應。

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
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後再傳回。如要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生時即時串流。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。這個範例也可能支援其他模型。

### 僅使用 Priority PayGo

如要僅使用 Priority PayGo，請在請求中加入
`X-Vertex-AI-LLM-Request-Type: shared` 與
`X-Vertex-AI-LLM-Shared-Request-Type: priority` 標頭，如下列
範例所示。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱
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

初始化您的 GenAI 用戶端以使用 Priority PayGo。完成
這個步驟後，您就不需要再調整程式碼，即可使用同一個
用戶端透過 Priority PayGo 與 Gemini API 互動。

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

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `MODEL_ID`：您要為其初始化 Priority PayGo 的模型 ID。如需支援 Priority PayGo 的模型清單，請參閱[模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#supported-models)。
- `PROMPT_TEXT`：要包含在提示詞中的文字指令。JSON。

```bash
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
```

您應該會收到類似下列的 JSON 回應。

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
    "trafficType": "ON_DEMAND_PRIORITY",
    "thoughtsTokenCount": 1054
  }
}
```

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後再傳回。如要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生時即時串流。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。這個範例也可能支援其他模型。

## 驗證 Priority PayGo 用量

您可以從回應中的流量類型驗證請求是否使用了 Priority PayGo，
如下列範例所示。


### Python

您可以從回應中的 `traffic_type`
欄位驗證請求是否使用了
Priority PayGo。如果您的請求是使用
Priority PayGo 處理，`traffic_type` 欄位會設為
`ON_DEMAND_PRIORITY`。

```python
sdk_http_response=HttpResponse(
  headers=<dict len=9>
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
  traffic_type=<TrafficType.ON_DEMAND_PRIORITY: 'ON_DEMAND_PRIORITY'>
) automatic_function_calling_history=[] parsed=None
```

### REST

您可以從回應中的 `trafficType`
欄位驗證請求是否使用了
Priority PayGo。如果您的請求是使用
Priority PayGo 處理，`trafficType` 欄位會設為
`ON_DEMAND_PRIORITY`。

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

## 吞吐量限制

Priority PayGo 在機構層級為每個模型提供基準吞吐量限制，以經消耗率調整的 token 計算，每分鐘 token 數（TPM）：

- **Gemini Pro、Neon、Carbon 與 Argon 模型**：每分鐘 10,000,000 個 token
- **Gemini Flash、Flash-Lite 與 Hydrogen 模型**：每分鐘 50,000,000 個 token

這些限制會立即提供給您的機構使用。沒有暖機
期，也不需要先建立持續用量才能達到這些限制。與
[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt#usage-tiers-and-throughput) 類似，
模型系列顯示的吞吐量限制會獨立套用到該
系列中的每個模型。

這些 TPM 限制衡量的是*經消耗率調整的* token，而非原始 token 數量。Agent Platform 計算 token 用量的方式，與 Provisioned Throughput 使用的各模型[消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#gsu-burndown-rate)相同：

- **快取的輸入 token**：從隱式或顯式[脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)讀取的內容，會以模型的快取消耗率按折扣費率計費。例如，快取折扣為 95% 時，每個快取的輸入 token 在計算 TPM 限制時只計為 0.05 個 token。快取命中可讓您在相同限制內處理更多的原始輸入 token。
- **輸出與多模態 token**：輸出 token（包括思考 token）與非文字輸入 token，會以模型的消耗率乘數計費。

如需各模型的確切乘數與快取折扣，請參閱[支援的模型與消耗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。

超出限制的流量不會自動降級。當容量
可用時，Agent Platform 會繼續以優先方式處理該流量，
並依 Priority PayGo 費率計費。只有在沒有多餘容量能以優先方式
處理請求時，請求才會降級
至 Standard PayGo，這些請求會依
Standard PayGo 費率計費。

您可以從回應驗證請求是否被降級。對於
降級至 Standard PayGo 的請求，流量類型會設為
`ON_DEMAND`。如要進一步瞭解，請參閱
[驗證 Priority PayGo 用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt#verify-usage)。

如要降低降級的機會，請將流量平均分散在每一分鐘內，
不要在秒級產生尖銳的突增。如果您的工作負載需要更高的
限制，請聯絡您的業務團隊。對於需要專用、保證
容量的工作負載，請參閱
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。

## 後續步驟

- 如要進一步瞭解 Provisioned Throughput，請參閱 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
- 如要瞭解 Agent Platform 的配額與限制，請參閱 [Gemini Enterprise Agent Platform 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。
- 如要進一步瞭解 Google Cloud 配額與系統限制，請參閱 [Cloud Quotas 文件](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。
