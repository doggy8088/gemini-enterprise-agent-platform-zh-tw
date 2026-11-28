---
title: "使用 ADK 的快速入門"
original_title: "ADK quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart"
lastmod: "2026-11-20T00:25:38+00:00"
---

Agent Platform Memory Bank 讓您使用 Agent Development Kit (ADK) 建構的代理程式具備跨工作階段的長期記憶。在本快速入門中，您將執行一個代理程式，它會在一個工作階段中記住使用者偏好的溫度，並在下一個工作階段中回想起這項偏好。

本快速入門將引導您完成下列步驟：

- 設定您的環境。
- 建立 Memory Bank 執行個體。
- 在本機執行具備記憶功能的 ADK 代理程式。
- 驗證代理程式能在新的工作階段中回想起該偏好。


如要不透過 ADK 直接呼叫 Memory Bank，請參閱
[Memory Bank API
快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart)。如要選擇其他
記憶工具、回呼或執行階段，請參閱[將 Memory Bank 與
ADK 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)。

> [!NOTE]
> 如要查看將 Memory Bank 與 ADK 搭配使用的範例，
> 請在下列任一環境中執行「Get started with Memory Bank on ADK」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/get_started_with_memory_bank_on_adk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Fmemory_bank%2Fget_started_with_memory_bank_on_adk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/memory_bank/get_started_with_memory_bank_on_adk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/get_started_with_memory_bank_on_adk.ipynb)

## 事前準備

