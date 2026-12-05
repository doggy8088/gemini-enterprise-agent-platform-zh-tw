---
title: "為 API 呼叫加上標籤"
original_title: "Add Labels to API Calls"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls"
lastmod: "2026-12-04T15:36:18+00:00"
---

您可以使用標籤，為 `generateContent`、
`interactions.create` 與 `rawPredict` 等 API 呼叫加上自訂中繼資料。本頁說明什麼是
標籤，並示範如何使用標籤來細分您的計費費用。

## 關於標籤

標籤是您可以指派給 `generateContent`、`interactions.create` 與 `rawPredict` 等 API 呼叫的鍵值對。它們能協助您
整理這些呼叫，並
以您需要的精細程度大規模管理用量與成本。您可以為每次呼叫附加一個
標籤，然後依據標籤篩選呼叫。標籤的相關資訊
會轉送至記錄與計費系統，讓您能依標籤細分
用量與計費費用。透過內建的
[計費報告](https://docs.cloud.google.com/billing/docs/how-to/reports.md.txt)，
您可以依標籤篩選及分組成本。您也可以使用標籤來
查詢
[計費資料匯出](https://docs.cloud.google.com/billing/docs/how-to/bq-examples.md.txt)。
如需瞭解建立標籤後如何使用，請參閱[標籤總覽中的範例](https://docs.cloud.google.com/resource-manager/docs/labels-overview#example)。

Agent Platform 支援兩種標籤：請求主體標籤，會
送達 Cloud Billing；以及標頭標籤，會出現在推論請求
中繼資料記錄中。下一節將比較兩者。

## 依使用案例選擇標籤

Agent Platform 提供兩種標籤機制。兩者的設定方式不同、
送達的目的地不同，在推論請求中繼資料記錄中出現的欄位也不同。您可以任選其一，或在支援的情況下於同一個
請求上同時使用兩者。

請求主體標籤的運作方式如下：

- 您在請求主體的 `labels` 欄位中設定它們。
- 它們會送達 Cloud Billing 與推論請求中繼資料記錄。
- 它們會出現在記錄項目的 `labels` 欄位中。
- 支援隨用隨付流量。
- 對於 Claude 等合作夥伴模型，請求標籤會改以 `X-Vertex-AI-Labels` 標頭傳送，而非放在請求主體中。它們會送達 Cloud Billing，但不會寫入推論請求中繼資料記錄。

標頭標籤的運作方式如下：

- 您在 `x-goog-agent-platform-observability-label-KEY` 請求標頭中設定它們。
- 它們只會送達推論請求中繼資料記錄。
- 它們會出現在記錄項目的 `jsonPayload.httpHeaders` 欄位中。
- 支援的 API 方法：Gemini 模型的 `generateContent` 與 `streamGenerateContent`，以及 Claude 模型的 `rawPredict` 與 `streamRawPredict`。支援的用量選項：Provisioned Throughput，以及該模型提供的所有隨用隨付選項。

> [!NOTE]
> **注意：** 標頭標籤永遠不會送達 Cloud Billing。如果您需要細分計費費用，請使用請求主體標籤。

## 在記錄項目中尋找各個標籤

單一請求可以同時攜帶兩種標籤。下列請求各設定了一個：

    POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-pro:generateContent
    x-goog-agent-platform-observability-label-team: payments

    {
      "labels": {"cost_center": "cc-1234"},
      "contents": [{"role": "user", "parts": [{"text": "..."}]}]
    }

兩個標籤會落在同一個記錄項目的不同欄位中：

```json
{
  "labels": {
    "gen_ai.operation.name": "generate_content",
    "cost_center": "cc-1234"
  },
  "jsonPayload": {
    "httpHeaders": {
      "x-goog-agent-platform-observability-label-team": {
        "values": ["payments"]
      }
    }
  }
}
```

兩種標籤類型佔據不同的欄位，因此查詢方式也不同。在
Logs Explorer 中：

    labels.cost_center="cc-1234"
    jsonPayload.httpHeaders."x-goog-agent-platform-observability-label-team".values="payments"

在 Observability Analytics 中：

```sql
JSON_VALUE(labels.cost_center) AS cost_center,
JSON_VALUE(json_payload.httpHeaders
  ["x-goog-agent-platform-observability-label-team"].values[0]) AS team
```

## 標頭標籤的運作方式

標頭標籤是推論請求中繼資料記錄的一部分。若要擷取它們，
請為專案[開啟推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable)。

每個標籤傳送一個標頭，並使用保留的前置字串。前置字串
不區分大小寫：

    x-goog-agent-platform-observability-label-KEY: VALUE

例如：

    x-goog-agent-platform-observability-label-team: payments
    x-goog-agent-platform-observability-label-application: invoice-ocr

每個標頭都會出現在記錄項目的 `jsonPayload.httpHeaders` 底下，以
轉為小寫的標頭名稱為鍵，值放在 `values` 陣列中，如
[在記錄項目中尋找各個標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt#where-in-log)所示。

Agent Platform 也會擷取一小組自有的標頭：
`x-vertex-ai-llm-request-type` 與 `x-vertex-ai-llm-shared-request-type`。不會
擷取其他標頭。

標頭標籤在 Gemini 與 Claude 上的運作方式相同，它們就是您
在推論請求中繼資料記錄中為 Claude 請求加上標籤的方法。

### 標頭標籤的限制

- 單一請求最多寫入 32 個標頭。當符合條件的標頭更多時，Agent Platform 會依字母升冪順序保留它們，並捨棄其餘標頭。捨棄過程不會發出通知。
- 長度超過 1,024 個位元組的標頭值會被截斷，且截斷會在儲存的值中標示。
- 同名的重複標頭會合併為單一項目，並包含多個值。

> [!CAUTION]
> **注意：** 32 個標頭的上限計算的是每一個被擷取的標頭，不只是您的標頭標籤。如果您的應用程式已傳送許多標頭，在仰賴標頭標籤歸因之前，請先計算其數量。

如需查詢標頭標籤，請參閱
[依自訂標頭標籤劃分的用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-labels)。

## 標籤的要求

套用至 API 呼叫的標籤必須符合下列
要求：

- 每個 API 呼叫對於 Google 模型最多可有 64 個標籤，對於合作夥伴模型最多可有 32 個標籤。
- 每個標籤都必須是鍵值對。
- 鍵的長度最少 1 個字元、最多 63 個字元，且不可為空。值可以為空，長度最多 63 個字元。
- 鍵與值只能包含小寫字母、數字字元、底線與連字號。所有字元都必須使用 UTF-8 編碼，且允許國際字元。鍵必須以小寫字母或國際字元開頭。
- 標籤的鍵部分在單一 API 呼叫中必須專屬。不過，您可以在多次呼叫中使用相同的鍵。

這些限制適用於每個標籤的鍵與值，以及
帶有標籤的個別 API 呼叫。對於您在專案內所有 API 呼叫中可建立的標籤鍵數量，
沒有限制。在相關聯計費帳戶的存續期間，每個標籤鍵在所有
請求中最多可有 1000 個專屬值。如果與標籤鍵相關聯的專屬值超過 1000 個，該標籤鍵可能會
在未經通知的情況下被捨棄。

## 標籤的常見用途

以下是標籤的一些常見使用案例：

- **團隊或成本中心標籤**：依據團隊或
  成本中心加上標籤，以區分不同
  團隊擁有的 API 呼叫（例如 `team:research` 與 `team:analytics`）。您可以使用這類
  標籤進行成本會計或預算編列。

- **元件標籤**：例如 `component:redis`、
  `component:frontend`, `component:ingest`, and `component:dashboard`.

- **環境或階段標籤**：例如
  `environment:production` and `environment:test`.

- **擁有權標籤**：用來識別負責
  營運的團隊，例如：`team:shopping-cart`。

- **最終使用者濫用歸因（`safety_identifier`）**：在
  Gemini 與 Veo 呼叫上附加匿名化的
  每使用者 ID（例如 `safety_identifier:user_session_001`），讓政策意見回饋能針對
  特定的最終使用者，而非您的整個專案。如需格式規則與
  範例，請參閱[在 API 呼叫中傳遞最終使用者安全識別碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring#pass-safety-identifier)。

> [!NOTE]
> **注意：** 請勿在標籤中包含敏感資訊，包括個人識別資訊，例如個人的姓名或職稱。標籤並非設計用來處理敏感資訊。

請避免建立大量專屬標籤，例如為每個 API 呼叫建立
時間戳記或個別值。建立大量
專屬鍵會使目錄變得雜亂、大幅增加查詢時的
載入時間，並使有效篩選與報告 API
呼叫變得困難。

## 支援請求標籤的模型

請求標籤與標頭標籤在不同的模型上受到支援。為請求加上請求標籤的功能
適用於 Google 模型與部分
合作夥伴模型。如果您為不支援的模型請求加上請求標籤，
該請求將會產生錯誤。Google 模型在請求主體的
`labels` 欄位中接收請求標籤。合作夥伴模型則在
`X-Vertex-AI-Labels` 標頭中接收。

### Google 模型


Google 模型在下列 API 方法上支援標籤：

- `generateContent`
- `streamGenerateContent`
- `predictLongRunning`（Veo 影片生成）
- `interactions.create`

### 合作夥伴模型


合作夥伴模型在下列 API 方法上支援標籤：

- `rawPredict`
- `streamRawPredict`

下列合作夥伴模型支援標籤：

- [Anthropic](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude.md.txt)
- [Mistral AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral.md.txt)


只有當請求使用
[PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt)
用量選項時，標籤才會轉送至 Cloud Billing。使用
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)
用量選項的請求會無聲地忽略請求中傳送的標籤。

## 支援標頭標籤的模型

標頭標籤只會寫入推論請求中繼資料記錄，因此它們
適用於該記錄所記載的模型與方法。

- Gemini 模型：`generateContent` 與 `streamGenerateContent`。
- Claude 模型：`rawPredict` 與 `streamRawPredict`。
- 用量選項：Provisioned Throughput，以及該模型提供的所有隨用隨付選項。
- 不支援其他合作夥伴模型，包括 Mistral AI。帶有標頭標籤傳送給它們的請求仍會成功，但不會寫入記錄項目，因此標籤不會被記錄在任何地方。
- 標頭標籤永遠不會送達 Cloud Billing。若要細分計費費用，請使用請求標籤。

## 為 Google 模型 API 呼叫加上請求標籤

若要為 `generateContent`、`streamGenerateContent` 或
`interactions.create` API 呼叫加上標籤，請進行下列操作：

### REST


在使用任何請求資料之前，
請進行下列替換：

- `GENERATE_RESPONSE_METHOD`：您希望模型生成的回應類型。請選擇一個能以您想要的方式回傳模型回應的方法：
  - `streamGenerateContent`：回應在生成時即時串流，以降低人類受眾感受到的延遲。
  - `generateContent`：回應在完整生成後才回傳。
- `LOCATION`：處理請求的區域。
- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- `MODEL_ID`：您要使用的模型的模型 ID。
- `ROLE`：對話中與內容相關聯的角色。即使在單輪使用案例中，也必須指定角色。可接受的值包括下列：
  - `USER`：指定由您傳送的內容。
  - `MODEL`：指定模型的回應。
-

  ```
  PROMPT_TEXT
  ```
  要包含在提示詞中的文字指示。JSON
- `LABEL_KEY`：您要與此 API 呼叫相關聯的標籤中繼資料。
- `LABEL_VALUE`：標籤的值。

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "PROMPT_TEXT" }
  },
  "labels": {
    "LABEL_KEY": "LABEL_VALUE"
  },
}
EOF
```


然後執行下列指令以傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

```
@'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "PROMPT_TEXT" }
  },
  "labels": {
    "LABEL_KEY": "LABEL_VALUE"
  },
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令以傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": Generative AI is a type of artificial intelligence (AI) that can **create new
            content**, like text, images, audio, video, and even code.
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.037841797,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.06347656
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.053466797,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08496094
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08154297,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.033203125
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.071777344,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.083984375
        }
      ],
      "avgLogprobs": -0.40486351219383448
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 5,
    "candidatesTokenCount": 555,
    "totalTokenCount": 560
  }
}
```

### Python


在嘗試此範例之前，請先依照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python

import os

from google import genai

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("LOCATION_ID")
GEMINI_MODEL = os.getenv("GEMINI_MODEL_ID", "gemini-3.8-flash")


def generate_content() -> genai.types.GenerateContentResponse:

    genai_client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION)

    labels = {
        "environment": "testing",
        "feature": "genai",
        "model": "gemini",
    }

    config = genai.types.GenerateContentConfig(temperature=0.4, labels=labels)

    response = genai_client.models.generate_content(
        model=GEMINI_MODEL, contents="What is Generative AI?", config=config
    )

    print(response.text)
    return response

```

