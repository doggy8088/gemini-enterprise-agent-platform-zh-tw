---
title: "建立 A2A 代理程式"
original_title: "Create an A2A agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent"
lastmod: "2026-11-20T00:24:58+00:00"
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

Agent Runtime 讓您使用
Agent2Agent (A2A) 通訊協定開發及部署代理程式。A2A 是一項開放標準，旨在讓 AI 代理程式之間能無縫
溝通與協作。

本文件說明如何在本地開發及測試 A2A 代理程式，包括
定義 `AgentCard` 與 `AgentExecutor` 等元件。

如需管理已部署代理程式的更多資訊，請參閱
[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

> [!NOTE]
> 如要查看在 Gemini Enterprise Agent Platform 上於 Agent Runtime 使用 A2A 的入門範例，
> 請在下列任一環境中執行「Get started with A2A on Agent Runtime」筆記本
> 環境：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_a2a_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb)

核心工作流程包含下列步驟：

1. [定義關鍵元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt#define_agent_components)
2. [建立本地代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt#create_a_local_agent)
3. [測試本地代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt#test_the_local_agent)

## 定義代理程式元件

要建立 A2A 代理程式，您需要定義下列元件：一個
`AgentCard`、一個 `AgentExecutor`，以及一個 ADK `LlmAgent`。

- `AgentCard` 包含一份中繼資料文件，描述您的代理程式的能力。`AgentCard` 就像一張名片，其他代理程式可以用它來探索您的代理程式能做什麼。如需更多詳細資訊，請參閱 [Agent Card
  規格](https://a2a-protocol.org/dev/specification/agent-card/)。
- `AgentExecutor` 包含代理程式的核心邏輯，並定義它如何處理工作。這是您實作代理程式行為的地方。您可以在 [A2A 通訊協定
  規格](https://a2a-protocol.org/dev/specification/) 中閱讀更多相關資訊。
- 選用：`LlmAgent` 定義 ADK 代理程式，包括其系統指令、生成模型與工具。

### 定義 `AgentCard`

下列程式碼範例為一個匯率
代理程式定義 `AgentCard`：

```python
from a2a.types import AgentCard, AgentSkill
from vertexai.agent_engines.templates.a2a import create_agent_card

# Define the skill for the CurrencyAgent
currency_skill = AgentSkill(
    id='get_exchange_rate',
    name='Get Currency Exchange Rate',
    description='Retrieves the exchange rate between two currencies on a specified date.',
    tags=['Finance', 'Currency', 'Exchange Rate'],
    examples=[
        'What is the exchange rate from USD to EUR?',
        'How many Japanese Yen is 1 US dollar worth today?',
    ],
)

# Create the agent card using the utility function
agent_card = create_agent_card(
    agent_name='Currency Exchange Agent',
    description='An agent that can provide currency exchange rates',
    skills=[currency_skill]
)
```

### 定義 `AgentExecutor`

下列程式碼範例定義一個自訂 `AgentExecutor`，以
匯率回應。它接收一個 `CurrencyAgent` 執行個體，並初始化
ADK `Runner` 以執行請求。

> [!NOTE]
> **注意：** 對於 ADK 代理程式，您也可以使用內建的 `A2aAgentExecutor`（`from google.adk.a2a.executor.a2a_agent_executor import A2aAgentExecutor`）。如果您的代理程式使用長時間執行的工具中斷，例如搭配 [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2.md.txt) 與 [Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-a2a-agent.md.txt#configure-auth-manager) 的三方 OAuth (3LO)，您必須使用 `A2aAgentExecutor`，因為 `A2aAgentExecutor` 會自動將 `adk_request_credential` 事件轉換為 `TASK_STATE_AUTH_REQUIRED` A2A 工作狀態。

```python
import requests
from a2a.server.agent_execution.agent_executor import AgentExecutor
from a2a.server.agent_execution.context import RequestContext
from a2a.server.events.event_queue import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a import types as a2a_types
from a2a.types import Part

from google.adk import Runner
from google.adk.agents import LlmAgent
from google.adk.artifacts.in_memory_artifact_service import InMemoryArtifactService
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types as genai_types

class CurrencyAgentExecutorWithRunner(AgentExecutor):
    """Executor that takes an LlmAgent instance and initializes the ADK Runner internally."""

    def __init__(self, agent: LlmAgent):
        self.agent = agent
        self.runner = None

    def _init_adk(self):
        if not self.runner:
            self.runner = Runner(
                app_name=self.agent.name,
                agent=self.agent,
                artifact_service=InMemoryArtifactService(),
                session_service=InMemorySessionService(),
                memory_service=InMemoryMemoryService(),
            )

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        task_id = context.task_id
        updater = TaskUpdater(
            event_queue=event_queue,
            task_id=task_id or "",
            context_id=context.context_id or "",
        )
        await updater.cancel()

    async def execute(
        self,
        context: RequestContext,
        event_queue: EventQueue,
    ) -> None:
        self._init_adk() # Initialize on first execute call

        if not context.message:
            return

        user_id = context.message.metadata.get('user_id') if context.message and context.message.metadata else 'a2a_user'

        updater = TaskUpdater(event_queue, context.task_id, context.context_id)
        
        task = a2a_types.Task(
            id=context.task_id,
            context_id=context.context_id,
            status=a2a_types.TaskStatus(state=a2a_types.TaskState.TASK_STATE_SUBMITTED),
            history=[context.message] if context.message else [],
        )
        await event_queue.enqueue_event(task)

        await updater.start_work()

        query = context.get_user_input()
        content = genai_types.Content(role='user', parts=[genai_types.Part.from_text(text=query)])

        try:
            session = await self.runner.session_service.get_session(
                app_name=self.runner.app_name,
                user_id=user_id,
                session_id=context.context_id,
            ) or await self.runner.session_service.create_session(
                app_name=self.runner.app_name,
                user_id=user_id,
                session_id=context.context_id,
            )

            final_event = None
            async for event in self.runner.run_async(
                session_id=session.id,
                user_id=user_id,
                new_message=content
            ):
                if event.is_final_response():
                    final_event = event

            if final_event and final_event.content and final_event.content.parts:
                response_text = "".join(
                    part.text for part in final_event.content.parts if hasattr(part, 'text') and part.text
                )
                if response_text:
                    await updater.add_artifact(
                        [Part(text=response_text)],
                        name='result',
                        last_chunk=True,
                    )
                    await updater.complete()
                    return

            await updater.update_status(
                a2a_types.TaskState.TASK_STATE_FAILED,
                message=updater.new_agent_message([Part(text='Failed to generate a final response with text content.')]),
            )

        except Exception as e:
            await updater.update_status(
                a2a_types.TaskState.TASK_STATE_FAILED,
                message=updater.new_agent_message([Part(text=f"An error occurred: {str(e)}")]),
            )
```

### 定義 `LlmAgent`

首先，為 `LlmAgent` 定義一個匯率工具供其使用：

```python
def get_exchange_rate(
    currency_from: str = "USD",
    currency_to: str = "EUR",
    currency_date: str = "latest",
):
    """Retrieves the exchange rate between two currencies on a specified date.
    Uses the Frankfurter API (https://api.frankfurter.app/) to obtain
    exchange rate data.
    """
    try:
        response = requests.get(
            f"https://api.frankfurter.app/{currency_date}",
            params={"from": currency_from, "to": currency_to},
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
```

接著，定義一個使用該工具的 ADK `LlmAgent`。

```python
my_llm_agent = LlmAgent(
    model='gemini-2.0-flash',
    name='currency_exchange_agent',
    description='An agent that can provide currency exchange rates.',
    instruction="""You are a helpful currency exchange assistant.
                   Use the get_exchange_rate tool to answer user questions.
                   If the tool returns an error, inform the user about the error.""",
    tools=[get_exchange_rate],
)
```

## 建立本地代理程式

定義好代理程式的元件後，請建立一個
[`A2aAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.A2aAgent.md.txt)
類別的執行個體，它使用 `AgentCard`、`AgentExecutor` 與 `LlmAgent` 來開始本地
測試。

```python
from vertexai.agent_engines.templates.a2a import A2aAgent

a2a_agent = A2aAgent(
    agent_card=agent_card, # Assuming agent_card is defined
    agent_executor_builder=lambda: CurrencyAgentExecutorWithRunner(
        agent=my_llm_agent,
    )
)
a2a_agent.set_up()
```

A2A Agent 範本可協助您建立符合 A2A 標準的服務。該服務
扮演包裝器的角色，為您抽象掉轉換層。

## 測試本地代理程式

匯率代理程式支援下列三種方法：

- `handle_authenticated_agent_card`
- `on_message_send`
- `on_get_task`

### 測試 `handle_authenticated_agent_card`

下列程式碼擷取代理程式的已驗證卡片，該卡片描述代理程式的能力。

```python
# Test the `authenticated_agent_card` endpoint.
response_get_card = await a2a_agent.handle_authenticated_agent_card(request=None, context=None)
print(response_get_card)
```

### 測試 `on_message_send`

下列程式碼模擬用戶端向代理程式傳送新訊息。
[`A2aAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.A2aAgent.md.txt)
會建立新工作並傳回該工作的 ID。

```python
from a2a.types import SendMessageRequest, Message, Part
from a2a.server.context import ServerCallContext

# 1. Define the message
message = Message(
    role="ROLE_USER",
    message_id="local-test-message-id",
    parts=[Part(text="What is the exchange rate from USD to EUR today?")]
)

# 2. Construct the request
request = SendMessageRequest(message=message)

# 3. Construct context
context = ServerCallContext()

# 4. Call the agent
send_message_response = await a2a_agent.on_message_send(request=request, context=context)

print(send_message_response)
```

### 測試 `on_get_task`

下列程式碼擷取工作的狀態與結果。輸出
顯示該工作已完成，並包含「Hello World」回應
成品。

```python
from a2a.types import GetTaskRequest

# 1. Provide the task_id from the previous step.
# In a real application, you would store and retrieve this ID.
task_id_to_get = send_message_response.id

# 2. Construct the request
request = GetTaskRequest(id=task_id_to_get)

# 3. Call the agent's handler to get the task status.
# Reusing the context constructed in the previous step
task_status_response = await a2a_agent.on_get_task(request=request, context=context)

print(f"Successfully retrieved status for Task ID: {task_id_to_get}")
print("\nFull task status response:")
print(task_status_response)
```

## 後續步驟

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


依據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

Guide

### [使用 Agent2Agent 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent.md.txt)


搭配 Agent Platform Runtime 使用 Agent2Agent 代理程式。

Guide

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

Troubleshooting

### [排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


瞭解如何解決建立自訂代理程式時的常見錯誤。

Resource

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。

Resource

### [Agent2Agent 範例存放區](https://github.com/a2aproject/a2a-samples/tree/main/samples/python/agents)


在 GitHub 上探索 Python 版的 Agent2Agent 範例。
