---
title: "Gemini 4 Hydrogen"
original_title: "Gemini 4 Hydrogen"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen"
lastmod: "2026-11-20T00:25:24+00:00"
---

**Gemini 4 Hydrogen** 以尖端智慧結合速度與效率，支援日常程式設計與代理式企業工作流程。

本文件說明 Hydrogen 的主要功能、它強制採用的 API 慣例、如何從 Gemini 3.8 Flash 與更早的 Gemini 3 Flash 模型遷移至此模型，以及快速入門。如需 Gemini 4 家族的總覽，請參閱 [開始使用 Gemini 4](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt)。

## Gemini 4 Hydrogen 的主要功能

Gemini 4 Hydrogen 包含下列功能：

- **統一的輸入與輸出 token 上限**：Hydrogen 採用統一的 1,048,576 token 上限，輸入與輸出 token 都計入其中（輸出包括思考、函式呼叫與最終回應）。
- **最長可達 1,048,576 個 token 的長解碼**：Hydrogen 將生成長度延伸至單一 65,536 個 token 的前景區段（串流或非串流）以上，在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 與 `GenerateContent`（`v1beta1`）上最高可達 1,048,576 個 token（扣除您的輸入 token）。Google Gen AI SDK 會自動跨區段處理 `continuation_token`，您也可以執行非同步、由伺服器管理的背景解碼（`background=true`），或在自訂接續迴圈中自行管理 `continuation_token`。
- **思考等級**：Hydrogen 支援 `LOW`、`MEDIUM`、`HIGH`（預設值）與 `XHIGH`。
- **隱含快取與持久性快取**：隱含快取會自動套用於 4,096 個 token 以上的共用提示詞前綴，持久性快取預設啟用。不支援明確的上下文快取。
- **Office 與 OpenDocument 檔案輸入**：除了 PDF 與純文字之外，Hydrogen 在 `GenerateContent` 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上都接受 Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、`.ods`）檔案，可行內傳入或來自 Cloud Storage，包括位於 [多型態 `FunctionResponse` 部分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#mm-fr)之內。
- **代理式影片理解**：代理式影片理解已正式推出，預設為關閉。

## 快速入門

開始之前，您必須使用應用程式預設憑證（ADC）或 API 金鑰向 Gemini Enterprise Agent Platform 進行驗證。詳情請參閱 [開始使用 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start)。

在下列程式碼區塊中，請將 `PROJECT_ID` 換成您的專案 ID。

### 在 Agent Studio 中試用

如要在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-hydrogen) 介面中測試提示詞並設定 `gemini-4-hydrogen`，請執行下列步驟：

1. 在您的 Google Cloud 專案中開啟 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-4-hydrogen)，並在 Gemini 群組下選取 `gemini-4-hydrogen`。
2. 在 **Model settings** 中設定下列選項：
   - **Thinking level**：選擇 `Low`、`Medium`、`High`（預設）或 `Extra high`。
   - **Region**：選取 `Global`、`us` 或 `eu`。
   - **Output token limit**：設定在 `32,768` 到 `1,048,576` 之間（預設為 `1,048,576`）。對於超過單一請求上限的回應，Agent Studio 會自動處理接續 token。

### 安裝

升級至最新版 Google Gen AI SDK。在 Interactions API 上使用自動接續功能，Python 需要 `google-genai >= 2.34.0`、JavaScript/TypeScript 需要 `@google/genai >= 2.32.0`、Go 需要 `>= 1.77.0`、Java 需要 `>= 1.80.0`（在 `GenerateContent` 上，自動接續需要 Python `>= 2.30.1`、JavaScript/TypeScript `>= 2.29.1`、Go `>= 1.74.0`、Java `>= 1.77.0`、.NET `>= 1.26.0` 或 Kotlin `>= 1.6.0`）：

```bash
pip install --upgrade "google-genai>=2.34.0"
```

### 基本請求

使用 Google Gen AI SDK 或 REST 將請求傳送至 `gemini-4-hydrogen`：

### Python (GenerateContent)

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",  # Default: "HIGH" (Valid: "LOW", "MEDIUM", "HIGH", "XHIGH")
        ),
    ),
)
print(response.text)
```

### Python (Interactions API)

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

# Turn 1: Initial request (stored server-side by default)
turn1 = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    store=True,
)
print(turn1.output_text)

# Turn 2: Continue the conversation using previous_interaction_id
turn2 = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Add a bounded backpressure policy and unit tests for concurrent writers.",
    previous_interaction_id=turn1.id,
)
print(turn2.output_text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
-H "Content-Type: application/json" \
"https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-hydrogen:generateContent" \
-d '{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Provide an architectural review of this Go interface."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingConfig": {
      "thinkingLevel": "HIGH"
    }
  }
}'
```

### 結構化輸出

如要生成符合結構定義的 JSON 輸出，請設定 `response_mime_type` 與 `response_schema`：

```python
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

class ArchitectureReview(BaseModel):
    component: str = Field(description="Service or module name")
    bottlenecks: list[str] = Field(description="Throughput or latency bottlenecks")
    recommended_changes: list[str] = Field(description="Concrete refactoring steps")

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Review a synchronous order-processing pipeline backed by a single primary database at 15,000 writes/sec.",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ArchitectureReview,
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
    ),
)
print(response.text)
```

### 長解碼範例