Google Cloud 產品向 Cloud Billing 程序回報用量與成本資料的
間隔各不相同。因此，您使用
Google Cloud 服務的時間，與用量及成本可在
Cloud Billing 中查看的時間之間，可能會出現延遲。通常您的成本會在一天內可供查看，但有時
可能需要超過 24 小時。

## 為合作夥伴模型 API 呼叫加上請求標籤

> [!NOTE]
> **注意：** `X-Vertex-AI-Labels` 標頭不會寫入推論請求記錄。若要在記錄中為 Claude 請求加上標籤，請傳送[標頭標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt#add-header-labels)，它們會出現在 `jsonPayload.httpHeaders` 中。

若要為 `rawPredict` 或 `streamRawPredict` API 呼叫加上標籤，請進行
下列操作：

### REST

在使用任何請求資料之前，請進行下列替換：

- `PROJECT_ID`：您的專案 ID。
- `MODEL_ID`：您要使用的模型的模型 ID。例如 `claude-opus-4-6`。

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看有效的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，
以在目前目錄中建立或覆寫此檔案：

```bash
cat > request.json << 'EOF'
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
    {
      "role": "user",
      "content": "What is Generative AI?"
    }
  ],
  "max_tokens": 1024,
  "stream": false
}
EOF
```

然後執行下列指令以傳送您的 REST 請求：

```bash
REQUEST_LABELS=$(echo -n '{"team": "research", "component": "frontend"}' | base64 --wrap 0)

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "X-Vertex-AI-Labels: ${REQUEST_LABELS}" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d @request.json \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:rawPredict"
```

### Python


在嘗試此範例之前，請先依照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

在使用任何請求資料之前，請進行下列替換：

- `PROJECT_ID`：您的專案 ID。
- `MODEL_ID`：您要使用的模型的模型 ID。例如 `claude-opus-4-6`。

```python
import base64
import json

from google.cloud.aiplatform import aiplatform_v1
from google.api import httpbody_pb2

project_id = "PROJECT_ID"
model_id = "MODEL_ID"
request_body = {
    "anthropic_version": "vertex-2023-10-16",
    "messages": [{
        "role": "user",
        "content": [{"type": "text", "text": "What is Generative AI?"}]
    }],
    "max_tokens": 256,
    "stream": True,
}

# Encode labels to base64 for the X-Vertex-AI-Labels header
labels = {
    "team": "research",
    "component": "frontend",
    "environment": "production",
}
labels_json = json.dumps(labels).encode("utf-8")
vertex_header_value = base64.b64encode(labels_json)

endpoint_id=f"projects/{project_id}/locations/global/publishers/anthropic/models/{model_id}"
client = aiplatform_v1.PredictionServiceClient()
responses = client.stream_raw_predict(
    request=aiplatform_v1.StreamRawPredictRequest(
        endpoint=endpoint_id,
        http_body=httpbody_pb2.HttpBody(
            data=json.dumps(request_body).encode("utf-8"),
            content_type="application/json",
        ),
    ),
    metadata=[("x-vertex-ai-labels", vertex_header_value)],
)

for response in responses:
  print(response.data.decode("utf-8"))
```

## 為 API 呼叫加上標頭標籤

標頭標籤不需要變更請求主體。為每個標籤加上一個
`x-goog-agent-platform-observability-label-KEY` 標頭，即可套用至任何
受支援的請求。下列範例顯示請求內容，以及推論請求中繼資料記錄項目中由此產生的欄位，取自 2026-10-14 的測試請求。

### 為 Gemini 模型 API 呼叫加上標頭標籤

以 `generateContent` 或 `streamGenerateContent` 傳送標頭標籤。請將
`PROJECT_ID` 替換為您的專案 ID。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "x-goog-agent-platform-observability-label-team: payments" \
  -H "x-goog-agent-platform-observability-label-application: invoice-ocr" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-flash:generateContent" \
  -d '{"contents": [{"role": "user", "parts": [{"text": "What is Generative AI?"}]}]}'
```

記錄項目會將每個標籤記錄在 `jsonPayload.httpHeaders` 底下。標頭標籤
也會記錄在 Provisioned Throughput 流量上，這是請求標籤
不支援的：

```json
{
  "method": "GENERATE_CONTENT",
  "trafficType": "PROVISIONED_THROUGHPUT",
  "httpHeaders": {
    "x-goog-agent-platform-observability-label-application": {"values": ["invoice-ocr"]},
    "x-goog-agent-platform-observability-label-team": {"values": ["payments"]}
  },
  "generateContentDetails": {"usageMetadata": {"promptTokenCount": 6, "candidatesTokenCount": 1, "totalTokenCount": 7}},
  "provisionedThroughput": {"accountingResource": "projects/PROJECT_NUMBER", "ptChargedInputTokenCount": "6", "ptChargedOutputTokenCount": "9"}
}
```

### 為 Claude 模型 API 呼叫加上標頭標籤

以 `rawPredict` 或 `streamRawPredict` 傳送標頭標籤。請替換
`PROJECT_ID` 與 `MODEL_ID`，例如
`claude-opus-4-6`。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "x-goog-agent-platform-observability-label-team: payments" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/anthropic/models/MODEL_ID:rawPredict" \
  -d '{"anthropic_version": "vertex-2023-10-16", "messages": [{"role": "user", "content": "What is Generative AI?"}], "max_tokens": 256}'
```

記錄項目會將標籤記錄在 `jsonPayload.httpHeaders` 底下，位於
Claude 的 token 計數旁邊：

```json
{
  "method": "RAW_PREDICT",
  "trafficType": "ON_DEMAND",
  "httpHeaders": {
    "x-goog-agent-platform-observability-label-team": {"values": ["payments"]}
  },
  "rawPredictDetails": {"usageMetadata": {"input_tokens": 17, "output_tokens": 16, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}}
}
```

Claude 請求也可以在 `X-Vertex-AI-Labels`
標頭中攜帶請求標籤，如
[為合作夥伴模型 API 呼叫加上請求標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt#add_a_label_to_a_partner_model_api_call)所示。
這些標籤會送達 Cloud Billing，但不會寫入記錄項目。

### 查詢標頭標籤

在 Logs Explorer 中，依某個標頭標籤值進行篩選：

    jsonPayload.httpHeaders."x-goog-agent-platform-observability-label-team".values="payments"

在 Observability Analytics 中，使用
[記錄推論請求中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)
頁面上的[依自訂標頭標籤劃分的用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-labels)
查詢，依標頭標籤進行分組。