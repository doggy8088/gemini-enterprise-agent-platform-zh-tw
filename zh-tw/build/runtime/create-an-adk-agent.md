---
title: "建立 ADK 代理程式"
original_title: "Create an ADK agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent"
lastmod: "2026-11-20T00:25:24+00:00"
---

Agent Runtime 讓您使用 Agent Development Kit (ADK) 範本開發及部署代理程式。透過 Python 版 `Agent Platform SDK` 中的 `AdkApp` 類別，您可以建立會傳回匯率並管理有狀態互動的代理程式。

<br />

本文件說明如何開發 ADK 代理程式，包括定義
模型、新增工具，以及管理工作階段與記憶。

如需管理已部署代理程式的更多資訊，請參閱
[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

## 開始之前

請依照[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt) 中的步驟，確認您的環境已設定完成。

## 定義及設定模型

指定您要使用的模型：

```python
model = "gemini-2.0-flash"
```

選用：設定模型的安全設定。如要瞭解 Gemini 中安全設定可用選項的更多資訊，請參閱
[設定安全屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)。
下列範例示範如何設定安全設定：

```python
from google.genai import types

safety_settings = [
    types.SafetySetting(
        category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        threshold=types.HarmBlockThreshold.OFF,
    ),
]
```

選用：指定[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt)：

```python
from google.genai import types

generate_content_config = types.GenerateContentConfig(
   safety_settings=safety_settings,
   temperature=0.28,
   max_output_tokens=1000,
   top_p=0.95,
)
```

使用模型設定建立 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)：

```python
from google.adk.agents import Agent
from vertexai.agent_engines import AdkApp

agent = Agent(
   model=model,                                      # Required.
   name='currency_exchange_agent',                   # Required.
   generate_content_config=generate_content_config,  # Optional.
)
app = AdkApp(agent=agent)
```