根據預設，單一前景 API 區段最多生成 65,536 個輸出 token（串流或非串流），其中輸出包括思考、函式呼叫與最終回應。如要生成最長達 1,048,576 個 token（扣除您的輸入 token）的補全結果，可在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent` 上使用長解碼。接續選項、狀態轉換與驗證規則請參閱 [長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes)。

> [!NOTE]
> **注意：** **已知問題**：在 Agent Platform 上，Interactions API 與 `GenerateContent`（`generateContent` 與 `streamGenerateContent`）的長解碼（`continuation_token`）僅支援 `v1beta1` API（不支援 `v1`）。Google Gen AI SDK 預設使用 `v1beta1`，除非您覆寫 `api_version='v1'`；若直接呼叫 REST，請如下列範例所示使用 `/v1beta1/` 端點路徑。

#### 透過 Interactions API 使用長解碼

在 `google-genai >= 2.34.0`（Python）、`@google/genai >= 2.32.0`（JavaScript/TypeScript）、Go `>= 1.77.0` 與 Java `>= 1.80.0` 中，只要某個區段傳回 `status="requires_continuation"`，`interactions.create()` 就會自動跨區段跟隨 `continuation_token`。您也可以選擇退出（`automatic_continuation=False`），改為執行自訂的已儲存（`store=True`）或無狀態（`store=False`）迴圈：

### Python (SDK automatic)

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Automatic continuation is enabled by default in google-genai >= 2.34.0.
# Unary calls merge all segments into one Interaction with summed usage.
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a complete formal proof of the prime number theorem.",
    generation_config={
        "max_output_tokens": 256000,
        "thinking_level": "high",
    },
)
print(interaction.output_text)
print(f"Merged segment IDs: {interaction.continuation_ids}")
print(f"Initial input tokens: {interaction.usage.initial_input_tokens}")

# Streaming yields events across all segments in order. Intermediate segments
# emit interaction.completed with status="requires_continuation".
stream = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a complete formal proof of the prime number theorem.",
    stream=True,
    generation_config={
        "max_output_tokens": 256000,
        "thinking_level": "high",
    },
)
for event in stream:
    if event.event_type == "step.delta" and getattr(event.delta, "text", None):
        print(event.delta.text, end="", flush=True)
    elif (
        event.event_type == "interaction.completed"
        and event.interaction.status != "requires_continuation"
    ):
        print(f"\nFinal status: {event.interaction.status}")

# Optional: Delete each stored server segment (last segment first) before its 7-day TTL expires.
for segment_id in reversed(interaction.continuation_ids or [interaction.id]):
    client.interactions.delete(id=segment_id)

# Set automatic_continuation=False to return after a single segment.
single_segment = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a complete formal proof of the prime number theorem.",
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
    automatic_continuation=False,
)
```

### Python (Custom loop)

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

prompt = "Write a complete formal proof of the prime number theorem."

# Stored loop (store=True, default): chain previous_interaction_id + continuation_token
# without resending input.
segment = client.interactions.create(
    model="gemini-4-hydrogen",
    input=prompt,
    store=True,
    generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
    automatic_continuation=False,
)
full_text = segment.output_text or ""

while segment.status == "requires_continuation" and segment.continuation_token:
    segment = client.interactions.create(
        model="gemini-4-hydrogen",
        previous_interaction_id=segment.id,
        continuation_token=segment.continuation_token,
        generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
        automatic_continuation=False,
    )
    full_text += segment.output_text or ""

# If status == "incomplete", max_output_tokens was exhausted; raise max_output_tokens to continue.
if segment.status == "incomplete" and segment.continuation_token:
    segment = client.interactions.create(
        model="gemini-4-hydrogen",
        previous_interaction_id=segment.id,
        continuation_token=segment.continuation_token,
        generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
    )
    full_text += segment.output_text or ""

# Stateless loop (store=False): resend original input + continuation_token
# with no previous_interaction_id.
stateless_seg = client.interactions.create(
    model="gemini-4-hydrogen",
    input=prompt,
    store=False,
    generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
    automatic_continuation=False,
)
stateless_text = stateless_seg.output_text or ""
while stateless_seg.status == "requires_continuation" and stateless_seg.continuation_token:
    stateless_seg = client.interactions.create(
        model="gemini-4-hydrogen",
        input=prompt,
        store=False,
        continuation_token=stateless_seg.continuation_token,
        generation_config={"max_output_tokens": 131072, "thinking_level": "high"},
        automatic_continuation=False,
    )
    stateless_text += stateless_seg.output_text or ""
```

### REST (Stored)

```bash
# Segment 1: Start a stored interaction (store=true by default)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'

# Segment 2: When status is "requires_continuation", pass previous_interaction_id
# and continuation_token without resending input
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": true,
    "previous_interaction_id": "SEGMENT_1_ID",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'
```

### REST (Stateless)

```bash
# Segment 1: Stateless interaction (store=false)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": false,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'

# Segment 2: Resend the original input and continuation_token (no previous_interaction_id)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "store": false,
    "input": "Write a complete formal proof of the prime number theorem.",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 131072,
      "thinking_level": "high"
    }
  }'
```

若要進行非同步、由伺服器管理的執行（`background=True` 搭配 `store=True`），或從串流檢查點復原（自 65,536 個輸出 token 起發出、其後每 5,000 個 token 發出一次的 `interaction.status_update` 事件），請使用下列模式：

### Python (Background)

```python
import time
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Start a server-managed background long decode (requires store=True)
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a complete formal proof of the prime number theorem.",
    background=True,
    store=True,
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
)

while interaction.status in ("queued", "in_progress"):
    time.sleep(10)
    interaction = client.interactions.get(id=interaction.id)

print(f"Status: {interaction.status}")
print(interaction.output_text)

# Optional: Cancel an in-progress background interaction and resume later
# from its persisted checkpoint continuation_token (if >= 65,536 tokens decoded).
# cancelled = client.interactions.cancel(id=interaction.id)
# if cancelled.continuation_token:
#     resumed = client.interactions.create(
#         model="gemini-4-hydrogen",
#         previous_interaction_id=cancelled.id,
#         continuation_token=cancelled.continuation_token,
#         background=True,
#         generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
#     )
```

### REST (Background)

```bash
# Start a server-managed background long decode (requires store=true)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "background": true,
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'

# Poll the interaction until status reaches completed, incomplete, failed, or cancelled
curl -s -X GET \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"

# Optional: Cancel an in-progress background decode
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel"

