---
title: "使用 LangGraph 代理程式"
original_title: "Use a LangGraph agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent"
lastmod: "2026-11-20T00:25:38+00:00"
---

## 開始之前

本教學假設您已閱讀並依照下列文件中的說明操作：

- [建立 LangGraph 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt)：將 `agent` 建立為 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent) 的執行個體。
- [使用者驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)：以使用者身分驗證，以便查詢代理程式。
- [匯入並初始化 SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#sdk-import)：初始化用戶端，以便取得已部署的執行個體（如有需要）。

## 取得代理程式的執行個體

若要查詢 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent)，您需要先
[建立新的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance) 或
[取得現有的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)。

若要取得與特定資源 ID 對應的 [`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent)：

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

- [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `agent.operation_schemas()` 回傳代理程式支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#supported-operations)。
- [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動
- [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動

本節其餘內容假設您已有一個名為 `agent` 的 `AgentRuntime` 執行個體。

## 支援的操作

[`LanggraphAgent`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent) 支援下列操作：

- [`query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent#vertexai_agent_engines_LanggraphAgent_query)：同步取得查詢的回應。
- [`stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#stream-modes)：串流查詢的回應。
- [`get_state`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#human-in-the-loop-time-travel)：取得特定的檢查點。
- [`get_state_history`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#human-in-the-loop-history)：列出執行緒的檢查點。
- [`update_state`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#human-in-the-loop-branch)：建立對應不同情境的分支。

## 串流查詢的回應

若要串流回應，請使用 [`LanggraphAgent.stream_query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent#vertexai_agent_engines_LanggraphAgent_stream_query) 方法。

LangGraph 支援多種串流模式，主要的模式如下：

- `values`：此模式會在每個節點被呼叫後，串流圖形的完整狀態。
- `updates`：此模式會在每個節點被呼叫後，串流圖形狀態的更新。

若要串流回傳 `values`（對應圖形的完整狀態）：

```python
for state_values in agent.stream_query(
    input=inputs,
    stream_mode="values",
    config={"configurable": {"thread_id": "streaming-thread-values"}},
):
    print(state_values)
```

若要串流回傳 `updates`（對應圖形狀態的更新）：

```python
for state_updates in agent.stream_query(
    input=inputs,
    stream_mode="updates",
    config={"configurable": {"thread_id": "streaming-thread-updates"}},
):
    print(state_updates)
```

## 人機協作（Human in the loop）

在 LangGraph 中，人機協作常見的做法是加入中斷點，
中斷代理程式的動作序列，讓人能在稍後的時間點恢復流程。

> [!NOTE]
> **注意：** 此步驟假設您使用的代理程式已設定為[儲存檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt#store-checkpoints)。

### 審查

呼叫 `.query` 或 [`.stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#stream-modes) 時，您可以使用 `interrupt_before=` 或 `interrupt_after=` 引數設定中斷點：

```python
from langchain.load import load as langchain_load

response = agent.query(
    input=inputs,
    interrupt_before=["tools"], # after generating the function call, before invoking the function
    interrupt_after=["tools"], # after getting a function response, before moving on
    config={"configurable": {"thread_id": "human-in-the-loop-deepdive"}},
)

langchain_load(response['messages'][-1]).pretty_print()
```

輸出結果會與下列內容相似：

    ================================== Ai Message ==================================
    Tool Calls:
      get_exchange_rate (12610c50-4465-4296-b1f3-d751ec959fd5)
     Call ID: 12610c50-4465-4296-b1f3-d751ec959fd5
      Args:
        currency_from: USD
        currency_to: SEK

### 核准

若要核准產生的工具呼叫並繼續執行其餘流程，
請將 `None` 傳入輸入，並在 `config` 中指定執行緒或檢查點：

```python
from langchain.load import load as langchain_load

response = agent.query(
    input=None,  # Continue with the function call
    interrupt_before=["tools"], # after generating the function call, before invoking the function
    interrupt_after=["tools"], # after getting a function response, before moving on
    config={"configurable": {"thread_id": "human-in-the-loop-deepdive"}},
)

langchain_load(response['messages'][-1]).pretty_print()
```

輸出結果會與下列內容相似：

    ================================= Tool Message =================================
    Name: get_exchange_rate

    {"amount": 1.0, "base": "USD", "date": "2024-11-14", "rates": {"SEK": 11.0159}}

### 歷史記錄

若要列出指定執行緒的所有檢查點，請使用 [`LanggraphAgent.get_state_history`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent#vertexai_agent_engines_LanggraphAgent_get_state_history) 方法：

```python
for state_snapshot in agent.get_state_history(
    config={"configurable": {"thread_id": "human-in-the-loop-deepdive"}},
):
    if state_snapshot["metadata"]["step"] >= 0:
        print(f'step {state_snapshot["metadata"]["step"]}: {state_snapshot["config"]}')
        state_snapshot["values"]["messages"][-1].pretty_print()
        print("\n")
```

回應會與下列一連串輸出相似：

    step 3: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-ded5-67e0-8003-2d34e04507f5'}}
    ================================== Ai Message ==================================

    The exchange rate from US dollars to Swedish krona is 1 USD to 11.0159 SEK.

    step 2: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-d189-6a77-8002-5dbe79e2ce58'}}
    ================================= Tool Message =================================
    Name: get_exchange_rate

    {"amount": 1.0, "base": "USD", "date": "2024-11-14", "rates": {"SEK": 11.0159}}

    step 1: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-cc7f-6d68-8001-1f6b5e57c456'}}
    ================================== Ai Message ==================================
    Tool Calls:
      get_exchange_rate (12610c50-4465-4296-b1f3-d751ec959fd5)
     Call ID: 12610c50-4465-4296-b1f3-d751ec959fd5
      Args:
        currency_from: USD
        currency_to: SEK

    step 0: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-c2e4-6f3c-8000-477fd654cb53'}}
    ================================ Human Message =================================

    What is the exchange rate from US dollars to Swedish currency?

#### 取得某個步驟的設定

若要取得較早的檢查點，請指定 `checkpoint_id`（以及
`checkpoint_ns`）。首先，回到步驟 1，也就是產生工具呼叫的時間點：

```python
snapshot_config = {}
for state_snapshot in agent.get_state_history(
    config={"configurable": {"thread_id": "human-in-the-loop-deepdive"}},
):
    if state_snapshot["metadata"]["step"] == 1:
        snapshot_config = state_snapshot["config"]
        break

print(snapshot_config)
```

輸出結果會與下列內容相似：

    {'configurable': {'thread_id': 'human-in-the-loop-deepdive',
      'checkpoint_ns': '',
      'checkpoint_id': '1efa2e95-cc7f-6d68-8001-1f6b5e57c456'}}

### 時間旅行

若要取得檢查點，請使用 [`LanggraphAgent.get_state`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent#vertexai_agent_engines_LanggraphAgent_get_state_history) 方法：

```python
# By default, it gets the latest state [unless (checkpoint_ns, checkpoint_id) is specified]
state = agent.get_state(config={"configurable": {
    "thread_id": "human-in-the-loop-deepdive",
}})

print(f'step {state["metadata"]["step"]}: {state["config"]}')
state["values"]["messages"][-1].pretty_print()
```

依預設，它會取得最新的檢查點（依時間戳記）。輸出結果會與
下列內容相似：

    step 3: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-ded5-67e0-8003-2d34e04507f5'}}
    ================================== Ai Message ==================================

    The exchange rate from US dollars to Swedish krona is 1 USD to 11.0159 SEK.

#### 取得某個設定的檢查點

對於指定的設定（例如[某個步驟的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#get-step-configuration)中的 `snapshot_config`），
您可以取得對應的檢查點：

```python
state = agent.get_state(config=snapshot_config)
print(f'step {state["metadata"]["step"]}: {state["config"]}')
state["values"]["messages"][-1].pretty_print()
```

輸出結果會與下列內容相似：

    step 1: {'configurable': {'thread_id': 'human-in-the-loop-deepdive', 'checkpoint_ns': '', 'checkpoint_id': '1efa2e95-cc7f-6d68-8001-1f6b5e57c456'}}
    ================================== Ai Message ==================================
    Tool Calls:
      get_exchange_rate (12610c50-4465-4296-b1f3-d751ec959fd5)
     Call ID: 12610c50-4465-4296-b1f3-d751ec959fd5
      Args:
        currency_from: USD
        currency_to: SEK

### 重播

若要從指定狀態重播，請將狀態設定（即 `state["config"]`）
傳給代理程式。狀態設定是一個字典，形式如下：

    {'configurable': {'thread_id': 'human-in-the-loop-deepdive',
      'checkpoint_ns': '',
      'checkpoint_id': '1efa2e95-cc7f-6d68-8001-1f6b5e57c456'}}

若要從 `state["config"]`（產生工具呼叫的位置）重播，請在
輸入中指定 `None`：

```python
from langchain.load import load as langchain_load

for state_values in agent.stream_query(
    input=None, # resume
    stream_mode="values",
    config=state["config"],
):
    langchain_load(state_values["messages"][-1]).pretty_print()
```

結果會與下列一連串輸出相似：

    ================================== Ai Message ==================================
    Tool Calls:
      get_exchange_rate (12610c50-4465-4296-b1f3-d751ec959fd5)
     Call ID: 12610c50-4465-4296-b1f3-d751ec959fd5
      Args:
        currency_from: USD
        currency_to: SEK

    ================================= Tool Message =================================
    Name: get_exchange_rate

    {"amount": 1.0, "base": "USD", "date": "2024-11-14", "rates": {"SEK": 11.0159}}

    ================================== Ai Message ==================================

    The exchange rate from US dollars to Swedish krona is 1 USD to 11.0159 SEK.

### 分支

您可以使用
[`LanggraphAgent.update_state`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.LanggraphAgent#vertexai_agent_engines_LanggraphAgent_update_state) 方法，從先前的檢查點分出分支，嘗試不同的情境：

```python
branch_config = agent.update_state(
    config=state["config"],
    values={"messages": [last_message]}, # the update we want to make
)

print(branch_config)
```

輸出結果會與下列內容相似：

    {'configurable': {'thread_id': 'human-in-the-loop-deepdive',
      'checkpoint_ns': '',
      'checkpoint_id': '1efa2e96-0560-62ce-8002-d1bb48a337bc'}}

> [!NOTE]
> **注意：** 由於 `.update_state`，`branch_config` 的 checkpoint_id 與 `state["config"]` 不同

我們可以使用 `branch_config` 查詢代理程式，從更新後狀態的檢查點恢復：

```python
from langchain.load import load as langchain_load

for state_values in agent.stream_query(
    input=None, # resume
    stream_mode="values",
    config=branch_config,
):
    langchain_load(state_values["messages"][-1]).pretty_print()
```

結果會與下列一連串輸出相似：

    ================================== Ai Message ==================================
    Tool Calls:
      get_exchange_rate (12610c50-4465-4296-b1f3-d751ec959fd5)
     Call ID: 12610c50-4465-4296-b1f3-d751ec959fd5
      Args:
        currency_date: 2024-09-01
        currency_from: USD
        currency_to: SEK

    ================================= Tool Message =================================
    Name: get_exchange_rate

    {"amount": 1.0, "base": "USD", "date": "2024-08-30", "rates": {"SEK": 10.2241}}

    ================================== Ai Message ==================================

    The exchange rate from US dollars to Swedish krona on 2024-08-30 was 1 USD to 10.2241 SEK.

## 後續步驟

- [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)。
- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
