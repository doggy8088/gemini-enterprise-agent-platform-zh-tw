---
title: "搭配 ADK 使用 Memory Bank"
original_title: "Use With ADK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk"
lastmod: "2026-11-20T00:24:58+00:00"
---

Agent Development Kit (ADK) 透過 [`VertexAiMemoryBankService`](https://github.com/google/adk-python/blob/main/src/google/adk/memory/vertex_ai_memory_bank_service.py) 將代理程式連接至 Agent Platform Memory Bank，它是 ADK [`BaseMemoryService`](https://github.com/google/adk-python/blob/main/src/google/adk/memory/base_memory_service.py) 介面的一種實作。本文件說明如何選擇記憶回呼與擷取工具，以及如何在每個 ADK 執行階段中連接記憶服務。

若要先執行一個完整範例，請參閱[使用 ADK 的 Memory Bank 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart)。

## 事前準備

1.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，就不需要執行此步驟。

   > [!NOTE]
   >
   > **注意：** 如果 gcloud CLI 印出警告，表示您的帳戶沒有 `serviceusage.services.use` 權限，那麼某些 gcloud CLI 指令與用戶端程式庫可能無法運作。請管理員授予您 Service Usage Consumer IAM 角色（`roles/serviceusage.serviceUsageConsumer`），然後執行下列指令：
   >
   > ```bash
   > gcloud auth application-default set-quota-project PROJECT_ID
   > ```


   如果傳回驗證錯誤，且您使用外部身分提供者 (IdP)，請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2. 安裝 ADK 與 Agent Platform SDK：

   ```
   pip install --upgrade "google-adk[gcp]" "google-cloud-agentplatform>=2.0.1"
   ```
3. 在 Google Cloud 主控台或使用 Agent Platform SDK [建立 Memory Bank 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#create-update)。在 **Memory Bank** 頁面上，點按 **Link to an agent** \> **Use with ADK**，取得預先填入的設定程式碼。如果 Agent Runtime 會為您建立執行個體，請略過此步驟。

### 必要角色


若要取得建立 Memory Bank 執行個體，以及產生與擷取記憶所需的權限，

請管理員在您的專案上授予您下列 IAM 角色：

- 建立或更新 Memory Bank 執行個體：Agent Platform User (\`roles/aiplatform.user\`)
- 讀取、寫入或產生記憶：Memory Bank User (\`roles/aiplatform.memoryUser\`)


如需授予角色的更多資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

## ADK 元件如何與 Memory Bank 協作

ADK 代理程式使用下列元件讀取與寫入記憶：

| 元件 | 角色 | 必要 |
|---|---|---|
| Memory Bank 執行個體 | 儲存並整合記憶。 | 是 |
| `VertexAiMemoryBankService` | 將您的代理程式連接至 Memory Bank，作為 ADK 記憶服務。 | 是 |
| 工作階段服務 | 儲存對話歷史記錄。您可以使用任何 ADK 工作階段服務。 | 是 |
| 記憶擷取工具 | 為代理程式擷取記憶。請參閱[使用工具擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk.md.txt#memory-retrieval-tool)。 | 讀取記憶時 |
| 記憶產生回呼 | 在代理程式回應後，將對話事件傳送至 Memory Bank。請參閱[使用回呼產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk.md.txt#memory-generation-callback)。 | 寫入記憶時 |
| ADK Runner 或 `AdkApp` | 協調編排代理程式、服務、工具與回呼。 | 是 |

下圖顯示當代理程式使用 `PreloadMemoryTool` 與記憶回呼時，這些元件在每個回合如何互動：
<iframe src="https:///frame/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk_ba3a41dc910ba852379915df68045d9ba8cdb2d506c6a7be7c55b60b12d0e602.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

Memory Bank 會將每則記憶限定於執行您代理程式的使用者 ID 與應用程式名稱，形式為 `{"user_id": USER_ID, "app_name": APP_NAME}`。只有使用者 ID 與應用程式名稱相同的請求，才能擷取這些記憶。

## 使用回呼產生記憶

記憶產生回呼會將對話事件傳送至 Memory Bank。Memory Bank 會從這些事件中擷取記憶，並將其與既有記憶整合。請根據您處理事件的頻率選擇方法：

| 方法 | 傳送的事件 | 使用時機 |
|---|---|---|
| `callback_context.add_events_to_memory` | 您選取的事件子集 | 建議使用。增量處理事件，例如在每個回合後處理。 |
| `callback_context.add_session_to_memory` | 工作階段中的所有事件 | 在工作階段結束時呼叫一次，讓相同事件不會被處理超過一次。 |

下列範例在每次代理程式回應後傳送最近的事件：

```python
from google.adk.agents.callback_context import CallbackContext


async def generate_memories_callback(
    callback_context: CallbackContext,
) -> None:
    await callback_context.add_events_to_memory(
        events=callback_context.session.events[-5:]
    )
    return None
```

若要改為傳送完整的工作階段，請在工作階段結束時的回呼中呼叫 `await callback_context.add_session_to_memory()`。

根據預設，`VertexAiMemoryBankService` 使用[事件匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events)傳送事件。若要在測試或示範中等待記憶產生完成，請將 `custom_metadata={"wait_for_completion": True}` 傳入 `add_events_to_memory`。

## 使用工具擷取記憶

記憶擷取工具控制代理程式何時擷取記憶，以及記憶如何進入提示詞。請選擇下列其中一種工具：

| 工具 | 擷取記憶的時機 | 使用時機 |
|---|---|---|
| `PreloadMemoryTool` | 在每個回合開始時。記憶會在目前使用者回合之前，注入模型請求的脈絡中。 | 在每個回合建立關於使用者的基準脈絡。 |
| `LoadMemoryTool` | 當模型判斷需要記憶才能回答查詢時。 | 讓模型決定記憶何時相關。 |
| 自訂 `FunctionTool` | 當模型依工具說明呼叫您的工具時。 | 向代理程式指示何時擷取記憶。 |

下列範例建立一個使用 `PreloadMemoryTool` 與前一節回呼的代理程式：

```python
from google import adk
from google.adk.tools.preload_memory_tool import PreloadMemoryTool

agent = adk.Agent(
    model="gemini-3.5-flash",
    name="stateful_agent",
    instruction="You are a vehicle voice agent. Limit responses to 30 words.",
    tools=[PreloadMemoryTool()],
    after_agent_callback=generate_memories_callback,
)
```

若要讓模型決定何時擷取記憶，請從 `google.adk.tools.load_memory_tool` 匯入 `LoadMemoryTool`，並在 `tools` 中傳入 `LoadMemoryTool()`。

若要撰寫自訂擷取工具，請從函式工具中呼叫 `tool_context.search_memory`：

```python
from typing import Any

from google import adk
from google.adk.tools import FunctionTool, ToolContext


async def search_memories(query: str, tool_context: ToolContext) -> Any:
    """Query this tool when you need information about user preferences."""
    return await tool_context.search_memory(query)


agent = adk.Agent(
    model="gemini-3.5-flash",
    name="stateful_agent",
    instruction=(
        "You are a vehicle voice agent. Before you change a setting, call "
        "search_memories to look up the user's preferences. Limit responses "
        "to 30 words."
    ),
    tools=[FunctionTool(func=search_memories)],
    after_agent_callback=generate_memories_callback,
)
```

## 將記憶服務連接至您的執行階段

您如何連接 `VertexAiMemoryBankService`，取決於您的代理程式[執行](https://google.github.io/adk-docs/runtime/)的位置。請選取您的執行階段：

### 本機 runner

當您使用 `adk.Runner` 執行代理程式時，請建立記憶服務並將其傳入 runner：

```python
import asyncio
import os

from google import adk
from google.adk.memory import VertexAiMemoryBankService
from google.adk.sessions import InMemorySessionService
from google.genai import types

os.environ["GOOGLE_GENAI_USE_ENTERPRISE"] = "TRUE"
os.environ["GOOGLE_CLOUD_PROJECT"] = "PROJECT_ID"
os.environ["GOOGLE_CLOUD_LOCATION"] = "LOCATION"

memory_service = VertexAiMemoryBankService(
    project="PROJECT_ID",
    location="LOCATION",
    agent_engine_id="MEMORY_BANK_ID",
)

# You can use any ADK session service. This example keeps sessions in memory.
# To persist conversation history, use VertexAiSessionService with a
# Sessions instance instead.
session_service = InMemorySessionService()

runner = adk.Runner(
    agent=agent,
    app_name="APP_NAME",
    session_service=session_service,
    memory_service=memory_service,
)

async def main() -> None:
    session = await session_service.create_session(
        app_name="APP_NAME",
        user_id="USER_ID",
    )
    message = types.Content(
        role="user", parts=[types.Part(text="Can you fix the temperature?")]
    )
    async for event in runner.run_async(
        user_id="USER_ID",
        session_id=session.id,
        new_message=message,
    ):
        if event.is_final_response() and event.content:
            print(event.content.parts[0].text)

asyncio.run(main())
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID，例如 `my-project`。
- <var translate="no">LOCATION</var>：您的位置，例如 `global`。請參閱 Memory Bank 的[支援位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)與[全球及多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#multi-regional-global-endpoints)。
- <var translate="no">MEMORY_BANK_ID</var>：Memory Bank 執行個體 ID，例如 `projects/my-project/locations/us-central1/reasoningEngines/456` 中的 `456`。
- <var translate="no">APP_NAME</var>：ADK 應用程式名稱，例如 `my_agent`。Memory Bank 會將應用程式名稱納入記憶範圍，因此記憶會跨應用程式隔離。
- <var translate="no">USER_ID</var>：您的使用者的識別碼，例如 `user-123`。從此工作階段產生的記憶會限定於此識別碼。

### Gemini Enterprise Agent Platform 上的 Agent Runtime

當您使用 [ADK 範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)（`AdkApp`）將 ADK 代理程式部署至 Agent Runtime 時，該範本根據預設會使用 `VertexAiMemoryBankService`。您可以一步建立 Memory Bank 執行個體並部署代理程式：

```python
import asyncio

import agentplatform
from agentplatform.frameworks import AdkApp

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

adk_app = AdkApp(agent=agent)

# Create a resource with your agent deployed to Agent Runtime. The
# resource also includes an empty Memory Bank instance.
runtime_instance = client.runtimes.create(
    agent=adk_app,
    config={
        "staging_bucket": "STAGING_BUCKET",
        "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
    },
)

async def main() -> None:
    session = await runtime_instance.async_create_session(
        user_id="USER_ID"
    )
    async for event in runtime_instance.async_stream_query(
        user_id="USER_ID",
        session_id=session.get("id"),
        message="Can you fix the temperature?",
    ):
        print(event)

asyncio.run(main())
```

若要將代理程式部署至既有資源並保留該資源的既有記憶，請改為呼叫 `client.runtimes.update`：

```python
runtime_instance = client.runtimes.update(
    name="RUNTIME_NAME",
    agent=adk_app,
    config={
        "staging_bucket": "STAGING_BUCKET",
        "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
    },
)
```

當您在本機執行 `AdkApp` 時，它根據預設會使用 `InMemoryMemoryService`。若要在本機使用 Memory Bank，請覆寫記憶服務：

```python
from google.adk.memory import VertexAiMemoryBankService

def memory_bank_service_builder() -> VertexAiMemoryBankService:
    return VertexAiMemoryBankService(
        project="PROJECT_ID",
        location="LOCATION",
        agent_engine_id="MEMORY_BANK_ID",
    )

adk_app = AdkApp(
    agent=agent,
    memory_service_builder=memory_bank_service_builder,
)
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID，例如 `my-project`。
- <var translate="no">LOCATION</var>：您的 Agent Runtime 區域或多區域，例如 `us-central1`。只有獨立的 `VertexAiMemoryBankService` 執行個體支援 `global`，`client.runtimes.create` 不支援。請參閱[支援位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations)。
- <var translate="no">STAGING_BUCKET</var>：用於暫存 Agent Runtime 的 Cloud Storage 值區 URI，例如 `gs://my-staging-bucket`。
- <var translate="no">USER_ID</var>：您的使用者的識別碼，例如 `user-123`。
- <var translate="no">RUNTIME_NAME</var>：既有 Agent Runtime 的資源名稱，格式為 `projects/.../locations/.../reasoningEngines/...`。
- <var translate="no">MEMORY_BANK_ID</var>：Memory Bank 執行個體 ID，例如 `projects/my-project/locations/us-central1/reasoningEngines/456` 中的 `456`。

### Cloud Run

> [!NOTE]
> 若要查看搭配 Cloud Run 使用 Memory Bank 的範例，請在下列其中一個環境中執行「Get started with Sessions and Memory Bank for ADK agents in Cloud Run」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fcloud_run%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)

若要將代理程式部署至 Cloud Run，請依照 [ADK 文件](https://google.github.io/adk-docs/deploy/cloud-run/)操作，並將您的 Memory Bank 執行個體作為記憶服務傳入：

```bash
adk deploy cloud_run \
    ...
    --memory_service_uri=agentengine://MEMORY_BANK_ID
```

將 <var translate="no">MEMORY_BANK_ID</var> 替換為您的 Memory Bank 執行個體 ID，例如 `456`。若要測試已部署的代理程式，請參閱 [ADK Cloud Run 部署文件](https://google.github.io/adk-docs/deploy/cloud-run/)。

### Google Kubernetes Engine (GKE)

> [!NOTE]
> 若要查看搭配 Google Kubernetes Engine 使用 Memory Bank 的範例，請在下列其中一個環境中執行「Get started with Sessions and Memory Bank for ADK agents in GKE」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fgke%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)

若要將代理程式部署至 GKE，請依照 [ADK 文件](https://google.github.io/adk-docs/deploy/gke/)操作，並將您的 Memory Bank 執行個體作為記憶服務傳入：

```bash
adk deploy gke \
    ...
    --memory_service_uri=agentengine://MEMORY_BANK_ID
```

將 <var translate="no">MEMORY_BANK_ID</var> 替換為您的 Memory Bank 執行個體 ID，例如 `456`。若要測試已部署的代理程式，請參閱 ADK GKE 部署文件的[測試您的代理程式](https://google.github.io/adk-docs/deploy/gke/#testing-your-agent)一節。

### ADK Web

ADK Web 是一個本機瀏覽器介面，供您在開發期間測試與檢查代理程式。

> [!IMPORTANT]
> **重要：** ADK Web 並非為生產部署而設計。請僅將 ADK Web 用於開發與偵錯。

ADK Web 會從環境變數讀取您的專案與位置。請在包含您代理程式資料夾的目錄中，於終端機執行下列指令：

```bash
export GOOGLE_GENAI_USE_ENTERPRISE=TRUE
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=LOCATION
adk web --memory_service_uri=agentengine://MEMORY_BANK_ID
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID，例如 `my-project`。
- <var translate="no">LOCATION</var>：您的位置，例如 `global`。請參閱 Memory Bank 的[支援位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)與[全球及多區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#multi-regional-global-endpoints)。
- <var translate="no">MEMORY_BANK_ID</var>：Memory Bank 執行個體 ID，例如 `456`。

接著在瀏覽器中開啟 `http://localhost:8000`。根據預設，ADK Web 會將使用者 ID 設為 `user`。若要使用不同的使用者 ID，請加入 `userId` 查詢參數，例如 `http://localhost:8000?userId=USER_ID`。

## 搭配區域執行階段使用多區域 Memory Bank

根據預設，當您使用內建 Memory Bank 的 Runtime 時，您的代理程式與 Memory Bank 會部署在同一個區域。若要在區域部署之間維護一個中央 Memory Bank，您可以將多區域 Memory Bank（例如 `us`）與區域執行階段（例如 `us-central1`）配對。

若要使用多區域 Memory Bank，請覆寫預設的 ADK 記憶服務建構器，使其指向多區域位置與執行個體 ID：

```python
import agentplatform
from agentplatform.frameworks import AdkApp
from google.adk.memory import VertexAiMemoryBankService

# Create the Memory Bank instance in a multi-region location.
client_mb = agentplatform.Client(
    project="PROJECT_ID",
    location="us",
)
memory_bank = client_mb.memory_banks.create()
memory_bank_id = memory_bank.name.split("/")[-1]


# Point the memory service to the multi-regional instance.
def memory_bank_service_builder() -> VertexAiMemoryBankService:
    return VertexAiMemoryBankService(
        project="PROJECT_ID",
        location="us",
        agent_engine_id=memory_bank_id,
    )


adk_app = AdkApp(
    agent=agent,
    memory_service_builder=memory_bank_service_builder,
)

# Deploy the runtime to a specific region.
client_runtime = agentplatform.Client(
    project="PROJECT_ID",
    location="us-central1",
)
runtime_instance = client_runtime.runtimes.create(
    agent=adk_app,
    config={
        "staging_bucket": "STAGING_BUCKET",
        "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
    },
)
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID，例如 `my-project`。
- <var translate="no">STAGING_BUCKET</var>：用於暫存 Agent Runtime 的 Cloud Storage 值區 URI，例如 `gs://my-staging-bucket`。

若要刪除這些資源，請刪除執行階段與多區域執行個體。如果您在對話剛結束後就刪除執行個體，當記憶產生尚未完成時，請求可能會以 `FAILED_PRECONDITION` 錯誤失敗。如果發生這種情況，請等待一分鐘後再次執行刪除。

```python
client_runtime.runtimes.delete(
    name=runtime_instance.api_resource.name,
    force=True,
)
client_mb.memory_banks.delete(name=memory_bank.name, force=True)
```

## 後續步驟

快速入門

### [使用 Agent Development Kit 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)


建構一個能回想使用者偏好的 ADK 代理程式。

指南

### [產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)


瞭解如何在 Memory Bank 中產生記憶。

指南

### [設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)


瞭解如何設定 Memory Bank。