# Optional: Resume a cancelled background decode from its checkpoint continuation_token
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "background": true,
    "store": true,
    "previous_interaction_id": "INTERACTION_ID",
    "continuation_token": "CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'
```

### Python (Streaming checkpoints)

```python
from google import genai
from google.genai import errors

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# With default automatic_continuation=True, stream=True automatically
# reconnects from the latest interaction.status_update checkpoint (65,536
# output tokens, then every 5,000 tokens) if no output was yielded after the
# checkpoint. If a disconnect occurs after output was yielded since the last
# checkpoint, the SDK raises ContinuationInterruptedError so you can resume
# from err.continuation_token.
stream = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Write a complete formal proof of the prime number theorem.",
    stream=True,
    store=True,
    generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
)

try:
    for event in stream:
        if event.event_type == "step.delta" and getattr(event.delta, "text", None):
            print(event.delta.text, end="", flush=True)
except errors.ContinuationInterruptedError as err:
    # Resuming from a mid-segment checkpoint regenerates any output yielded
    # after that checkpoint.
    if err.interaction_id and err.continuation_token:
        resumed_stream = client.interactions.create(
            model="gemini-4-hydrogen",
            previous_interaction_id=err.interaction_id,
            continuation_token=err.continuation_token,
            stream=True,
            store=True,
            generation_config={"max_output_tokens": 256000, "thinking_level": "high"},
        )
        for event in resumed_stream:
            if event.event_type == "step.delta" and getattr(event.delta, "text", None):
                print(event.delta.text, end="", flush=True)
```

### REST (Streaming checkpoints)

```bash
# Start a streaming interaction; save interaction.id from interaction.created
# and the latest continuation_token from interaction.status_update SSE events
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "stream": true,
    "store": true,
    "input": "Write a complete formal proof of the prime number theorem.",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'

# Resume a dropped stream from the last saved checkpoint continuation_token
# (for store=false, resend the original input instead of previous_interaction_id)
curl -N -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" \
  -d '{
    "model": "gemini-4-hydrogen",
    "stream": true,
    "store": true,
    "previous_interaction_id": "SEGMENT_ID",
    "continuation_token": "CHECKPOINT_CONTINUATION_TOKEN",
    "generation_config": {
      "max_output_tokens": 256000,
      "thinking_level": "high"
    }
  }'
```

#### 透過 GenerateContent 使用長解碼

在 `GenerateContent`（`v1beta1`）上，將串流或非串流請求的 `max_output_tokens` 設為大於 65,536（最高 1,048,576）。當 `finish_reason` 為 `CONTINUATION` 時，Google Gen AI SDK 會自動跨區段跟隨 `continuation_token`（在 `GenerateContentConfig` 中設定 `automatic_continuation=False` 可選擇退出），或者您可以在自訂迴圈中傳入 `continuation_token`：

### Python (SDK - Recommended)

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

# Automatic continuation is enabled by default in google-genai >= 2.30.1.
# Chunks across all continuation requests are yielded as a single stream.
for chunk in client.models.generate_content_stream(
    model="gemini-4-hydrogen",
    contents="Write a complete formal proof of the prime number theorem.",
    config=types.GenerateContentConfig(
        max_output_tokens=256000,
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
    ),
):
    print(chunk.text, end="")

# Set automatic_continuation=False to disable automatic continuation.
for chunk in client.models.generate_content_stream(
    model="gemini-4-hydrogen",
    contents="Write a complete formal proof of the prime number theorem.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="HIGH"),
        automatic_continuation=False,
    ),
):
    print(chunk.text, end="")
```

### REST (Custom continuation loop)

```bash
# Request 1: Initial request with maxOutputTokens > 65,536
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-hydrogen:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{"text": "Write a complete formal proof of the prime number theorem."}]
    }],
    "generationConfig": {
      "maxOutputTokens": 131072,
      "thinkingConfig": {"thinkingLevel": "HIGH"}
    }
  }'

# Request 2: Resend the original request with top-level continuationToken
# from Request 1 (candidates[0].continuationToken)
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-hydrogen:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{"text": "Write a complete formal proof of the prime number theorem."}]
    }],
    "continuationToken": "CONTINUATION_TOKEN",
    "generationConfig": {
      "maxOutputTokens": 131072,
      "thinkingConfig": {"thinkingLevel": "HIGH"}
    }
  }'
```

## 強制 API 規則與行為慣例

> [!IMPORTANT]
> **重要：** 設定 `thinking_budget` 或 `thinking_level="MINIMAL"` 會傳回 HTTP `400` 錯誤。`gemini-4-hydrogen` 上 `thinking_level` 的有效值為 `LOW`、`MEDIUM`、`HIGH`（預設值）與 `XHIGH`（或在 Interactions API 上使用小寫的 `"low"`、`"medium"`、`"high"` 與 `"xhigh"`）。

Hydrogen 針對思考等級、token 上限、快取、生成參數與多輪工具執行，強制採用下列各節的慣例。

### 思考等級

Hydrogen 支援四種 `thinking_level` 值（`thinking_budget` 與 `MINIMAL` 會傳回 HTTP `400` 驗證錯誤）。下表列出各思考等級及其建議的工作負載：

| 思考等級 | 建議的工作負載 |
|---|---|
| `XHIGH` | 深度推理、數學證明、科學分析，以及最複雜的多檔案軟體工程任務。 |
| `HIGH`（`gemini-4-hydrogen` 的預設值） | 多步驟代理式工具迴圈、程式碼生成、架構重構與複雜的多型態分析。 |
| `MEDIUM` | 一般程式設計、工具使用、文件問答與影片理解，並兼顧延遲。 |
| `LOW` | 高吞吐量分類、路由、摘要與結構化中繼資料擷取。 |

### Token 上限、快取與計費

Hydrogen 套用下列 token、快取、媒體與計費規則：

