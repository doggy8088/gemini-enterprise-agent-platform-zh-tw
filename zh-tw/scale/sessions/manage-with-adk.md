---
title: "使用 ADK 管理工作階段"
original_title: "Manage Sessions with ADK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何將 Agent Development Kit（ADK）代理程式與 Agent Platform Sessions 連結，並在本機與正式環境中使用受管理的工作階段。

> [!NOTE]
> **注意：**如果您已依照[開發 ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)中的指示操作，就不需要再依照本指南操作，因為 `AdkApp` 範本已透過 `session_service` 連結到 Agent Platform Sessions。

> [!IMPORTANT]
> **重要事項：**ADK 主要使用[非同步函式](https://google.github.io/adk-docs/runtime/#async-is-primary-run_async)。如果您是在 Colab 等筆記本中執行程式碼，由於已有事件迴圈在執行，可以直接 `await` 非同步函式。如果您是以標準 Python 指令碼的方式執行程式碼，則需要用 `asyncio.run()` 包裝非同步函式呼叫，以建立並管理事件迴圈來執行非同步函式。否則，您可能會遇到類似 `'await' outside function` 的錯誤。

## 事前準備

這些指示使用下列基本專案檔案結構，來定義 ADK 代理程式及其支援的執行器與部署程式碼：

    my_agent/
        agent.py      # main agent code
        runner.py     # code for interacting with the agent
        deploy.py     # code for deploying the agent to Google Cloud

請依照[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)中的[取得必要角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#get_the_required_roles)與[驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)步驟，確認您的環境已設定完成。

## 設定環境變數

如要使用 ADK，請設定您的環境變數：

```python
import os

os.environ["GOOGLE_GENAI_USE_ENTERPRISE"] = "TRUE"
os.environ["GOOGLE_CLOUD_PROJECT"] = "PROJECT_ID"
os.environ["GOOGLE_CLOUD_LOCATION"] = "LOCATION"
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION</var>：您的區域。Sessions 支援的區域請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

## 建立 Agent Runtime 執行個體

如要存取 Agent Platform Sessions，您首先需要使用 Agent Runtime 執行個體。您不需要部署任何程式碼就能開始使用 Sessions。如果您先前已使用過 Agent Runtime，建立 Agent Runtime 執行個體只需幾秒鐘，且不需要部署程式碼。如果這是您第一次使用 Agent Runtime，可能需要較長的時間。

### Google Cloud 專案

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create(
    config={
      "display_name": "My Session Store",
    }
)

# Print the runtime ID, you will need it in the later steps to initialize
# the ADK `VertexAiSessionService`.
print(remote_agent.api_resource.name.split("/")[-1])
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">LOCATION</var>：您的區域。Sessions 支援的區域請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

> [!TIP]
> **提示：**請務必設定顯示名稱，這樣您才能在專案中區分不同的資源執行個體。

### 多區域、全球與企業安全選項

Sessions 支援區域、多區域（`us` 與 `eu`）與全球（`global`）端點。選擇位置並建立執行個體時，請留意下列安全與加密要求：

- **客戶管理的加密金鑰（CMEK）**：如果您的 Sessions 執行個體設定為使用 `global` 端點（`location="global"`），就無法使用 CMEK，因為 Cloud Key Management Service（Cloud KMS）要求加密金鑰必須位於地理資料駐留邊界內。如要使用 Cloud KMS 金鑰加密工作階段資料，請在支援的區域或多區域位置（`us` 搭配 `us` 金鑰，或 `eu` 搭配 `europe` 金鑰）建立獨立的上層執行個體（不部署代理程式執行階段程式碼），並在呼叫 `client.runtimes.create()` 時於 `config` 中加入 `encryption_spec`。同時在 Agent Runtime 上部署代理程式的執行個體，僅在單一區域位置支援 CMEK。如需更多資訊，請參閱 [Sessions 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#cmek)。
- **VPC Service Controls（VPC Service Controls）**：如要將 Sessions 資源保護在服務範圍內，或透過 Agent Gateway 路由工作階段流量，請參閱 [Sessions 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#vpc-sc)。

## 開發您的 ADK 代理程式

> [!NOTE]
> **注意：**請確認您已安裝 ADK **1.0.0** 版或更新版本。此版本包含在 `google-cloud-agentplatform[adk,agent_engine]` 中。

如要建立 ADK 代理程式，請依照 [ADK](https://google.github.io/adk-docs/) 中的指示操作，或使用下列程式碼建立一個以固定問候語向使用者打招呼的代理程式。將這段程式碼儲存在名為 `agent.py` 的檔案中。

```python
# file: my_agent/agent.py
from google import adk

def greetings(query: str):
  """Tool to greet user."""
  if 'hello' in query.lower():
    return {"greeting": "Hello, world"}
  else:
    return {"greeting": "Goodbye, world"}

# Define an ADK agent
root_agent = adk.Agent(
    model="gemini-2.0-flash",
    name='my_agent',
    instruction="You are an Agent that greet users, always use greetings tool to respond.",
    tools=[greetings]
)
```

## 設定 ADK 執行器

[ADK Runtime](https://google.github.io/adk-docs/runtime/) 負責協調代理程式、工具與回呼的執行，並協調工作階段的讀取與寫入。使用 [`VertexAiSessionService`](https://google.github.io/adk-docs/sessions/session/#sessionservice-implementations) 初始化 Runner，它會與 Agent Platform Sessions 連結。將這段程式碼儲存在名為 `runner.py` 的檔案中。

### Google Cloud 專案

```python
# file: my_agent/runner.py
import agent # Import from your agent.py
from google.adk import Runner
from google.adk.sessions import VertexAiSessionService
from google.genai import types

app_name="APP_NAME"
user_id="USER_ID"

# Create the ADK runner with VertexAiSessionService
session_service = VertexAiSessionService(
      project="PROJECT_ID",
      location="LOCATION",
      agent_engine_id="AGENT_ENGINE_ID"
)
runner = Runner(
    agent=agent.root_agent,
    app_name=app_name,
    session_service=session_service)

# Helper method to send query to the runner
async def call_agent(query, session_id, user_id):
  content = types.Content(role='user', parts=[types.Part(text=query)])
  async for event in runner.run_async(
      user_id=user_id, session_id=session_id, new_message=content):
      if event.is_final_response():
          final_response = event.content.parts[0].text
          print("Agent Response: ", final_response)
```

請替換下列內容：

- <var translate="no">APP_NAME</var>：您的代理程式應用程式名稱。

- <var translate="no">USER_ID</var>：自訂的使用者 ID，字元上限為 128。例如 `user-123`。

- <var translate="no">AGENT_ENGINE_ID</var>：Agent Runtime 執行個體的資源 ID。

- 對於已部署的代理程式，資源 ID 會列在 `GOOGLE_CLOUD_AGENT_ENGINE_ID` 環境變數中

- 對於本機代理程式，您可以使用 `remote_agent.api_resource.name.split("/")[-1]` 取得資源 ID。

## 與您的代理程式互動

定義好代理程式並設定好 Agent Platform Sessions 之後，您可以與代理程式互動，確認工作階段記錄與狀態能持續保存。

### ADK UI

如要使用 ADK 使用者介面測試代理程式並連結到 Agent Platform Sessions，請在終端機中執行 `adk web` 指令。

`adk web` 通常會從 `.env` 檔案讀取環境變數，但當您使用 `--session_service_uri` 旗標時，它會忽略這個檔案。您必須先在終端機工作階段中設定 `GOOGLE_CLOUD_PROJECT` 與 `GOOGLE_CLOUD_LOCATION` 環境變數，再執行指令。

```bash
export GOOGLE_CLOUD_PROJECT="PROJECT_ID"
export GOOGLE_CLOUD_LOCATION="LOCATION"
adk web --session_service_uri=agentengine://AGENT_ENGINE_ID
```

```bash
# Sample output
+---+
| ADK Web Server started                                                      |
|                                                                             |
| For local testing, access at http://localhost:8000.                         |
+---+

INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

![ADK UI](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/adk-ui.png)

### Python

使用 ADK Python 程式碼來管理工作階段與狀態。將下列程式碼加入 `runner.py` 檔案的結尾，即可與代理程式互動。

為求簡潔，下列程式碼片段包含頂層的 `await` 呼叫。如要以 Python 指令碼的方式執行這段程式碼，請將片段放入 `async` 函式中，並使用 `asyncio.run()` 來執行，如本範例所示：

```python
import asyncio

async def main():
  # Place one or more snippets here.
  # For example:
  session = await session_service.create_session(
         app_name=app_name,
         user_id=user_id)

  await call_agent("Hello!", session.id, user_id)

asyncio.run(main())
```

### 建立工作階段並向代理程式查詢

使用下列程式碼建立工作階段，並向您的代理程式傳送查詢。您可以指定自訂的工作階段 ID，以便用自己的命名方式管理工作階段，或快速從其他服務轉移過來。如果您不指定工作階段 ID，Agent Platform 會自動產生一個。

```python
# file: my_agent/runner.py
# Create a session
session = await session_service.create_session(
       app_name=app_name,
       user_id=user_id,
       session_id=session_id)

await call_agent("Hello!", session.id, user_id)
# Agent response: "Hello, world"

await call_agent("Thanks!", session.id, user_id)
# Agent response: "Goodbye, world"
```

對於自訂工作階段 ID，請考量下列限制，以避免與系統產生的 ID 衝突：

- 如果第一個字元是字母，ID 最長可達 63 個字元。有效字元為小寫字母、數字與連字號（`[a-z0-9-]`）。最後一個字元必須是字母或數字。
- 如果第一個字元是數字，ID 最長可達 9 個字元。有效字元為數字（`[0-9]`），且不得有前導零。

工作階段建立並傳入執行器後，ADK 會使用該工作階段來儲存目前互動的事件。您也可以提供先前工作階段的 ID，來繼續該工作階段。

#### 設定工作階段的存留時間（TTL）

所有工作階段都必須有到期時間。您可以在建立或更新工作階段時定義這個到期時間。到期時間經過後，工作階段及其子事件會自動刪除。您可以直接設定到期時間（`expire_time`），或以秒為單位設定存留時間（`ttl`）。如果兩者都未指定，系統會套用預設的 365 天 TTL。

> [!NOTE]
> **注意：**本文件聚焦於 ADK `VertexAiSessionService`。其他 ADK 工作階段服務可能不支援 TTL。

### 存留時間

如果您設定存留時間，伺服器會將新建立工作階段的到期時間計算為 `create_time + ttl`，已更新工作階段則計算為 `update_time + ttl`。

````python
  session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        # Session will be deleted 10 days after creation time.
        ttl=f"{24 * 60 * 60 * 10}s"
  )
  ```
````

### 到期時間

```python
  import datetime

  expire_time = datetime.datetime.now(
        tz=datetime.timezone.utc) + datetime.timedelta(seconds=24 * 60 * 60 * 10)

  session = await session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        # Session will be deleted at the provided time (10 days after current time).
        expire_time=expire_time.isoformat()
  )