如果您是在互動式環境中執行，例如終端機或
Colab 筆記本，您可以將使用
[`AdkApp.async_stream_query`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
方法執行查詢作為中間測試步驟：

```python
async for event in app.async_stream_query(
   user_id="USER_ID",  # Required
   message="What is the exchange rate from US dollars to Swedish currency?",
):
   print(event)
```

- <var translate="no">USER_ID</var>：選擇您自己的使用者 ID，字元上限為 128。例如 `user-123`。

回應是一個 Python 字典，類似下列範例：

```python
{'actions': {'artifact_delta': {},
             'requested_auth_configs': {},
             'state_delta': {}},
 'author': 'currency_exchange_agent',
 'content': {'parts': [{'text': 'To provide you with the most accurate '
                                'exchange rate, I need to know the specific '
                                'currencies you\'re asking about. "Swedish '
                                'currency" could refer to:\n'
                                '\n'
                                '*   **Swedish Krona (SEK):** This is the '
                                'official currency of Sweden.\n'
                                '\n'
                                "Please confirm if you're interested in the "
                                'exchange rate between USD and SEK. Once you '
                                'confirm, I can fetch the latest exchange rate '
                                'for you.\n'}],
             'role': 'model'},
 'id': 'LYg7wg8G',
 'invocation_id': 'e-113ca547-0f19-4d50-9dde-f76cbc001dce',
 'timestamp': 1744166956.925927}
```

## 選用：定義及使用工具

定義模型後，請定義模型用於推理的工具。

定義函式時，務必加入完整且清楚描述函式參數、函式功能，以及函式傳回值的註解。模型會使用這些資訊來判斷要使用哪個函式。您也必須在本地測試函式，確認它能正常運作。

使用下列程式碼定義一個傳回匯率的函式：

```python
def get_exchange_rate(
    currency_from: str = "USD",
    currency_to: str = "EUR",
    currency_date: str = "latest",
):
    """Retrieves the exchange rate between two currencies on a specified date.

    Uses the Frankfurter API (https://api.frankfurter.app/) to obtain
    exchange rate data.

    Args:
        currency_from: The base currency (3-letter currency code).
            Defaults to "USD" (US Dollar).
        currency_to: The target currency (3-letter currency code).
            Defaults to "EUR" (Euro).
        currency_date: The date for which to retrieve the exchange rate.
            Defaults to "latest" for the most recent exchange rate data.
            Can be specified in YYYY-MM-DD format for historical rates.

    Returns:
        dict: A dictionary containing the exchange rate information.
            Example: {"amount": 1.0, "base": "USD", "date": "2023-11-24",
                "rates": {"EUR": 0.95534}}
    """
    import requests
    response = requests.get(
        f"https://api.frankfurter.app/{currency_date}",
        params={"from": currency_from, "to": currency_to},
    )
    return response.json()
```

要在代理程式中使用函式之前測試它，請執行下列程式碼：

```python
get_exchange_rate(currency_from="USD", currency_to="SEK")
```

回應應類似下列內容：

```python
{'amount': 1.0, 'base': 'USD', 'date': '2025-04-03', 'rates': {'SEK': 9.6607}}
```

要在
[`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
內使用該工具，請將它加入 `tools=` 引數下的工具清單：

```python
from google.adk.agents import Agent

agent = Agent(
    model=model,                     # Required.
    name='currency_exchange_agent',  # Required.
    tools=[get_exchange_rate],       # Optional.
)

```

您可以使用
[`AdkApp.async_stream_query`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
方法對代理程式執行測試查詢，在本地測試它。執行下列指令，使用美元與
瑞典克朗在本地測試代理程式：

```python
from vertexai.agent_engines import AdkApp

app = AdkApp(agent=agent)
async for event in app.async_stream_query(
    user_id="USER_ID",
    message="What is the exchange rate from US dollars to SEK on 2025-04-03?",
):
    print(event)
```

其中 <var translate="no">USER_ID</var> 是您定義的使用者 ID。例如
`user-123`。

回應是一連串字典，類似下列內容：

```python
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_call': {'args': {'currency_date': '2025-04-03',
                                                   'currency_from': 'USD',
                                                   'currency_to': 'SEK'},
                                          'id': 'adk-e39f3ba2-fa8c-4169-a63a-8e4c62b89818',
                                          'name': 'get_exchange_rate'}}],
             'role': 'model'},
 'id': 'zFyIaaif',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_response': {'id': 'adk-e39f3ba2-fa8c-4169-a63a-8e4c62b89818',
                                              'name': 'get_exchange_rate',
                                              'response': {'amount': 1.0,
                                                           'base': 'USD',
                                                           'date': '2025-04-03',
                                                           'rates': {'SEK': 9.6607}}}}],
             'role': 'user'},
 'id': 'u2YR4Uom',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'text': 'The exchange rate from USD to SEK on '
                                '2025-04-03 is 9.6607.'}],
             'role': 'model'},
 'id': 'q3jWA3wl',
 # ...
}
```

## 選用：管理工作階段

[`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
在本地執行時使用記憶體內工作階段，在您將代理程式部署到 Agent Runtime 後，則使用[雲端受管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions)。本節說明如何設定您的 ADK
代理程式以搭配受管理工作階段運作。

### 選用：自訂您的工作階段資料庫

> [!NOTE]
> **注意：** 如果您使用自訂的記憶體內工作階段服務，當您將代理程式部署到 Agent Runtime 時，工作階段可能無法保持同步。我們只建議在您能在已部署環境中跨工作階段同步狀態時，才自訂您的資料庫。

如果您想以自己的資料庫覆寫預設的受管理工作階段服務，您可以如下[定義 `session_service_builder`](https://google.github.io/adk-docs/sessions/) 函式：

```python
def session_service_builder():
  from google.adk.sessions import InMemorySessionService

  return InMemorySessionService()
```

將您的資料庫以 `session_service_builder=` 傳給 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)：

```python
from vertexai.agent_engines import AdkApp

app = AdkApp(
   agent=agent,                                      # Required.
   session_service_builder=session_service_builder,  # Optional.
)
```

### 搭配工作階段使用代理程式

