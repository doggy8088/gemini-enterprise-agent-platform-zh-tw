---
title: "雙向串流"
original_title: "Bidirectional Streaming"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Agent Runtime 上的雙向串流能在您的應用程式與代理程式之間建立持續的雙向通訊，超越傳統的請求與回應模式。本文說明如何開發、測試與部署雙向串流代理程式，用於音訊或視訊互動等即時使用情境。

> [!NOTE]
> 若要查看在 Agent Runtime 上使用雙向串流的範例，請在下列其中一個環境中執行「Getting Started with Live API on Agent Runtime」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_live_api_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_get_started_with_live_api_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/tutorial_get_started_with_live_api_on_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_live_api_on_agent_engine.ipynb)

## 總覽

雙向串流在您的應用程式與代理程式之間提供持續的雙向通訊通道，讓您超越回合制的請求與回應模式。雙向串流適用於代理程式需要持續處理資訊並即時回應的使用情境，例如以低延遲與音訊或視訊輸入互動。

Agent Runtime 的雙向串流支援互動式、即時的代理程式使用情境，以及多模態即時 API 的資料交換。所有框架都支援雙向串流，自訂雙向串流方法則可透過[註冊自訂方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt#register-methods)取得。您可以使用雙向串流直接與 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 互動，或在 Agent Platform 上使用 Agent Development Kit (ADK)。

部署具備雙向查詢方法的遠端代理程式，[Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt) 提供完善支援。若要部署具備雙向能力的代理程式，請在使用 SDK 或呼叫 Agent Platform API 時，將代理程式伺服器模式設為 `EXPERIMENTAL`。

## 開發代理程式

開發代理程式時，請依下列步驟實作雙向串流：

- [定義雙向串流查詢方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt#bidirectional-stream-query)

- [測試雙向串流查詢方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt#test-bidi-streaming)

- [註冊自訂方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt#register-methods)（選用）

### 定義雙向串流查詢方法

若要讓代理程式具備「bidi 能力」，您需要定義一個 `bidi_stream_query` 方法，以非同步方式將串流請求作為輸入，並輸出串流回應。以下範例範本擴充了[基本範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#basic-example)，用於串流請求與回應，且可部署至 Gemini Enterprise Agent Platform：

```python
import asyncio
from typing import Any, AsyncIterable

class BidiStreamingAgent(StreamingAgent):

    async def bidi_stream_query(
        self,
        request_queue: asyncio.Queue[Any]
    ) -> AsyncIterable[Any]:
        from langchain.load.dump import dumpd

        while True:
            request = await request_queue.get()
            # This is just an illustration, you're free to use any termination mechanism.
            if request == "END":
                break
            for chunk in self.graph.stream(request):
                yield dumpd(chunk)

agent = BidiStreamingAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

使用雙向串流 API 時，請注意下列事項：

- **`asyncio.Queue`**：您可以將任何資料類型放入此請求佇列，等待傳送至模型 API。

- **逾時上限**：雙向串流查詢的逾時上限為 10 分鐘。若您的代理程式需要更長的處理時間，請考慮將工作拆成較小的部分，並使用工作階段或記憶體來保存狀態。

- **節流內容取用**：取用雙向串流的內容時，妥善管理代理程式處理輸入資料的速率非常重要。若代理程式取用資料過慢，可能導致延遲增加或伺服器端記憶體壓力等問題。請實作相應機制，在代理程式準備好處理時主動拉取資料，並避免會阻斷內容取用的阻塞操作。

- **節流內容產生**：若遇到背壓問題（產生者產生資料的速度快於取用者處理的速度），您應降低內容產生的速率。這有助於避免緩衝區溢位，並確保串流體驗順暢。

### 測試雙向串流查詢方法

您可以呼叫 `bidi_stream_query` 方法並逐一處理結果，在本機測試雙向串流查詢：

```python
import asyncio
import pprint
import time

request_queue = asyncio.Queue()

async def generate_input():
    # This is just an illustration, you're free to use any appropriate input generator.
    request_queue.put_nowait(
        {"input": "What is the exchange rate from US dolloars to Swedish currency"}
    )
    time.sleep(5)
    request_queue.put_nowait(
        {"input": "What is the exchange rate from US dolloars to Euro currency"}
    )
    time.sleep(5)
    request_queue.put_nowait("END")

async def print_query_result():
    async for chunk in agent.bidi_stream_query(request_queue):
        pprint.pprint(chunk, depth=1)

input_task = asyncio.create_task(generate_input())
output_task = asyncio.create_task(print_query_result())

await asyncio.gather(input_task, output_task, return_exceptions=True)
```

同一個雙向查詢連線可以處理多個請求與回應。對於佇列中的每個新請求，下列範例會產生一串包含回應不同資訊的區塊：

```python
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...], 'output': 'The exchange rate from US dollars to Swedish currency is 1 USD to 10.5751 SEK. \n'}
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...], 'output': 'The exchange rate from US dollars to Euro currency is 1 USD to 0.86 EUR. \n'}
```

### 選用：註冊自訂方法

操作可以註冊為標準（以空字串 `""` 表示）、串流（`stream`）或雙向串流（`bidi_stream`）執行模式。

> [!NOTE]
> **注意：** 雙向串流目前為預覽功能，僅在 `EXPERIMENTAL` 伺服器模式下提供。

```python
from typing import AsyncIterable, Iterable

class CustomAgent(BidiStreamingAgent):

    # ... same get_state and get_state_history function definition.

    async def get_state_bidi_mode(
        self,
        request_queue: asyncio.Queue[Any]
    ) -> AsyncIterable[Any]:
        while True:
            request = await request_queue.get()
            if request == "END":
                break
            yield self.graph.get_state(request)._asdict()

    def register_operations(self):
        return {
            # The list of synchrounous operations to be registered
            "": ["query", "get_state"]
            # The list of streaming operations to be registered
            "stream": ["stream_query", "get_state_history"]
            # The list of bidi streaming operations to be registered
            "bidi_stream": ["bidi_stream_query", "get_state_bidi_mode"]
        }
```

## 部署代理程式

當您將代理程式開發為 `live_agent` 後，可以透過建立 Agent Platform 執行個體，將代理程式部署至 Agent Platform。

請注意，使用 GenAI SDK 時，所有部署設定（額外套件與自訂資源控制）都會在建立 Agent Platform 執行個體時，作為 `config` 的值來指派。

初始化 GenAI 用戶端：

```python
import agentplatform
from agentplatform import types as agentplatform_types

client = agentplatform.Client(project=PROJECT, location=LOCATION)
```

將代理程式部署至 Agent Platform。請注意，支援雙向串流的代理程式必須使用 `EXPERIMENTAL` 的 `agent_server_mode`：

```python
remote_live_agent = client.runtimes.create(
    agent=live_agent,
    config={
        "staging_bucket": STAGING_BUCKET,
        "requirements": [
            "google-cloud-agentplatform[runtimes,adk]==2.0.1",
            "cloudpickle==3.0",
            "websockets"
        ],
        "agent_server_mode": agentplatform_types.AgentServerMode.EXPERIMENTAL,
    },
)
```

如需部署期間背景執行步驟的資訊，請參閱[建立 Agent Runtime 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-engine)。

取得代理程式資源 ID：

```python
remote_live_agent.api_resource.name
```

## 使用代理程式

若您在開發代理程式時定義了 `bidi_stream_query` 操作，便可以使用適用於 Python 的 GenAI SDK，以非同步方式對代理程式進行雙向串流查詢。

您可以依代理程式可辨識的任何資料修改下列範例，並對輸入串流與輸出串流套用合適的終止邏輯：

```python
async with client.aio.live.runtimes.connect(
        runtime=remote_live_agent.api_resource.name,
        config={"class_method": "bidi_stream_query"}
        ) as connection:
    while True:
        #
        input_str = input("Enter your question: ")
        if input_str == "exit":
            break
        await connection.send({"input": input_str})

        while True:
            response = await connection.receive()
            print(response)
            if response["bidiStreamOutput"]["output"] == "end of turn":
                break
```

Agent Runtime 會將回應以一連串迭代產生的物件進行串流。例如，第一個回合中的一組兩個回應可能如下所示：

    Enter your next question: Weather in San Diego?
    {'bidiStreamOutput': {'output': "FunctionCall: {'name': 'get_current_weather', 'args': {'location': 'San Diego'}}\n"}}
    {'bidiStreamOutput': {'output': 'end of turn'}}

    Enter your next question: exit

### 使用 Agent Development Kit 代理程式

若您使用 Agent Development Kit (ADK) 開發代理程式，可以使用雙向串流與 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 互動。

下列範例建立一個對話代理程式，接收使用者的文字問題，並接收 Gemini Live API 回應的音訊資料：

```python
import numpy as np
from google.adk.agents.live_request_queue import LiveRequest
from google.adk.events import Event
from google.genai import types

def prepare_live_request(input_text: str) -> LiveRequest:
    part = types.Part.from_text(text=input_text)
    content = types.Content(parts=[part])
    return LiveRequest(content=content)

async with client.aio.live.runtimes.connect(
        runtime=remote_live_agent.api_resource.name,
        config={
            "class_method": "bidi_stream_query",
            "input": {"input_str": "hello"},
        }) as connection:
    first_req = True
    while True:
        input_text = input("Enter your question: ")
        if input_text == "exit":
            break
        if first_req:
            await connection.send({
                "user_id": USER_ID,
                "live_request": prepare_live_request(input_text).dict()
            })
            first_req = False
        else:
            await connection.send(prepare_live_request(input_text).dict())
        audio_data = []
        while True:
            async def receive():
                return await connection.receive()

            receiving = asyncio.Task(receive())
            done, _ = await asyncio.wait([receiving])
            if receiving not in done:
                receiving.cancel()
                break
            event = Event.model_validate(receiving.result()["bidiStreamOutput"])
            part = event.content and event.content.parts and event.content.parts[0]

            if part.inline_data and part.inline_data.data:
                chunk_data = part.inline_data.data
                data = np.frombuffer(chunk_data, dtype=np.int16)
                audio_data.append(data)
            else:
                print(part)
        if audio_data:
            concatenated_audio = np.concatenate(audio_data)
            display(Audio(concatenated_audio, rate=24000, autoplay=True))
```

## 後續步驟