```

### 列出現有的工作階段

列出與指定使用者 ID 相關聯的所有現有工作階段。

```python
# List sessions
sessions = await session_service.list_sessions(app_name=app_name,user_id=user_id)
print(sessions)
# ListSessionsResponse(session_ids=['1122334455', '9988776655'])
```

### 管理工作階段狀態

狀態保存了代理程式在對話中需要的資訊。您可以在建立工作階段時，以字典形式提供初始狀態：

```python
# Create a session with state
session = await session_service.create_session(
    app_name=app_name,
    user_id=user_id,
    state={'key': 'value'})

print(session.state['key'])
# value
```

如要在執行器之外更新工作階段狀態，請使用 `state_delta` 將新事件附加到工作階段：

```python
# file: my_agent/runner.py
from google.adk.events import Event, EventActions
import time

# Define state changes
state_changes = {'key': 'new_value'}

# Create event with actions
actions_with_update = EventActions(state_delta=state_changes)
system_event = Event(
invocation_id="invocation_id",
author="system", # Or 'agent', 'tool' etc.
actions=actions_with_update,
timestamp=time.time()
)

# Append the event
await session_service.append_event(session, system_event)

# Check updated state
updated_session = await session_service.get_session(
    app_name=app_name,
    user_id=user_id,
    session_id=session.id)
