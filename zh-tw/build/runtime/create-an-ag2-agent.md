---
title: "建立 AG2 代理程式"
original_title: "Create an AG2 agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent"
lastmod: "2026-11-20T00:24:58+00:00"
---

Agent Runtime 讓您使用框架專用的 AG2 範本開發及部署代理程式，AG2 是 AutoGen 的社群驅動分支。透過 `Agent Platform SDK` 中的 `AG2Agent` 類別，您可以建立能執行複雜工作並與外部工具整合的代理程式。

<br />

本文件說明如何開發 AG2 代理程式，包括定義
模型、新增工具，以及自訂協調流程。

如需管理已部署代理程式的更多資訊，請參閱
[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

要建立 AG2 代理程式：

1. [定義及設定 runnable](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt#runnable)
2. [定義及使用工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt#define-function)
3. 選用：[自訂協調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt#orchestration)

## 開始之前

請依照[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt) 中的步驟，確認您的環境已設定完成。

## 步驟 1. 定義及設定 runnable

指定您要使用的模型：

```python
model = "gemini-3.5-flash"
```

定義要使用的 runnable 名稱：

```python
runnable_name = "Get Exchange Rate Agent"
```

選用：設定模型：

```python
from google.cloud.aiplatform.aiplatform import initializer

llm_config = {
    "config_list": [{
        "project_id":       initializer.global_config.project,
        "location":         initializer.global_config.location,
        "model":            "gemini-3.5-flash",
        "api_type":         "google",
    }]
}
```

如要瞭解在 AG2 中設定模型的更多資訊，請參閱 [Model Configuration
Deep-dive](https://docs.ag2.ai/docs/user-guide/advanced-concepts/llm-configuration-deep-dive)。

選用：設定模型的安全設定。
下列範例示範如何設定安全設定：

```python
from vertexai.generative_models import HarmBlockThreshold, HarmCategory

safety_settings = {
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
}

for config_item in llm_config["config_list"]:
    config_item["safety_settings"] = safety_settings
```

如要瞭解 Gemini 中安全設定可用選項的更多資訊，請參閱[設定安全屬性](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#configure-safety-settings-for-vertexai)。

使用模型設定建立
[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                  # Required.
    runnable_name=runnable_name,  # Required.
    llm_config=llm_config,        # Optional.
)
```

如果您是在互動式環境中執行（例如終端機或
Colab 筆記本），您可以將執行查詢作為中間測試步驟：

```python
response = agent.query(input="What is the exchange rate from US dollars to SEK today?", max_turns=1)

print(response)
```

回應是一個 Python 字典，類似下列範例：

```python
{'chat_id': None,
 'chat_history': [{'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': 'I do not have access to real-time information, including currency exchange rates. To get the most up-to-date exchange rate from US dollars to Swedish Krona (SEK), I recommend using a reliable online currency converter or checking with your bank. \n',
   'role': 'user',
   'name': 'Exchange Rate Agent'}],
 'summary': 'I do not have access to real-time information, including currency exchange rates. To get the most up-to-date exchange rate from US dollars to Swedish Krona (SEK), I recommend using a reliable online currency converter or checking with your bank. \n',
 'cost': {'usage_including_cached_inference': {'total_cost': 5.2875e-06,
   'gemini-3.5-flash': {'cost': 5.2875e-06,
    'prompt_tokens': 34,
    'completion_tokens': 62,
    'total_tokens': 96}},
  'usage_excluding_cached_inference': {'total_cost': 5.2875e-06,
   'gemini-3.5-flash': {'cost': 5.2875e-06,
    'prompt_tokens': 34,
    'completion_tokens': 62,
    'total_tokens': 96}}},
 'human_input': []}
```

> [!NOTE]
> **注意：** 回應表明代理程式無法提供匯率。當代理程式[配備匯率工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt#define-function) 時，它會執行[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling) 來使用該工具並提供更好的回應。

### 選用：進階自訂

[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)
範本依預設使用 `api_type=="google"`，因為它提供 Google Cloud 中所有基礎模型的存取能力。如要使用無法透過 `api_type=="google"` 取得的模型，您可以自訂 `llm_config` 參數。

如需 AG2 支援的模型及其功能清單，請參閱
[Model Providers](https://docs.ag2.ai/docs/user-guide/models/)。
`llm_config=` 的支援值集合是每個聊天模型專屬的，因此您應參閱其對應文件以瞭解詳細資訊。

### Gemini


依預設安裝。

當您省略 `llm_config` 引數時，它會用於 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)，例如

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                # Required.
    runnable_name=runnable_name # Required.
)
```

### Anthropic


首先，請依照其[文件](https://docs.ag2.ai/docs/user-guide/models/anthropic)
設定帳戶並安裝套件。

接著，定義 `llm_config`：

```python
llm_config = {
    "config_list": [{
        "model": "claude-3-5-sonnet-20240620",            # Required.
        "api_key": "ANTHROPIC_API_KEY",  # Required.
        "api_type": "anthropic",                          # Required.
     }]
}
```

最後，使用下列程式碼在 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt) 中使用它：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model="claude-3-5-sonnet-20240620",             # Required.
    runnable_name=runnable_name,                    # Required.
    llm_config=llm_config,                          # Optional.
)
```

### OpenAI


您可以搭配 Gemini 的 [ChatCompletions
API](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#use-gemini-via-the-openai-library-in-ag2) 使用 `OpenAI`。

首先，定義 `llm_config`：

```python
import google.auth
from google.cloud.aiplatform.aiplatform import initializer

project = initializer.global_config.project
location = initializer.global_config.location
base_url = f"https://{location}-aiplatform.googleapis.com/v1beta1/projects/{project}/locations/{location}/endpoints/openapi"

# Note: the credential lives for 1 hour by default.
# After expiration, it must be refreshed.
creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
auth_req = google.auth.transport.requests.Request()
creds.refresh(auth_req)

llm_config = {
    "config_list": [{
        "model": "google/gemini-3.5-flash",  # Required.
        "api_type": "openai",                    # Required.
        "base_url": base_url,                    # Required.
        "api_key": creds.token,                  # Required.
    }]
}
```

最後，使用下列程式碼在 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt) 中使用它：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas".
    runnable_name=runnable_name,          # Required.
    llm_config=llm_config,                # Optional.
)
```

## 步驟 2. 定義及使用工具

定義模型後，下一步是定義模型用於推理的工具。工具可以是
[AG2 工具](https://docs.ag2.ai/docs/api-reference/autogen/tools/Tool#autogen-tools-tool)
或 Python 函式。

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
{'amount': 1.0, 'base': 'USD', 'date': '2024-02-22', 'rates': {'SEK': 10.3043}}
```

要在 `AG2Agent` 內使用該工具，您會將它加入 `tools=` 引數下的工具清單：

```python
from vertexai import agent_engines

agent = agent_engines.AG2Agent(
    model=model,                 # Required.
    runnable_name=runnable_name, # Required.
    tools=[get_exchange_rate],   # Optional.
)
```

您可以對代理程式執行測試查詢，在本地測試它。執行下列指令，使用美元與瑞典克朗在本地測試代理程式：

```python
response = agent.query(input="What is the exchange rate from US dollars to Swedish currency?", max_turns=2)
```

回應是一個字典，類似下列內容：

```python
{'chat_id': None,
 'chat_history': [{'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': '',
   'tool_calls': [{'id': '2285',
     'function': {'arguments': '{"currency_from": "USD", "currency_to": "SEK"}',
      'name': 'get_exchange_rate'},
     'type': 'function'}],
   'role': 'assistant'},
  {'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}",
   'tool_responses': [{'tool_call_id': '2285',
     'role': 'tool',
     'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}"}],
   'role': 'tool',
   'name': 'user'},
  {'content': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
   'role': 'user',
   'name': 'Get Exchange Rate Agent'},
  {'content': 'What is the exchange rate from US dollars to Swedish currency?',
   'role': 'assistant',
   'name': 'user'},
  {'content': '',
   'tool_calls': [{'id': '4270',
     'function': {'arguments': '{"currency_from": "USD", "currency_to": "SEK"}',
      'name': 'get_exchange_rate'},
     'type': 'function'}],
   'role': 'assistant'},
  {'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}",
   'tool_responses': [{'tool_call_id': '4270',
     'role': 'tool',
     'content': "{'amount': 1.0, 'base': 'USD', 'date': '2025-02-27', 'rates': {'SEK': 10.6509}}"}],
   'role': 'tool',
   'name': 'user'},
  {'content': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
   'role': 'user',
   'name': 'Get Exchange Rate Agent'}],
 'summary': 'The current exchange rate is 1 USD to 10.6509 SEK. \n',
 'cost': {'usage_including_cached_inference': {'total_cost': 0.0002790625,
   'gemini-3.5-flash': {'cost': 0.0002790625,
    'prompt_tokens': 757,
    'completion_tokens': 34,
    'total_tokens': 791}},
  'usage_excluding_cached_inference': {'total_cost': 0.0002790625,
   'gemini-3.5-flash': {'cost': 0.0002790625,
    'prompt_tokens': 757,
    'completion_tokens': 34,
    'total_tokens': 791}}},
 'human_input': []}
```

## 步驟 3. 自訂協調

所有 AG2 代理程式都實作 [ConversableAgent 介面](https://docs.ag2.ai/latest/docs/user-guide/basic-concepts/conversable-agent/)，它提供協調用的輸入與輸出結構描述。
[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)
範本需要建構一個 runnable 才能回應查詢。依預設，
[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)
會透過[將模型與工具綁定](https://docs.ag2.ai/latest/docs/api-reference/autogen/ConversableAgent/) 來建構這樣的 runnable。

您可能會想自訂協調，如果您打算 (i) 實作一個以模型解決工作的
[Assistant
Agent](https://docs.ag2.ai/docs/api-reference/autogen/AssistantAgent#autogen-assistantagent)，或 (ii) 實作一個能執行程式碼並向其他代理程式提供回饋的 [User Proxy
Agent](https://docs.ag2.ai/latest/docs/api-reference/autogen/UserProxyAgent/)，或 (iii) 實作一個以模型與思維樹推理解決工作的 [Reasoning
Agent](https://docs.ag2.ai/docs/api-reference/autogen/ReasoningAgent)。為此，您必須在建立
[`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt)
時，透過以具有下列簽章的 Python 函式指定 `runnable_builder=` 引數，來覆寫預設的 runnable：

```python

def runnable_builder(
    **runnable_kwargs,
):
```

這提供自訂協調邏輯的不同選項。

### Assistant Agent

在最簡單的情況下，要建立沒有協調的助理代理程式，您可以覆寫 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.AssistantAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

### User Proxy Agent


在最簡單的情況下，要建立沒有協調的使用者代理代理程式，您可以覆寫 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.UserProxyAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

### Reasoning Agent


在最簡單的情況下，要建立沒有協調的推理代理程式，您可以覆寫 [`AG2Agent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AG2Agent.md.txt) 的 `runnable_builder`。

```python
from vertexai import agent_engines

def runnable_builder(**kwargs):
    from autogen import agentchat

    return agentchat.ReasoningAgent(**kwargs)

agent = agent_engines.AG2Agent(
    model=model,
    runnable_name=runnable_name,
    runnable_builder=runnable_builder,
)
```

## 後續步驟

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


依據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

Guide

### [使用 AG2 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt)


搭配 Agent Platform Runtime 使用 AG2 代理程式。

Guide

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

Troubleshooting

### [排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


瞭解如何解決建立自訂代理程式時的常見錯誤。

Resource

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