- **統一的輸入與輸出 token 上限及單一請求輸出上限**：token 預算與每請求上限的運作方式如下：
  - 模型的整體 token 上限為 `1,048,576` 個 token，輸入與輸出 token 都計入其中（輸出包括思考、函式呼叫與最終回應）。`max_output_tokens` 控制生成的輸出 token 上限（最高為 `1,048,576` 扣除您的輸入 token）；將 `max_output_tokens` 設為大於 `1,048,576` 會傳回 HTTP `400` 錯誤。
  - 為避免非預期的長補全結果，串流與非串流請求的預設輸出預算與單一區段前景上限（思考、函式呼叫與模型回應）皆為 65,536 個 token。
  - 在 `HIGH`（預設值）與 `XHIGH` 產生的推理 token 會計入 `max_output_tokens`，且當您跨輪次保留思考簽章時，會在多輪上下文中累積。請將 `max_output_tokens` 設得夠高，以同時容納思考與最終輸出；在多輪程式設計框架中避免過低的上下文壓縮門檻，或在對延遲敏感的工具輪次上設定 `thinking_level="MEDIUM"`。
- **長解碼**：單一區段的前景回應最多生成 65,536 個輸出 token（串流或非串流）。如要在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent`（`v1beta1`）上將單輪輸出延伸至最長 1,048,576 個 token（扣除輸入 token），請參閱 [長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes)。
- **上下文快取**：不支援明確的上下文快取。隱含快取（預設啟用持久性快取）會自動套用於 4,096 個 token 以上的共用提示詞前綴，因此請將靜態內容放在提示詞開頭。
- **Office 與 OpenDocument 輸入**：在 `GenerateContent` 上使用 `inlineData` 或 `fileData`（包括位於 `FunctionResponse` 部分之內）、在 Interactions API 上使用 `document` 輸入（包括工具結果），以行內方式或 Cloud Storage URI（`gs://`）傳入 Word（`application/vnd.openxmlformats-officedocument.wordprocessingml.document`、`application/vnd.openxmlformats-officedocument.wordprocessingml.template`、`application/msword`、`application/vnd.oasis.opendocument.text`）、PowerPoint（`application/vnd.openxmlformats-officedocument.presentationml.presentation`、`application/vnd.ms-powerpoint`、`application/vnd.oasis.opendocument.presentation`），以及 Excel 或 OpenDocument 試算表（`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`、`application/vnd.ms-excel`、`application/vnd.oasis.opendocument.spreadsheet`）檔案。
- **代理式影片**：上傳的影片預設為 `media_processing="static"`。將 `media_processing` 設為 `"agentic"` 即可啟用 [代理式影片處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing)。
- **Token 計數與計費**：模型處理的每個 token 都會計數並計費，包括思考 token，以及使用接地時的內部工具系統指令與函式宣告。使用 Google Search 接地同樣依每次查詢計費。

### 參數、函式呼叫與聊天驗證

Hydrogen 針對生成參數、工具呼叫、思考簽章與聊天記錄強制採用下列規則：

- **被忽略的取樣參數（`temperature`、`top_k`、`top_p`）**：後端會忽略自訂值。請以 `thinking_level` 控制推理深度，並以 `response_schema` 控制輸出格式。
- **不支援的參數（`frequency_penalty`、`presence_penalty`，以及大於 `1` 的 `candidate_count`）**：傳入 `frequency_penalty`、`presence_penalty`，或大於 `1` 的 `candidate_count`（`candidateCount` 固定為 `1`）會傳回 HTTP `400` 錯誤。請將這些參數從您的請求中移除。
- **函式呼叫與思考簽章**：工具宣告、平行工具呼叫與多輪 `thought_signature` 重播遵循下列規則：

  - **輪次對稱性**：每個 `FunctionResponse` 都必須與前一個 `FunctionCall` 的 `id`、`name` 與順序相符。
  - **多型態 `FunctionResponse` 部分**：將 Office 文件、試算表、簡報、PDF、圖片、音訊與影片放在 [多型態 `FunctionResponse` 部分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr)之內（或 Interactions API 上的工具結果），不要將它們附加為獨立的使用者輪次部分。
  - **平行函式呼叫的 `thought_signature` 位置**：當模型在單一 `model` 輪次中發出多個平行的 `functionCall` 部分時，只有第一個 `functionCall` 部分含有 `thought_signature`。在目前使用者輪次中省略第一個 `functionCall` 部分的 `thought_signature`、將其複製到後續平行的 `functionCall` 部分上，或交錯 `functionCall` 與 `functionResponse` 輪次，都會傳回 HTTP `400` 錯誤；請將所有平行的 `functionCall` 部分放在單一 `model` 輪次中，其後接著單一 `user` 輪次中的所有對應 `functionResponse` 部分。詳情請參閱 [思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)。
  - **跨輪次 `thought_signature` 保留**：在多輪聊天記錄的所有先前輪次中，將每個 `thought_signature` 放回其原始 `Part` 內傳回（包括 `functionCall` 與最終 `text` 部分），不只限於目前使用者輪次。雖然 HTTP `400` 簽章驗證僅適用於目前使用者輪次內的 `functionCall` 步驟，但從較早輪次中剝除 `thought_signature` 值，或代入 `skip_thought_signature_validator` 等繞過值，會移除推理上下文、降低輸出品質，並可能造成 `MALFORMED_FUNCTION_CALL` 完成原因。
  - **工具前格式**：以 `\n\n` 分隔行內指令，並避免在工具呼叫之前出現非結構化文字。如要在工具呼叫之前記錄中間狀態，請使用專門的函式宣告：

    ```json
    {
      "name": "update",
      "description": "Update working notes before tool execution",
      "parameters": {
        "type": "OBJECT",
        "properties": {
          "previous_step": {"type": "STRING"},
          "plan": {"type": "STRING"},
          "next_step": {"type": "STRING"}
        },
        "required": ["previous_step", "plan", "next_step"]
      }
    }
    ```
- **聊天序列驗證**：多輪聊天酬載強制採用下列限制：

  - 記錄酬載不能以 `model` 角色輪次結尾。
  - 不支援預填的模型輪次。