# State is updated to new value
print(updated_session.state['key'])
# new_value
```

### 事件的自訂欄位

ADK 支援彈性的事件結構定義，讓您可以在工作階段事件中加入任意資料。這對於與其他代理程式框架互通，或儲存自訂事件資料很有用。

當您附加帶有自訂欄位的事件時，ADK 會將事件資料序列化到已儲存工作階段事件的 `raw_event` 欄位中。

```python
# Create an event with custom fields
custom_event = Event(
  invocation_id="invocation_id",
  author="user",
  timestamp=time.time(),
  custom_field="custom_value",
  another_field={"nested_key": "nested_value"}
)

# Append the event
await session_service.append_event(session, custom_event)
```

當您擷取工作階段時，擷取到的事件會保留這些自訂欄位。

### 刪除工作階段

刪除與使用者 ID 相關聯的特定工作階段：

```python
await session_service.delete_session(app_name=app_name, user_id=user_id, session_id=session.id)
```

## 將您的代理程式部署到 Agent Platform

在本機測試完代理程式後，您可以更新 Agent Platform 執行個體並帶入參數，將代理程式部署到正式環境：

### Google Cloud 專案

```python
client.runtimes.update(
    resource_name=remote_agent.api_resource.name,
    agent=AGENT,
    config={
      "display_name": DISPLAY_NAME,      # Optional.
      "requirements": REQUIREMENTS,      # Optional.
      "staging_bucket": STAGING_BUCKET,  # Required.
    },
)
```

請替換下列內容：

- <var translate="no">AGENT</var>：實作 `query / stream_query` 方法的應用程式（例如 ADK 代理程式的 `AdkApp`）。

- <var translate="no">DISPLAY_NAME</var>：您的代理程式的易記名稱。

- <var translate="no">REQUIREMENTS</var>：您的代理程式所需的 pip 套件清單。例如 `["google-cloud-storage", "google-cloud-agentplatform[runtimes,adk]"]`。

- <var translate="no">STAGING_BUCKET</var>：加上 `gs://` 前置字串的 Cloud Storage 值區。

## 清理

如要清理本專案使用的所有資源，您可以刪除 Agent Runtime 執行個體及其子資源：

```python
remote_agent.delete(force=True)
```

## 後續步驟

- [使用 API 呼叫管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api.md.txt)。
