---
title: "使用 AG2 代理程式"
original_title: "Use an AG2 agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent"
lastmod: "2026-11-20T00:25:30+00:00"
---

除了[使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)的一般說明外，
本頁說明 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent) 專屬的功能。

## 開始之前

本教學假設您已閱讀並依照下列文件中的說明操作：

- [建立 AG2 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt)：將 `agent` 建立為 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent) 的執行個體。
- [使用者驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)：以使用者身分驗證，以便查詢代理程式。
- [匯入並初始化 SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#sdk-import)：初始化用戶端，以便取得已部署的執行個體（如有需要）。

## 取得代理程式的執行個體

若要查詢 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent)，您需要先
[建立新的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance) 或
[取得現有的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)。

若要取得與特定資源 ID 對應的 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent)：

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

- `PROJECT_ID` 是 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)，您在此專案下[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)並[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式，且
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

使用 Agent Platform SDK 時，`agent` 物件對應到
[`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `agent.operation_schemas()` 回傳代理程式支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt#supported-operations)。
- [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動
- [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動

本節其餘內容假設您已有一個名為 `agent` 的 `AgentRuntime` 執行個體。

## 支援的操作

[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent) 支援下列操作：

- [`query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent#vertexai_agent_engines_AG2Agent_query)：同步取得查詢的回應。

`query` 方法支援下列引數：

- `input`：要傳送給代理程式的訊息。
- `max_turns`：允許的對話回合數上限。使用工具時，至少需要 `max_turns=2`：一個回合產生工具引數，第二個回合執行工具。

## 查詢代理程式

`query()` 方法提供與代理程式互動的簡化方式。典型的呼叫如下所示：

```python
response = agent.query(input="What is the exchange rate from US dollars to Swedish currency?", max_turns=2)
```

此方法會處理與代理程式之間的底層通訊，並以字典形式回傳代理程式的最終回應。它等同於下列寫法（完整形式）：

```python
from autogen import ConversableAgent
import dataclasses
import json

input_message: str = "What is the exchange rate from US dollars to Swedish currency?"
max_turns: int = 2

with agent._runnable._create_or_get_executor(
    tools=agent._ag2_tool_objects,            # Use the agent's existing tools
    agent_name="user",                        # Default
    agent_human_input_mode="NEVER",           # query() enforces this
) as executor:
    chat_result = executor.initiate_chat(
        agent._runnable,
        message=input_message,
        max_turns=max_turns,
        clear_history=False,                  # Default
        summary_method="last_msg"             # Default
    )

response = json.loads(
  json.dumps(dataclasses.asdict(chat_result)) # query() does this conversion
)
```

您可以將額外的關鍵字引數傳給 `query()`，在 `input` 與 `max_turns` 之外自訂代理程式的行為。

```python
response = agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?",
    max_turns=2,
    msg_to="user"  # Start the conversation with the "user" agent
)
print(response)
```

可用參數的完整清單，請參閱
[`ConversableAgent.run` 文件](https://docs.ag2.ai/latest/docs/api-reference/autogen/ConversableAgent/)。
不過請注意，`user_input` 一律會被 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AG2Agent) 範本覆寫為 `False`。

## 後續步驟

- [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)。
- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