當您在本地執行
[`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
時，下列說明使用記憶體內工作階段。

要為您的代理程式建立工作階段，請使用
[`AdkApp.async_create_session`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt#vertexai_agent_engines_AdkApp_async_create_session)
方法：

```python
session = await app.async_create_session(user_id="USER_ID")
print(session)
```

工作階段會以 [ADK 工作階段物件](https://google.github.io/adk-docs/sessions/session/#the-session-object) 的字典表示形式建立。

要列出與您的代理程式相關聯的工作階段，請使用
[`AdkApp.async_list_sessions`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt#vertexai_agent_engines_AdkApp_async_list_sessions)
方法：

```python
await app.async_list_sessions(user_id="USER_ID")
```

要取得特定工作階段，請使用
[`AdkApp.async_get_session`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt#vertexai_agent_engines_AdkApp_async_get_session)
方法：:

```python
session = await app.async_get_session(user_id="USER_ID", session_id="SESSION_ID")
```

其中

- <var translate="no">USER_ID</var> 是您定義的使用者 ID。例如 `user-123`。

- <var translate="no">SESSION_ID</var> 是您要擷取的特定工作階段的 ID。

要以非同步方式查詢代理程式，請使用
[`AdkApp.async_stream_query`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
方法：

```python
async for event in app.async_stream_query(
    user_id="USER_ID",
    session_id=SESSION_ID, # Optional. you can pass in the session_id when querying the agent
    message="What is the exchange rate from US dollars to Swedish currency on 2025-04-03?",
):
    print(event)
```

代理程式可能會以下列這類要求提供資訊的回應來答覆：

```python
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'text': 'I need to know the Swedish currency code to '
                                'provide you with the exchange rate.'}],
             'role': 'model'},
 'id': 'wIgZAtQ4',
 #...
}
```

您可以代表 `USER_ID`，在與 `session` 對應的工作階段內傳送回應（例如 `"SEK"`），方式是指定：

```python
async for event in app.async_stream_query(
    user_id="USER_ID",
    session_id=session.id, # Optional. you can pass in the session_id when querying the agent
    message="SEK",
):
    print(event)
```

您應該會收到一段對話的延續，類似下列這串字典：

```python
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_call': {'args': {'currency_date': '2025-04-03',
                                                   'currency_from': 'USD',
                                                   'currency_to': 'SEK'},
                                          'id': 'adk-2b9230a6-4b92-4a1b-9a65-b708ff6c68b6',
                                          'name': 'get_exchange_rate'}}],
             'role': 'model'},
 'id': 'bOPHtzji',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'function_response': {'id': 'adk-2b9230a6-4b92-4a1b-9a65-b708ff6c68b6',
                                              'name': 'get_exchange_rate',
                                              'response': {'amount': 1.0,
                                                           'base': 'USD',
                                                           'date': '2025-04-03',
                                                           'rates': {'SEK': 9.6607}}}}],
             'role': 'user'},
 'id': '9AoDFmiL',
 # ...
}
{'author': 'currency_exchange_agent',
 'content': {'parts': [{'text': 'The exchange rate from USD to SEK on '
                                '2025-04-03 is 1 USD to 9.6607 SEK.'}],
             'role': 'model'},
 'id': 'hmle7trT',
 # ...
}
```

## 選用：管理記憶

依預設，[`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)
在本地執行時使用代理式記憶的記憶體內實作，在您將代理程式部署到 Agent Runtime 後，則使用
[Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)。

如要選擇記憶生成回呼或不同的記憶擷取工具，請參閱[搭配 ADK 使用 Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)。

開發 ADK 代理程式時，您可以加入 `PreloadMemoryTool`，它控制代理程式何時擷取記憶，以及記憶如何納入提示詞。下列範例代理程式會在每一輪開始時一律擷取記憶，並在使用者輪次之前將其注入模型請求的上下文：

```python
from google.adk.agents import Agent
from google.adk.tools.preload_memory_tool import PreloadMemoryTool
from vertexai.agent_engines import AdkApp

agent = Agent(
    model="gemini-2.0-flash",
    name='stateful_agent',
    instruction="""You are a Vehicle Voice Agent, designed to assist users with information and in-vehicle actions.

1.  **Direct Action:** If a user requests a specific vehicle function (e.g., "turn on the AC"), execute it immediately using the corresponding tool. You don't have the outcome of the actual tool execution, so provide a hypothetical tool execution outcome.
2.  **Information Retrieval:** Respond concisely to general information requests with your own knowledge (e.g., restaurant recommendation).
3.  **Clarity:** When necessary, try to seek clarification to better understand the user's needs and preference before taking an action.
4.  **Brevity:** Limit responses to under 30 words.
""",
    tools=[PreloadMemoryTool()],
)

app = AdkApp(agent=agent)
```