## 長解碼

長解碼會在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent`（`v1beta1`）上，將最長達 1,048,576 個 token（扣除您的輸入 token）的生成拆分到多個區段。在 Interactions API 上，每個前景區段（`stream=true` 或 `stream=false`）最多生成 65,536 個輸出 token，並傳回 `status="requires_continuation"` 與加密的 `continuation_token`；您也可以設定 `background=true`（`store=true`），讓伺服器非同步執行接續迴圈，並將合併後的輸出儲存在單一 `Interaction` 中。在 `GenerateContent` 上，每個串流或非串流區段最多生成 65,536 個輸出 token，之後發出帶有 `continuation_token` 的 `finish_reason=CONTINUATION`，持續接續直到 `finish_reason=STOP`。在 Agent Studio 中，將輸出 token 上限設為大於 65,536、最高 1,048,576，即可自動處理接續 token。可執行的程式碼範例請參閱 [長解碼快速入門範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes-quickstart)。

### 何時使用長解碼

大多數請求都能在每區段 65,536 個 token 的輸出上限內完成。只有在單一回應需要超過該上限的輸出時，才使用長解碼。長解碼讓模型有更多推理空間；它不會讓答案變得更長（請以 `thinking_level` 控制推理深度）。

| 工作負載 | 是否使用長解碼？ | 原因 |
|---|---|---|
| 困難的數學、科學、研究與形式化證明 | 是 | 模型可以花費超過 65,536 個 token 來探索並檢查其推理。 |
| 最困難的程式設計與代理程式任務 | 是 | 有些任務在單一回應中需要超過 65,536 個 token 的思考與程式碼。大多數程式設計與代理程式任務都能在 65,536 個 token 內完成。 |
| 會在輸出上限處停止的評估框架 | 是 | 當模型把整個 65,536 個 token 的區段都花在思考上時，長解碼可避免答案被截斷。 |
| 聊天、問答、摘要、分類與擷取 | 否 | 這些任務都能在遠低於 65,536 個 token 的範圍內完成。 |
| 固定長度的請求，例如「寫一本 700,000 字的書」 | 否 | 模型不會遵循長度目標。 |
| 在許多短輪次中呼叫工具的代理程式 | 否 | 每個輪次都很短。每輪的大量輸出會迅速填滿統一的 1,048,576 個 token 輸入與輸出上限。 |
| 接近 1,048,576 個 token 輸入上限的提示詞 | 否 | 輸出只能使用 1,048,576 個 token 扣除您的輸入後的額度。 |
| 對延遲敏感的請求 | 否 | 長解碼可能需要執行數分鐘。 |

### 選擇接續選項

請依據您的 API 介面、儲存方式與執行階段環境，選取接續模式。下表所有選項在 `gemini-4-hydrogen` 上都能達到相同的 1,048,576 個 token 上限（扣除輸入 token）。

| 接續選項 | API 介面 | 誰啟動每個區段 | 每區段 token 數 | 每請求時間上限 | 伺服器儲存 | 最適合 |
|---|---|---|---|---|---|---|
| **Google Gen AI SDK 自動接續（建議）** | Interactions API（`v1beta1`） | Google Gen AI SDK：Python（`google-genai >= 2.34.0`）、JavaScript/TypeScript（`@google/genai >= 2.32.0`）、Go（`>= 1.77.0`）與 Java（`>= 1.80.0`） | 最高 65,536（`stream=true` 或 `stream=false`） | 每區段 20 分鐘 | 預設為 7 天伺服器儲存（`store=true`），或不儲存（`store=false`） | 大多數有狀態或無狀態的 Interactions API 應用程式 |
| **背景伺服器管理迴圈（`background=true`）** | Interactions API（`v1beta1`） | Agent Platform 伺服器迴圈；您的程式碼輪詢 `get` | 由伺服器管理，最高達 `max_output_tokens` | 非同步（不需要開啟用戶端串流） | 7 天伺服器儲存（必須 `store=true`） | 非同步工作、.NET/Kotlin 呼叫端，以及單筆記錄保存 |
| **自訂前景已儲存迴圈（`store=true`）** | Interactions API（`v1beta1`） | 您的程式碼（`previous_interaction_id` + `continuation_token`，不含 `input`） | 最高 65,536（`stream=true` 或 `stream=false`；檢查點自 65,536 起、其後每 5,000 個 token 一個） | 每區段 20 分鐘 | 7 天伺服器儲存（`store=true`） | REST 呼叫端與自訂檢查點復原 |
| **自訂前景無狀態迴圈（`store=false`）** | Interactions API（`v1beta1`） | 您的程式碼（原始 `input` + `continuation_token`，不含 `previous_interaction_id`） | 最高 65,536（`stream=true` 或 `stream=false`；檢查點自 65,536 起、其後每 5,000 個 token 一個） | 每區段 20 分鐘 | 無伺服器儲存（[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention)工作流程） | 需要無狀態執行的自訂 REST 框架 |
| **Google Gen AI SDK 自動接續（建議）** | `GenerateContent`（`v1beta1`） | Google Gen AI SDK：Python（`>= 2.30.1`）、JavaScript/TypeScript（`>= 2.29.1`）、Go（`>= 1.74.0`）、Java（`>= 1.77.0`）、.NET（`>= 1.26.0`）與 Kotlin（`>= 1.6.0`） | 最高 65,536（`generate_content_stream` 或 `generate_content`） | 每區段 20 分鐘 | 無伺服器儲存（[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention)工作流程） | 現有的 `GenerateContent` 應用程式 |
| **自訂接續迴圈** | `GenerateContent`（`v1beta1`） | 您的程式碼（原始 `contents` + `continuation_token`） | 最高 65,536（`streamGenerateContent` 或 `generateContent`；檢查點自 65,536 起、其後每 5,000 個 token 一個） | 每區段 20 分鐘 | 無伺服器儲存（[零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention)工作流程） | 直接使用 REST `GenerateContent` 的呼叫端與評估框架 |

### API 版本與 SDK 需求

長解碼需要下列 API 版本與最低 SDK 版本：

- **`v1beta1` API 需求（已知問題）**：在 Agent Platform 上，Interactions API 與 `GenerateContent`（`generateContent` 與 `streamGenerateContent`）的長解碼（`continuation_token`）僅支援 `v1beta1` API（不支援 `v1`）。Google Gen AI SDK 預設使用 `v1beta1`，除非在 `http_options` 中指定 `api_version='v1'`（或在 `interactions.create` 上指定 `api_version="v1"`）；若直接呼叫 REST，請使用 `/v1beta1/` 端點路徑。
- **SDK 版本與 OpenAI 相容性**：如要在 Interactions API 上使用自動接續，請升級至 Python `google-genai >= 2.34.0`、JavaScript/TypeScript `@google/genai >= 2.32.0`、Go `>= 1.77.0` 或 Java `>= 1.80.0`（Interactions API 上的 .NET 與 Kotlin 請使用 `background=true` 或自訂接續迴圈）。如要在 `GenerateContent` 上使用自動接續，請升級至 Python `>= 2.30.1`、JavaScript/TypeScript `>= 2.29.1`、Go `>= 1.74.0`、Java `>= 1.77.0`、.NET `>= 1.26.0` 或 Kotlin `>= 1.6.0`。較早的 SDK 版本與 OpenAI 相容層無法使用接續 token 取得長補全結果。

### Interactions API 接續規則

下列狀態轉換、鏈結規則與儲存行為適用於 Interactions API 上的長解碼。

#### 狀態值與輸出 token 預算

當 Interactions API 請求省略 `generation_config.max_output_tokens` 時，總輸出預算預設為 65,536 個 token（與串流和非串流請求皆適用的 65,536 個 token 單一區段前景上限相符）。如要在前景與 `background=true` 模式下進行多區段長解碼，請將 `generation_config.max_output_tokens` 設為大於 `65,536`（最高 `1,048,576` 扣除輸入 token）。伺服器會傳回下列狀態值：

- `requires_continuation`：在達到 `max_output_tokens` 之前就已達到每區段 65,536 個 token 的輸出上限；在下一個請求傳入傳回的 `continuation_token` 即可繼續解碼。
- `incomplete`：總 `max_output_tokens` 預算已耗盡；若不提高 `max_output_tokens` 就以 `continuation_token` 繼續，會傳回 HTTP `400` 錯誤（`max_output_tokens has already been exhausted`）。在下一個請求中提高 `max_output_tokens` 即可恢復解碼。
- `completed`：生成自然結束，且 `continuation_token` 已清除。

#### 鏈結、模式切換與區段儲存

Interactions API 上的接續請求強制採用下列規則：

- **已儲存接續（`store=true`，預設）**：傳入 `previous_interaction_id`（設為發出該 `continuation_token` 的區段 `id`）以及 `continuation_token`，並省略 `input`（已儲存的區段已保存該輪輸入）。務必將每個 `continuation_token` 與發出它的區段的 `previous_interaction_id` 配對；在已 `completed` 的互動上傳入 `continuation_token` 會傳回 HTTP `400` 錯誤。
- **無狀態接續（`store=false`）**：省略 `previous_interaction_id`，並在每個區段連同 `continuation_token` 重新傳送原始 `input`。
- **在區段之間切換 `store` 模式**：您可以省略 `previous_interaction_id` 並連同 `continuation_token` 重新傳送原始 `input`，在解碼中途從已儲存（`store=true`）切換為無狀態（`store=false`）。從無狀態（`store=false`）切換為已儲存（`store=true`）則不受支援，因為不存在可供 `previous_interaction_id` 使用的已儲存父互動。
- **前景與 `background=true` 模式切換與分支**：已儲存接續（`store=true`）可以在區段之間切換前景（`background=false`）與背景（`background=true`）執行，包括以背景或前景模式，從已取消的 `background=true` 互動的檢查點 `continuation_token`（自 65,536 個輸出 token 起、其後每 5,000 個 token 保存一次）恢復執行。重複使用相同的 `previous_interaction_id` 與 `continuation_token` 會建立各自獨立的分支接續。
- **輪次邊界強制規則**：若從狀態為 `requires_continuation` 或 `incomplete` 的區段啟動新的使用者輪次（`previous_interaction_id` 搭配新的 `input` 且不含 `continuation_token`），會傳回 HTTP `400` 錯誤。請先將解碼接續至 `completed`，或從最近一個 `completed` 的互動分支您的下一輪。最終區段達到 `completed` 後，將該最終區段的 `id` 作為 `previous_interaction_id` 傳入，即可重建先前所有區段的完整對話記錄。
- **區段之間的參數一致性**：在接續區段上變更 `model`、`system_instruction` 或函式宣告（`tools`）會傳回 HTTP `400` 錯誤。`thinking_level` 與內建工具也應在區段之間保持不變（請參閱 [已知問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#known-issues)）。
- **單一區段的 `get`、`list` 與 `delete` 行為**：在前景模式（`background=false`）下，每個區段都儲存為獨立的 `Interaction` 資源（`interactions.get(id)` 只傳回該區段、`interactions.list()` 分別列出每個區段、`interactions.delete(id)` 只刪除該區段；刪除一串區段時，請從最後一個區段往前以相反順序刪除）。在 Google Gen AI SDK 中使用 `automatic_continuation=True`（`stream=False`）時，`interactions.create()` 會在傳回時合併所有區段，並以依序排列的區段 ID 填入 `interaction.continuation_ids`（以 `interaction.id` 結尾）。若後續區段失敗、超過每次呼叫的數值 `timeout`，或在通過可恢復檢查點並已有進度後於串流中途斷線，SDK 會拋出 `ContinuationInterruptedError`，其中帶有 `partial_interaction`、`continuation_token`、`interaction_id` 與 `continuation_ids`，讓您可以從 `continuation_token` 恢復。

### GenerateContent 自訂迴圈規則

在自訂的 `GenerateContent` 接續迴圈中，請遵循下列規則：

- 將 `max_output_tokens` 設為大於 65,536、最高 1,048,576，並在每個接續請求中連同最新的 `continuation_token` 重新傳送原始 `contents`、`system_instruction` 與 `tools`（在 REST 中是 `GenerateContentRequest` 的頂層欄位，在 Google Gen AI SDK 中則位於 `GenerateContentConfig`）。
- 不要將部分模型輸出附加到 `contents`，也不要傳送要求模型繼續的後續提示詞。
- 只要 `finish_reason` 為 `CONTINUATION` 且存在 `continuation_token`，就持續迴圈，即使某個區段把全部 65,536 個 token 都花在思考上（`parts: [{"text": ""}]`）也一樣。若 `finish_reason` 為 `MAX_TOKENS` 且存在 `continuation_token`，請在下一個請求中提高 `max_output_tokens`。
- 只有在 `STOP` 之後，才將累積的部分合併為單一 `model` 輪次，用於多輪記錄。

### Token 計數、壓縮與隱含快取

接續區段之間的 token 計算與快取運作方式如下：

- 在 Interactions API 上，使用 `automatic_continuation=True` 的非串流 `interactions.create()` 呼叫，以及由伺服器管理的 `background=true` 互動，會在 `usage` 中加總所有區段的 token 計數（`total_input_tokens`、`total_cached_tokens`、`total_output_tokens`、`total_thought_tokens`、`total_tokens`），並在 `usage.initial_input_tokens` 中保留第一個區段的提示詞計數。在自訂前景迴圈與串流的 `interaction.completed` 事件中，每個區段的 `usage` 只報告該區段的增量，因此請跨區段加總 `usage` 欄位以得到總計費 token。
- 在 `GenerateContent` 上，Python Google Gen AI SDK（`generate_content` 與 `generate_content_stream`）會在最終的 `usage_metadata` 中累積跨區段的總計費 token，並保留 `initial_prompt_token_count`。在自訂 REST 迴圈中，請跨區段加總最終的 `prompt_token_count`、`cached_content_token_count`、`candidates_token_count` 與 `thoughts_token_count`。
- 由於每個前景接續區段都會將對話與先前生成的 token 重新預填為輸入，`usage.total_input_tokens`（Interactions API 上）與 `prompt_token_count`（`GenerateContent` 上）會隨區段增加。不要以累積輸入計數作為代理程式框架中觸發上下文壓縮的依據；請改為檢查 `usage.initial_input_tokens`（或 `GenerateContent` 上的 `initial_prompt_token_count`），並只在該輪結束後（`status="completed"` 或沒有 `continuation_token`）才進行壓縮。
- 每個接續區段都會重新預填提示詞加上先前解碼的 token，當區段背靠背執行時，會自動符合 [隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 的資格（最低 4,096 個 token，預設啟用持久性快取）。已完成的區段會在每個區段結束時計費，即使後續區段失敗或被取消也一樣。

## 從 3.8 Flash 遷移至 Hydrogen

下列行為與 `gemini-3.8-flash` 及更早的 Gemini 3 Flash 模型不同：

- Hydrogen 在輸入與輸出之間採用統一的 1,048,576 個 token 上限（輸出包括思考、函式呼叫與最終回應），而非各自獨立的輸入與輸出上限。單一區段的前景輸出上限為 65,536 個 token（串流或非串流），並可在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 或 `GenerateContent` 上使用 [長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes) 延伸至最長 1,048,576 個 token（在 Google Gen AI SDK 中自動處理、在 Interactions API 上使用 `background=true`，或在自訂迴圈中使用 `continuation_token`）。
- 預設的 `thinking_level` 為 `HIGH`（自 `gemini-3.8-flash` 的 `MEDIUM` 變更），並支援用於深度推理任務的 `XHIGH`（在多輪程式設計框架中，請為 `HIGH` 與 `XHIGH` 的推理軌跡預留上下文壓縮空間，或在對延遲敏感的輪次上設定 `MEDIUM`）。`thinking_budget` 與 `thinking_level="MINIMAL"` 會傳回 HTTP `400` 錯誤。
- 不支援明確的上下文快取（`cached_content`）。隱含快取會自動套用，最低門檻為 4,096 個 token（自 `gemini-3.8-flash` 的 6,144 個 token 降低），並預設啟用持久性快取。
- Microsoft Office（`.docx`、`.dotx`、`.doc`、`.pptx`、`.ppt`、`.xlsx`、`.xls`）與 OpenDocument（`.odt`、`.odp`、`.ods`）檔案可行的內傳入或以 Cloud Storage URI（`gs://`）傳入，包括位於 [多型態 `FunctionResponse` 部分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr)之內。
- 平行函式呼叫輪次強制採用嚴格的 `thought_signature` 位置（平行輪次中只有第一個 `functionCall` 部分帶有 `thought_signature`；在目前輪次中省略它，或將其複製到後續同層的 `functionCall` 部分上，都會傳回 HTTP `400` 錯誤）。同時也要跨所有先前輪次保留 `thought_signature` 部分（包括 `functionCall` 與最終 `text` 部分），以維持推理品質並避免 `MALFORMED_FUNCTION_CALL` 完成原因。
- 模型處理的每個 token 都會計費，包括使用接地時的內部工具系統指令與函式宣告。