1. 設定 [Python 開發環境](https://docs.cloud.google.com/python/docs/setup.md.txt)。
2.

   如果您使用本機殼層，請為您的使用者
   帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要執行這個步驟。

   > [!NOTE]
   >
   > **注意：** 如果 gcloud CLI 顯示警告，指出您的帳戶
   > 沒有 `serviceusage.services.use` 權限，那麼部分
   > gcloud CLI 指令與用戶端程式庫可能無法運作。請管理員
   > 授予您 Service Usage Consumer IAM 角色
   > (`roles/serviceusage.serviceUsageConsumer`)，然後執行下列指令：
   >
   > ```bash
   > gcloud auth application-default set-quota-project PROJECT_ID
   > ```


   如果傳回驗證錯誤，且您使用的是外部身分識別提供者
   (IdP)，請確認您已
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

> [!NOTE]
> **注意：** 如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您沒有這項權限，請管理員授予您 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

### 必要角色


如要取得建立 Memory Bank 執行個體，以及產生與擷取記憶所需的權限，

請管理員在您的專案上授予您
下列 IAM 角色：

- 建立或更新 Memory Bank 執行個體：Agent Platform User (\`roles/aiplatform.user\`)
- 讀取、寫入或產生記憶：Memory Bank User (\`roles/aiplatform.memoryUser\`)


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 設定您的環境

1. 在終端機中，安裝 ADK 與 Agent Platform SDK：

   ```bash
   pip install --upgrade "google-adk[gcp]" "google-cloud-agentplatform>=2.0.1"
   ```
2. 設定本快速入門指令碼會讀取的環境變數：

   ```bash
   export GOOGLE_GENAI_USE_ENTERPRISE=TRUE
   export GOOGLE_CLOUD_PROJECT=PROJECT_ID
   export GOOGLE_CLOUD_LOCATION=global
   ```

   將 <var translate="no">PROJECT_ID</var> 換成您的 Google Cloud 專案 ID。

   本快速入門使用全球端點。如要改用區域或
   多區域位置，請將 `global` 換成
   [支援的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。如果您
   需要客戶管理的加密金鑰 (CMEK)，請使用區域或
   多區域位置，因為全球
   端點不提供 CMEK。

   本快速入門的其餘步驟請在同一個終端機工作階段與目錄中執行，
   以便指令碼能讀取這些變數。

## 建立 Memory Bank 執行個體

1. 建立名為 `create_memory_bank.py` 的檔案，內容如下：

   ```python
   import os

   import agentplatform

   client = agentplatform.Client(
       project=os.environ["GOOGLE_CLOUD_PROJECT"],
       location=os.environ["GOOGLE_CLOUD_LOCATION"],
   )

   memory_bank = client.memory_banks.create(
       config={"display_name": "Memory Bank quickstart"}
   )

   # Print only the instance ID, for example 1234567890.
   print(memory_bank.name.split("/")[-1])
   ```
2. 執行指令碼，並將執行個體 ID 存入 `MEMORY_BANK_ID`
   環境變數：

   ```bash
   export MEMORY_BANK_ID=$(python create_memory_bank.py)
   ```

   如果這是您的第一個 Memory Bank 執行個體，建立過程可能
   需要 1-2 分鐘。
3. 確認變數中含有執行個體 ID：

   ```bash
   echo $MEMORY_BANK_ID
   ```

   輸出會是類似 `1234567890` 的 ID。如果輸出為空，或
   傳回 `401` 或 `403` 錯誤，請檢查您的[必要
   角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart#required-roles)，並執行 `gcloud auth application-default login`。
   如果新的 `global` 執行個體在首次使用時傳回暫時性的 `403` 錯誤，
   請等待 30 秒後再次執行指令碼。

## 執行具備記憶功能的代理程式

本節的指令碼會為同一位使用者執行兩個工作階段。在第一個
工作階段中，使用者會表明一項溫度偏好。在第二個工作階段中，
代理程式會從 Memory Bank 回想起該偏好。

請完成下列步驟：

1. 建立名為 `memory_agent` 的目錄：

   ```bash
   mkdir memory_agent
   ```
2. 建立名為 `memory_agent/agent.py` 的檔案，內容如下。這段
   程式碼會從您在[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt#set-up-environment)與[建立
   Memory Bank 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart#create-a-memory-bank-instance)中設定的變數讀取您的專案、位置與執行個體 ID。您
   不需要編輯這段程式碼。

   ```python
   import asyncio
   import os

   import agentplatform
   from google import adk
   from google.adk.agents.callback_context import CallbackContext
   from google.adk.memory import VertexAiMemoryBankService
   from google.adk.sessions import InMemorySessionService
   from google.adk.tools.preload_memory_tool import PreloadMemoryTool
   from google.genai import types

   PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]
   LOCATION = os.environ["GOOGLE_CLOUD_LOCATION"]
   MEMORY_BANK_ID = os.environ["MEMORY_BANK_ID"]
   # Memory Bank scopes memories to this app name and user ID.
   APP_NAME = "memory_agent"
   USER_ID = "quickstart_user"

   async def generate_memories_callback(
       callback_context: CallbackContext,
   ) -> None:
       # Send the latest turn to Memory Bank and wait until memory generation
       # finishes, so that the next session can retrieve the new memory.
       await callback_context.add_events_to_memory(
           events=callback_context.session.events[-5:],
           custom_metadata={"wait_for_completion": True},
       )
       return None

   root_agent = adk.Agent(
       model="gemini-3.5-flash",
       name="memory_agent",
       instruction=(
           "You are a vehicle voice agent that controls in-vehicle settings. "
           "Use what you know about the user's preferences. "
           "If you don't know the user's preferred temperature, ask for it. "
           "Limit responses to under 30 words."
       ),
       tools=[PreloadMemoryTool()],
       after_agent_callback=generate_memories_callback,
   )

   memory_service = VertexAiMemoryBankService(
       project=PROJECT_ID,
       location=LOCATION,
       agent_engine_id=MEMORY_BANK_ID,
   )
   session_service = InMemorySessionService()
   runner = adk.Runner(
       agent=root_agent,
       app_name=APP_NAME,
       session_service=session_service,
       memory_service=memory_service,
   )

   async def send_message(session_id: str, text: str) -> None:
       print(f"User: {text}")
       message = types.Content(role="user", parts=[types.Part(text=text)])
       async for event in runner.run_async(
           user_id=USER_ID, session_id=session_id, new_message=message
       ):
           if event.is_final_response() and event.content:
               print(f"Agent: {event.content.parts[0].text}")

   async def main() -> None:
       print("--- Session 1: share a preference ---")
       session = await session_service.create_session(
           app_name=APP_NAME, user_id=USER_ID
       )
       await send_message(session.id, "Can you fix the temperature?")
       await send_message(session.id, "I'm comfortable at 71 degrees.")

       print("--- Session 2: recall the preference ---")
       session = await session_service.create_session(
           app_name=APP_NAME, user_id=USER_ID
       )
       await send_message(session.id, "Fix the temperature.")

       print("--- Memories stored in Memory Bank ---")
       client = agentplatform.Client(project=PROJECT_ID, location=LOCATION)
       memory_bank_name = (
           f"projects/{PROJECT_ID}/locations/{LOCATION}"
           f"/reasoningEngines/{MEMORY_BANK_ID}"
       )
       results = client.memory_banks.memories.retrieve(
           name=memory_bank_name,
           scope={"app_name": APP_NAME, "user_id": USER_ID},
       )
       for retrieved_memory in results.page:
           print(f"* {retrieved_memory.memory.fact}")

   if __name__ == "__main__":
       asyncio.run(main())
   ```

   > [!NOTE]
   > **注意：** ADK 主要使用[非同步
   > 函式](https://google.github.io/adk-docs/runtime/#async-is-primary-run_async)。指令碼以 `asyncio.run()` 包裝其非同步呼叫，這會在您執行標準 Python 指令碼時建立並管理事件迴圈。在 Colaboratory 這類筆記本中，事件迴圈已經在執行，因此請將 `asyncio.run(main())` 換成 `await main()`。

3. 執行指令碼：

   ```bash
   python memory_agent/agent.py
   ```

   回呼會在每一輪之後等待記憶產生完成，因此
   當第二個工作階段開始時，記憶已經可以使用。

## 驗證代理程式是否記得

指令碼完成後，會將兩段對話與儲存的記憶輸出到
您的終端機。請將該輸出與下列範例比對，確認
代理程式在新的工作階段中回想起了該偏好。

在第一個工作階段中，代理程式沒有該使用者的任何記憶，因此它
會詢問溫度：

    --- Session 1: share a preference ---
    User: Can you fix the temperature?
    Agent: Sure. What temperature would you like?
    User: I'm comfortable at 71 degrees.
    Agent: Okay, I've set the temperature to 71 degrees.

在第二個工作階段中，代理程式會從
Memory Bank 擷取記憶，並將溫度設為 71 度，不再
詢問。儲存的記憶會出現在輸出的結尾：

    --- Session 2: recall the preference ---
    User: Fix the temperature.
    Agent: Okay, I've set the temperature to 71 degrees, as you prefer.
    --- Memories stored in Memory Bank ---
    * I like the temperature to be 71 degrees.

代理程式回應與記憶的實際措辭，會依代理程式與 Memory Bank 使用的模型而有所不同。

## 選用：在 ADK Web 中與您的代理程式對話

ADK Web 是以瀏覽器為基礎的介面，供開發期間測試代理程式使用。

> [!IMPORTANT]
> **重要：** ADK Web 不適用於正式環境部署。ADK Web 僅供開發與偵錯使用。

1. 在同一個終端機工作階段中，從包含
   `memory_agent` 目錄的目錄執行下列指令：

   ```bash
   adk web --memory_service_uri=agentengine://$MEMORY_BANK_ID memory_agent
   ```
2. 在瀏覽器中開啟 `http://localhost:8000?userId=quickstart_user`。

   `userId` 查詢參數與指令碼中的使用者 ID 相符，因此
   代理程式可以擷取指令碼建立的記憶。
3. 傳送訊息 `Fix the temperature.`，並確認代理程式將
   溫度設為 71 度且不再詢問。代理程式使用的是
   指令碼在[執行具備記憶功能的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt#run-agent)中儲存的偏好。

4. 如要停止 ADK Web，請在終端機中按 <kbd>Control+C</kbd>。

## 清理

如要避免因本頁使用的資源而向您的 Google Cloud 帳戶收費，您可以[刪除 Google Cloud
專案](https://docs.cloud.google.com/resource-manager/docs/delete-restore-projects#shutting_down_projects)。
否則，請刪除個別資源：

1. 建立名為 `clean_up.py` 的檔案，內容如下：

   ```python
   import os

   import agentplatform

   project = os.environ["GOOGLE_CLOUD_PROJECT"]
   location = os.environ["GOOGLE_CLOUD_LOCATION"]
   memory_bank_id = os.environ["MEMORY_BANK_ID"]

   client = agentplatform.Client(project=project, location=location)
   client.memory_banks.delete(
       name=f"projects/{project}/locations/{location}/reasoningEngines/{memory_bank_id}",
       force=True,
   )
   ```
2. 執行指令碼以刪除 Memory Bank 執行個體：

   ```bash
   python clean_up.py
   ```
3. 刪除您建立的本機檔案：

   ```bash
   rm -r memory_agent create_memory_bank.py clean_up.py
   ```

## 後續步驟

快速入門

### [Memory Bank API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt)


開始使用 Memory Bank API 管理長期記憶。

指南

### [將 Memory Bank 與 ADK 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk.md.txt)


為 ADK 選擇回呼、工具與執行階段。

指南

### [產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)


瞭解如何在 Memory Bank 中產生記憶。

指南

### [設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)


瞭解如何設定 Memory Bank。