### 選用：自訂您的記憶服務

> [!NOTE]
> **注意：** 如果您使用自訂的記憶體內記憶服務，當您將代理程式部署到 Agent Runtime 時，記憶可能無法保持同步。我們只建議在代理程式部署後、您能在分散式設定中跨執行個體同步記憶時，才自訂記憶服務。

如果您想覆寫預設的記憶服務，您可以如下定義一個傳回
[`BaseMemoryService`](https://google.github.io/adk-docs/api-reference/python/google-adk.html#google.adk.memory.BaseMemoryService)
的 `memory_service_builder` 函式：

```python
def memory_service_builder():
  from google.adk.memory import InMemoryMemoryService

  return InMemoryMemoryService()
```

將您的資料庫以 `memory_service_builder=` 傳給 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt)：

```python
from vertexai.agent_engines import AdkApp

app = AdkApp(
   agent=agent,                                    # Required.
   memory_service_builder=memory_service_builder,  # Optional.
)
```

### 搭配記憶使用代理程式

搭配記憶測試您的 ADK 代理程式：

1. 建立工作階段並與代理程式互動：

   ```python
   initial_session = await app.async_create_session(user_id="USER_ID")

   async for event in app.async_stream_query(
       user_id="USER_ID",
       session_id=initial_session.id,
       message="Can you update the temperature to my preferred temperature?",
   ):
       print(event)
   ```

   由於第一個工作階段期間沒有可用的記憶，且代理程式不知道任何使用者偏好，代理程式可能會以「What is your preferred temperature?」這類回應答覆。您可以用下列指令回應：

   ```python
   async for event in app.async_stream_query(
       user_id="USER_ID",
       session_id=initial_session.id,
       message="I like it at 71 degrees",
   ):
       print(event)
   ```

   代理程式可能會傳回「Setting the temperature to 71 degrees Fahrenheit. Temperature successfully changed.」這類回應。代理程式的回應可能因您使用的模型而異。
2. 從工作階段生成記憶。如要儲存工作階段中的資訊供未來工作階段使用，請使用 [`async_add_session_to_memory`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt#vertexai_agent_engines_AdkApp_async_add_session_to_memory) 方法：

   ```python
   await app.async_add_session_to_memory(session=initial_session)
   ```
3. 透過建立新工作階段並提示代理程式，測試代理程式是否已保留該工作階段的記憶（使用 `PreloadMemoryTool`）：

   ```python
   new_session = await app.async_create_session(user_id="USER_ID")
   async for event in app.async_stream_query(
       user_id="USER_ID",
       session_id=initial_session.id,
       message="Fix the temperature!",
   ):
       print(event)
   ```

   代理程式可能會傳回「setting temperature to 71 degrees. Is that correct?」這類回應。代理程式的回應可能因您使用的模型與記憶服務提供者而異。
4. 使用 [`async_search_memory`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt#vertexai_agent_engines_AdkApp_async_search_memory) 方法來顯示代理程式的記憶：

   ```python
   response = await app.async_search_memory(
       user_id="USER_ID",
       query="Fix the temperature!",
   )
   print(response)
   ```

## 後續步驟

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


依據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

Overview

### [工作階段總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)


瞭解如何使用工作階段與您的代理程式維持對話狀態。

Overview

### [Memory Bank 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)


瞭解如何使用 Memory Bank 儲存長期使用者偏好與事實。

Guide

### [使用 Agent Development Kit 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt)


搭配 Agent Platform Runtime 使用 Agent Development Kit (ADK) 代理程式。

Guide

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

Troubleshooting

### [排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


瞭解如何解決建立自訂代理程式時的常見錯誤。

Resource

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
