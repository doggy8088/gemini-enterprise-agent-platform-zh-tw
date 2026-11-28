---
title: "使用 LangChain 代理程式"
original_title: "Use a LangChain Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent"
lastmod: "2026-11-20T00:25:09+00:00"
---

## 事前準備

本教學假設您已閱讀並遵循下列文件中的說明：

- [建立 LangChain 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt)：將 `agent` 建立為 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent) 的執行個體。
- [使用者驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)：以使用者身分驗證以查詢代理程式。
- [匯入並初始化 SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#sdk-import)：初始化用戶端以取得已部署的執行個體（如有需要）。

## 取得代理程式的執行個體

若要查詢 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent)，您首先需要[建立新的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)，或[取得現有的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)。

若要取得對應特定資源 ID 的 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent)：

### Agent Platform SDK

執行下列程式碼：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

agent = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

print(agent)
```

其中

- `PROJECT_ID` 是您[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所用的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)，且
- `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。
- `RESOURCE_ID` 是已部署代理程式作為 [`reasoningEngine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)的 ID。

### Python requests 程式庫

執行下列程式碼：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

response = requests.get(
f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {get_identity_token()}",
    },
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK 時，`agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)：包含已部署代理程式的相關資訊。您也可以呼叫 `agent.operation_schemas()`，回傳 `agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#supported-operations)。
- [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)：可進行同步的服務互動
- [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)：可進行非同步的服務互動

本節其餘部分假設您已有一個名為 `agent` 的 `AgentRuntime` 執行個體。

## 支援的操作

支援下列操作：

- [`query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent#vertexai_agent_engines_LangchainAgent_query)：同步取得查詢的回應。
- [`stream_query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent#vertexai_agent_engines_LangchainAgent_stream_query)：串流查詢的回應。

`query` 與 `stream_query` 方法都支援相同類型的引數：

- [`input`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#input-messages)：要傳送給代理程式的訊息。
- [`config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#runnable-configuration)：查詢情境的設定（如適用）。

## 查詢代理程式

若要以輸入查詢代理程式，請使用 [`LangchainAgent.query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LangchainAgent#vertexai_agent_engines_LangchainAgent_query) 方法：

```python
agent.query(input="What is the exchange rate from US dollars to SEK today?")
```

等同於下列寫法（完整形式）：

```python
agent.query(input={
    "input": [ # The input is represented as a list of messages (each message as a dict)
        {
            # The role (e.g. "system", "user", "assistant", "tool")
            "role": "user",
            # The type (e.g. "text", "tool_use", "image_url", "media")
            "type": "text",
            # The rest of the message (this varies based on the type)
            "text": "What is the exchange rate from US dollars to Swedish currency?",
        },
    ]
})
```

角色用於協助模型在回應時區分不同類型的[訊息](https://python.langchain.com/docs/concepts/messages)。當輸入中省略 `role` 時，預設為 `"user"`。

| 角色 | 說明 |
|---|---|
| `system` | 用於告訴聊天模型應如何行事，並提供額外情境。並非所有聊天模型供應商都支援。 |
| `user` | 代表與模型互動的使用者輸入，通常為文字或其他互動式輸入形式。 |
| `assistant` | 代表模型的回應，可包含文字或呼叫工具的請求。 |
| `tool` | 用於在擷取外部資料或完成處理後，將工具呼叫的結果傳回模型的訊息。 |

訊息的 `type` 也會決定訊息其餘部分的解讀方式（請參閱[處理多模態內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#multimodal-content)）。

## 以多模態內容查詢代理程式

我們將使用下列代理程式（將輸入轉送給模型，不使用任何工具）來說明如何將多模態輸入傳遞給代理程式：

> [!NOTE]
> **注意：** 目前尚無已知的多模態輸出支援。

```python
agent = agentplatform.frameworks.LangchainAgent(
    model="gemini-3.5-flash",
    runnable_builder=lambda model, **kwargs: model,
)
```

多模態訊息透過指定 `type` 與對應資料的內容區塊來表示。一般而言，對於多模態內容，您會將 `type` 指定為 `"media"`，將 `file_uri` 指向 Cloud Storage URI，並以 `mime_type` 來解讀檔案。

### 圖片

```python
agent.query(input={"input": [
    {"type": "text", "text": "Describe the attached media in 5 words!"},
    {"type": "media", "mime_type": "image/jpeg", "file_uri": "gs://cloud-samples-data/generative-ai/image/cricket.jpeg"},
]})
```

### 影片

```python
agent.query(input={"input": [
    {"type": "text", "text": "Describe the attached media in 5 words!"},
    {"type": "media", "mime_type": "video/mp4", "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4"},
]})
```

### 音訊

```python
agent.query(input={"input": [
    {"type": "text", "text": "Describe the attached media in 5 words!"},
    {"type": "media", "mime_type": "audio/mp3", "file_uri": "gs://cloud-samples-data/generative-ai/audio/pixel.mp3"},
]})
```

如需 Gemini 支援的 MIME 類型清單，請造訪下列文件：

- [圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#supported-models)
- [影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#supported-models)
- [音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt#supported-models)

## 以可執行設定查詢代理程式

查詢代理程式時，您也可以為代理程式指定 `config`（遵循 [`RunnableConfig`](https://python.langchain.com/docs/concepts/runnables/#runnableconfig) 的結構描述）。兩個常見情境如下：

- 預設設定參數：
  - `run_id` / `run_name`：執行的識別碼。
  - `tags` / `metadata`：在[使用 OpenTelemetry 追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#tracing)時，作為執行的分類標記。
- 自訂設定參數（透過 `configurable`）：
  - `session_id`：執行所在的工作階段（請參閱[儲存聊天記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#chat-history)）。
  - `thread_id`：執行所在的討論串（請參閱[儲存檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt#store-checkpoints)）。

舉例來說：

```python
import uuid

run_id = uuid.uuid4()  # Generate an ID for tracking the run later.

response = agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?",
    config={  # Specify the RunnableConfig here.
        "run_id": run_id                               # Optional.
        "tags": ["config-tag"],                        # Optional.
        "metadata": {"config-key": "config-value"},    # Optional.
        "configurable": {"session_id": "SESSION_ID"}   # Optional.
    },
)

print(response)
```

## 後續步驟

- [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)。
- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