並排比較請參閱 [從 Gemini 3 模型遷移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt#migrate)。

```diff
 client = genai.Client(
     enterprise=True,
     project="PROJECT_ID",
     location="global", # Supports "global", "us", and "eu"
 )

 response = client.models.generate_content(
-    model="gemini-3.8-flash",
+    model="gemini-4-hydrogen",
     contents=prompt,
     config=types.GenerateContentConfig(
-        temperature=0.0,
-        cached_content="projects/.../cachedContents/...", # Explicit caching unsupported
         thinking_config=types.ThinkingConfig(
-            thinking_budget=16384, # Returns HTTP 400 instead of mapping silently
-            thinking_level="MINIMAL", # MINIMAL unsupported on Gemini 4 Hydrogen
+            thinking_level="HIGH", # Valid: "LOW", "MEDIUM", "HIGH" (default), "XHIGH"
         ),
     ),
 )
```

如要從 `gemini-3.8-flash` 或更早的 Gemini 3 Flash 模型遷移，請執行下列步驟：

1. **更新模型 ID** 為 `gemini-4-hydrogen`。
2. **升級至最新版 Google Gen AI SDK，並因應統一的輸入與輸出 token 上限**：如需 Interactions API 自動接續，請升級至 `google-genai >= 2.34.0`（Python）、`@google/genai >= 2.32.0`（JavaScript/TypeScript）、Go `>= 1.77.0` 或 Java `>= 1.80.0`（或在 `GenerateContent` 上使用 `>= 2.30.1` Python / `>= 2.29.1` JavaScript）。輸入與輸出 token（包括思考與函式呼叫）共用統一的 1,048,576 個 token 上限。對於在 Interactions API 或 `GenerateContent` 上超過 65,536 個 token 的輸出（最高 1,048,576 個 token），請將 `max_output_tokens` 設為大於 65,536，讓 Google Gen AI SDK 自動跨區段接續（或使用 `background=true` 或自訂 `continuation_token` 迴圈）。
3. **更新 `thinking_level` 設定**：將 `thinking_budget` 與 `MINIMAL` 取代為 `thinking_level`，設為 `LOW`、`MEDIUM`、`HIGH`（`gemini-4-hydrogen` 的預設值）或 `XHIGH`（在 Interactions API 上使用小寫的 `"low"`、`"medium"`、`"high"` 或 `"xhigh"`）。如果您的工作負載原本仰賴 `gemini-3.8-flash` 以 `MEDIUM` 為預設值，請明確設定 `thinking_level="MEDIUM"`，以維持相當的推理延遲。
4. **移除明確快取**，並將靜態提示詞內容（4,096 個 token 以上）前置，以利自動隱含快取。
5. **驗證多輪與平行 `thought_signature` 的保留**：跨所有先前輪次保留 `thought_signature`（包括 `functionCall` 與最終 `text` 部分），不要在輪次之間剝除簽章，並讓 `thought_signature` 只出現在平行工具呼叫輪次的第一個 `functionCall` 部分上。
6. **移除無效或不支援的參數**：依下列方式移除被忽略與被拒絕的生成欄位：
   - 移除會被忽略的 `temperature`、`top_p` 與 `top_k`。
   - 移除 `frequency_penalty`、`presence_penalty`，以及任何大於 `1` 的 `candidate_count` 值。
   - 從對話記錄中移除任何預填的模型輪次。

## 開發人員摘要檢查清單

請使用下列檢查清單驗證您的 Hydrogen 整合：目標模型 ID：`gemini-4-hydrogen`，並升級至最新版 Google Gen AI SDK（如需 Interactions API 自動接續，Python `google-genai >= 2.34.0`、JS/TS `@google/genai >= 2.32.0`、Go `>= 1.77.0`、Java `>= 1.80.0`；`GenerateContent` 則為 .NET `>= 1.26.0` 與 Kotlin `>= 1.6.0`）位置：`global`、`us` 或 `eu` 請為統一的 1,048,576 個 token 輸入與輸出上限，以及 65,536 個 token 的單一區段輸出上限（串流或非串流）做好預算規劃，為 `HIGH` 與 `XHIGH` 推理 token 預留壓縮空間，或在 Interactions API 或 `GenerateContent` 上將 `max_output_tokens` 設為最高 1,048,576 以進行長解碼。使用 `thinking_level`（`gemini-4-hydrogen` 預設為 `HIGH`；在 `GenerateContent` 上的有效值為 `LOW`、`MEDIUM`、`HIGH`、`XHIGH`，在 Interactions API 上為 `low`、`medium`、`high`、`xhigh`）。移除 `thinking_budget` 與 `MINIMAL`。跨所有先前輪次保留 `thought_signature`（包括 `functionCall` 與最終 `text` 部分），並讓它只出現在平行工具呼叫的第一個 `functionCall` 部分上。移除 `frequency_penalty`、`presence_penalty`、`candidate_count`（大於 `1` 的值）、`temperature`、`top_p` 與 `top_k`。從多輪聊天請求記錄中移除任何預填的模型輪次。移除明確快取呼叫，並將靜態提示詞內容（4,096 個 token 以上）放在最前面，以利隱含快取。

## 已知問題

下列已知問題適用於 Hydrogen 長解碼：

- **長解碼需要 `v1beta1`**：在 Agent Platform 上，Interactions API 與 `GenerateContent` API（`generateContent` 與 `streamGenerateContent`）的長解碼（`continuation_token`）僅支援 `v1beta1` API（不支援 `v1`）。Google Gen AI SDK 預設使用 `v1beta1`，除非在 `http_options` 中設定 `api_version='v1'`（或在 `interactions.create` 上設定 `api_version="v1"`）；若直接呼叫 REST，請使用 `/v1beta1/` 端點路徑。
- **Interactions API 接續區段之間的參數變更**：在接續區段之間變更 `model`、`system_instruction` 或函式宣告會傳回 HTTP `400` 錯誤，而在解碼中途變更 `generation_config.thinking_level` 或內建工具（`google_search`、`code_execution`、`url_context`）則不會被伺服器驗證拒絕。請在接續迴圈的所有區段中保持 `thinking_level` 與內建工具不變。

## 後續步驟

- [Gemini 4 Hydrogen 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [開始使用 Gemini 4](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt)
- [入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_4_hydrogen.ipynb)
- [思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)
