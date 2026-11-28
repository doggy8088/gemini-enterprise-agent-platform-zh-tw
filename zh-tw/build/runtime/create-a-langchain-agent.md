---
title: "建立 LangChain 代理程式"
original_title: "Create a LangChain Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent"
lastmod: "2026-11-20T00:25:30+00:00"
---

Agent Runtime 讓您使用框架專屬的 LangChain 範本來開發與部署代理程式。透過使用 `Agent Platform SDK` 中的 `LangchainAgent` 類別，您可以建立能執行複雜工作並與外部工具整合的代理程式。

<br />

本文件說明如何開發 LangChain 代理程式，包括定義
模型、為其配備用於擷取匯率等動作的工具，
以及管理聊天記錄。

如需管理已部署代理程式的詳細資訊，請參閱
[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

## 開始之前

請依照[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)中的步驟，
確認您的環境已設定完成。

## 定義並設定模型

指定您要使用的模型：

```python
model = "gemini-3.5-flash"
```

選用：設定模型的安全設定。如需進一步了解
Gemini 中安全設定的可用選項，請參閱[設定安全
屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters)。以下
範例說明如何設定安全設定：

```python
from langchain_google_vertexai import HarmBlockThreshold, HarmCategory

safety_settings = {
    HarmCategory.HARM_CATEGORY_UNSPECIFIED: HarmBlockThreshold.BLOCK_NONE,
    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
}
```

選用：以下列方式指定[模型
參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding#set_model_parameters)：

```python
model_kwargs = {
    # temperature (float): The sampling temperature controls the degree of
    # randomness in token selection.
    "temperature": 0.28,
    # max_output_tokens (int): The token limit determines the maximum amount of
    # text output from one prompt.
    "max_output_tokens": 1000,
    # top_p (float): Tokens are selected from most probable to least until
    # the sum of their probabilities equals the top-p value.
    "top_p": 0.95,
    # top_k (int): The next token is selected from among the top-k most
    # probable tokens. This is not supported by all model versions. See
    # https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/image-understanding#valid_parameter_values
    # for details.
    "top_k": None,
    # safety_settings (Dict[HarmCategory, HarmBlockThreshold]): The safety
    # settings to use for generating content.
    # (you must create your safety settings using the previous step first).
    "safety_settings": safety_settings,
}
```

使用模型設定建立一個
[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt)：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

如果您是在互動式環境（例如終端機或
Colab 筆記本）中執行，您可以執行一次查詢作為中途測試
步驟：

```python
response = agent.query(input="What is the exchange rate from US dollars to SEK today?")

print(response)
```

回應是一個 Python 字典，類似於以下範例：

```python
{"input": "What is the exchange rate from US dollars to Swedish currency?",
 "output": """I cannot provide the live exchange rate from US dollars to Swedish currency (Swedish krona, SEK).

**Here's why:**

* **Exchange rates constantly fluctuate.** Factors like global economics, interest rates, and political events cause
  these changes throughout the day.
* **Providing inaccurate information would be misleading.**

**How to find the current exchange rate:**

1. **Use a reliable online converter:** Many websites specialize in live exchange rates. Some popular options include:
   * Google Finance (google.com/finance)
   * XE.com
   * Bank websites (like Bank of America, Chase, etc.)
2. **Contact your bank or financial institution:** They can give you the exact exchange rate they are using.

Remember to factor in any fees or commissions when exchanging currency.
"""}
```

> [!NOTE]
> **注意：**回應顯示代理程式無法提供匯率。當代理程式[配備了匯率工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#define-function)後，它會執行[函式
> 呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)來使用該工具，並提供更好的回應。

### 選用：進階自訂

[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 範本預設使用 [`ChatVertexAI`](https://python.langchain.com/v0.2/docs/integrations/chat/google_vertex_ai_palm/)，因為它能存取 Google Cloud 中所有可用的
基礎模型。如需使用無法透過 `ChatVertexAI` 取得的
模型，您可以指定 `model_builder=` 引數，
並提供一個具備下列簽章的 Python 函式：

```python
from typing import Optional

def model_builder(
    *,
    model_name: str,                      # Required. The name of the model
    model_kwargs: Optional[dict] = None,  # Optional. The model keyword arguments.
    **kwargs,                             # Optional. The remaining keyword arguments to be ignored.
):
```

如需 LangChain 支援的聊天模型及其功能清單，請參閱
[Chat Models](https://python.langchain.com/v0.2/docs/integrations/chat/)。
`model=` 與 `model_kwargs=` 的支援值集合因
各聊天模型而異，因此您必須參閱其對應文件以了解
詳細資訊。

### ChatVertexAI


預設安裝。

當您省略 `model_builder`
引數時，它會用於 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中，例如

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

### ChatAnthropic


首先，依照其[文件](https://python.langchain.com/v0.2/docs/integrations/chat/anthropic/)
設定帳戶並安裝套件。

接著，定義一個回傳 `ChatAnthropic` 的 `model_builder`：

```python
def model_builder(*, model_name: str, model_kwargs = None, **kwargs):
    from langchain_anthropic import ChatAnthropic
    return ChatAnthropic(model_name=model_name, **model_kwargs)
```

最後，在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中以下列程式碼使用它：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model="claude-3-opus-20240229",                       # Required.
    model_builder=model_builder,                          # Required.
    model_kwargs={
        "api_key": "ANTHROPIC_API_KEY",  # Required.
        "temperature": 0.28,                              # Optional.
        "max_tokens": 1000,                               # Optional.
    },
)
```

### ChatOpenAI


您可以將 `ChatOpenAI` 搭配 Gemini 的 [ChatCompletions API](https://docs.ag2.ai/latest/docs/user-guide/models/google-vertexai/#use-gemini-via-the-openai-library-in-ag2) 使用。

首先，依照其[文件](https://python.langchain.com/v0.2/docs/integrations/chat/openai/)
安裝套件。

接著，定義一個回傳 `ChatOpenAI` 的 `model_builder`：

```python
def model_builder(
    *,
    model_name: str,
    model_kwargs = None,
    project: str,   # Specified via vertexai.init
    location: str,  # Specified via vertexai.init
    **kwargs,
):
    import google.auth
    from langchain_openai import ChatOpenAI

    # Note: the credential lives for 1 hour by default.
    # After expiration, it must be refreshed.
    creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    auth_req = google.auth.transport.requests.Request()
    creds.refresh(auth_req)

    if model_kwargs is None:
        model_kwargs = {}

    endpoint = f"https://{location}-aiplatform.googleapis.com"
    base_url = f'{endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

    return ChatOpenAI(
        model=model_name,
        base_url=base_url,
        api_key=creds.token,
        **model_kwargs,
    )
```

最後，在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中以下列程式碼使用它：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas"
    model_builder=model_builder,        # Required.
    model_kwargs={
        "temperature": 0,               # Optional.
        "max_retries": 2,               # Optional.
    },
)
```

## 定義並使用工具

定義模型後，下一步是定義模型用於推理的工具。工具可以是 [LangChain
工具](https://python.langchain.com/docs/concepts/tools/) 或 Python 函式。
您也可以[將已定義的 Python 函式轉換為 LangChain
Tool](https://python.langchain.com/docs/how_to/custom_tools/)。

定義函式時，務必加入完整且
清楚描述函式參數、函式功能，以及函式
回傳內容的註解。模型會使用這些資訊來判斷該
使用哪個函式。您也必須在本機測試函式，確認它能
正常運作。

使用下列程式碼定義一個回傳匯率的函式：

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

如需在代理程式中使用函式前先測試它，請執行下列指令：

```python
get_exchange_rate(currency_from="USD", currency_to="SEK")
```

回應應類似以下內容：

```python
{'amount': 1.0, 'base': 'USD', 'date': '2024-02-22', 'rates': {'SEK': 10.3043}}
```

如需在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中使用該工具，您要將它加入
`tools=` 引數底下的工具清單中：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    model_kwargs=model_kwargs,  # Optional.
)
```

您可以對代理程式執行測試查詢，在本機測試它。執行
下列指令，使用美元與瑞典克朗在本機測試代理程式：

```python
response = agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?"
)
```

回應是一個字典，類似於以下內容：

```python
{"input": "What is the exchange rate from US dollars to Swedish currency?",
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 選用：多個工具

[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt)
的工具可以用其他方式定義與實例化。

### 接地工具（Grounding Tool）


首先，匯入 `generate_models` 套件並建立工具

```python
from vertexai.generative_models import grounding, Tool

grounded_search_tool = Tool.from_google_search_retrieval(
    grounding.GoogleSearchRetrieval()
)
```

接著，在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中使用該工具：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,
    tools=[grounded_search_tool],
)
agent.query(input="When is the next total solar eclipse in US?")
```

回應是一個字典，類似於以下內容：

```python
{"input": "When is the next total solar eclipse in US?",
 "output": """The next total solar eclipse in the U.S. will be on August 23, 2044.
 This eclipse will be visible from three states: Montana, North Dakota, and
 South Dakota. The path of totality will begin in Greenland, travel through
 Canada, and end around sunset in the United States."""}
```

如需詳細資訊，請參閱[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)。

### LangChain Tool


首先，安裝定義該工具的套件。

```bash
pip install langchain-google-community
```

接著，匯入套件並建立工具。

```python
from langchain_google_community import VertexAISearchRetriever
from langchain.tools.retriever import create_retriever_tool

retriever = VertexAISearchRetriever(
    project_id="PROJECT_ID",
    data_store_id="DATA_STORE_ID",
    location_id="DATA_STORE_LOCATION_ID",
    engine_data_type=1,
    max_documents=10,
)
movie_search_tool = create_retriever_tool(
    retriever=retriever,
    name="search_movies",
    description="Searches information about movies.",
)
```

最後，在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中使用該工具：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,
    tools=[movie_search_tool],
)
response = agent.query(
    input="List some sci-fi movies from the 1990s",
)
```

它應回傳類似以下的回應

```python
{"input": "List some sci-fi movies from the 1990s",
 "output": """Here are some sci-fi movies from the 1990s:
    * The Matrix (1999): A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.
    * Star Wars: Episode I - The Phantom Menace (1999): Two Jedi Knights escape a hostile blockade to find a queen and her protector, and come across a young boy [...]
    * Men in Black (1997): A police officer joins a secret organization that monitors extraterrestrial interactions on Earth.
    [...]
 """}
```

如需查看完整範例，請參閱[筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_vertex_ai_search_rag_agent.ipynb)。

如需 LangChain 中可用工具的更多範例，請參閱 [Google Tools](https://python.langchain.com/v0.2/docs/integrations/platforms/google/#tools)。

### Agent Platform Extension


首先，匯入 extensions 套件並建立工具

```python
from typing import Optional

def generate_and_execute_code(
    query: str,
    files: Optional[list[str]] = None,
    file_gcs_uris: Optional[list[str]] = None,
) -> str:
    """Get the results of a natural language query by generating and executing
    a code snippet.

    Example queries: "Find the max in [1, 2, 5]" or "Plot average sales by
    year (from data.csv)". Only one of `file_gcs_uris` and `files` field
    should be provided.

    Args:
        query:
            The natural language query to generate and execute.
        file_gcs_uris:
            Optional. URIs of input files to use when executing the code
            snippet. For example, ["gs://input-bucket/data.csv"].
        files:
            Optional. Input files to use when executing the generated code.
            If specified, the file contents are expected be base64-encoded.
            For example: [{"name": "data.csv", "contents": "aXRlbTEsaXRlbTI="}].
    Returns:
        The results of the query.
    """
    operation_params = {"query": query}
    if files:
        operation_params["files"] = files
    if file_gcs_uris:
        operation_params["file_gcs_uris"] = file_gcs_uris

    from vertexai.preview import extensions

    # If you have an existing extension instance, you can get it here
    # i.e. code_interpreter = extensions.Extension(resource_name).
    code_interpreter = extensions.Extension.from_hub("code_interpreter")
    return extensions.Extension.from_hub("code_interpreter").execute(
        operation_id="generate_and_execute",
        operation_params=operation_params,
    )
```

接著，在 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中使用該工具：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,
    tools=[generate_and_execute_code],
)
agent.query(
    input="""Using the data below, construct a bar chart that includes only the height values with different colors for the bars:

    tree_heights_prices = {
      \"Pine\": {\"height\": 100, \"price\": 100},
      \"Oak\": {\"height\": 65, \"price\": 135},
      \"Birch\": {\"height\": 45, \"price\": 80},
      \"Redwood\": {\"height\": 200, \"price\": 200},
      \"Fir\": {\"height\": 180, \"price\": 162},
    }
    """
)
```

它應回傳類似以下的內容：

````python
{"input": """Using the data below, construct a bar chart that includes only the height values with different colors for the bars:

 tree_heights_prices = {
    \"Pine\": {\"height\": 100, \"price\": 100},
    \"Oak\": {\"height\": 65, \"price\": 135},
    \"Birch\": {\"height\": 45, \"price\": 80},
    \"Redwood\": {\"height\": 200, \"price\": 200},
    \"Fir\": {\"height\": 180, \"price\": 162},
 }
 """,
 "output": """Here's the generated bar chart:
 ```python
 import matplotlib.pyplot as plt

 tree_heights_prices = {
    "Pine": {"height": 100, "price": 100},
    "Oak": {"height": 65, "price": 135},
    "Birch": {"height": 45, "price": 80},
    "Redwood": {"height": 200, "price": 200},
    "Fir": {"height": 180, "price": 162},
 }

 heights = [tree["height"] for tree in tree_heights_prices.values()]
 names = list(tree_heights_prices.keys())

 plt.bar(names, heights, color=['red', 'green', 'blue', 'purple', 'orange'])
 plt.xlabel('Tree Species')
 plt.ylabel('Height')
 plt.title('Tree Heights')
 plt.show()
 ```
 """}
````

為了讓您已部署的代理程式能存取 Code Interpreter 擴充功能，您必須
將 Agent Platform User 角色（`roles/aiplatform.user`）加入 AI
Platform Reasoning Engine Service Agent 服務帳戶。如需
詳細資訊，請參閱[管理
存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#roles)。

您可以在
[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 中使用您建立的所有（或部分）工具：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,
    tools=[
        get_exchange_rate,         # Optional (Python function)
        grounded_search_tool,      # Optional (Grounding Tool)
        movie_search_tool,         # Optional (Langchain Tool)
        generate_and_execute_code, # Optional (Vertex Extension)
    ],
)

agent.query(input="When is the next total solar eclipse in US?")
```

### 選用：工具設定

使用 Gemini 時，您可以對工具的使用方式加上限制。例如，
您可以強制模型只能產生函式呼叫（「強制函式呼叫」），而不是允許它產生自然語言回應。

```python
from vertexai import agent_engines
from vertexai.preview.generative_models import ToolConfig

agent = agent_engines.LangchainAgent(
    model="gemini-3.5-flash",
    tools=[search_arxiv, get_exchange_rate],
    model_tool_kwargs={
        "tool_config": {  # Specify the tool configuration here.
            "function_calling_config": {
                "mode": ToolConfig.FunctionCallingConfig.Mode.ANY,
                "allowed_function_names": ["search_arxiv", "get_exchange_rate"],
            },
        },
    },
)

agent.query(
    input="Explain the Schrodinger equation in a few sentences",
)
```

如需詳細資訊，請參閱[工具
設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#tool-config)。

## 儲存聊天記錄

如需追蹤聊天訊息並將其附加至資料庫，請定義一個
`get_session_history` 函式，並在建立代理程式時傳入。此
函式應接收一個 `session_id`，並回傳一個 `BaseChatMessageHistory`
物件。

- `session_id` 是這些輸入訊息所屬工作階段的識別碼。這讓您能同時維持多個對話。
- `BaseChatMessageHistory` 是可載入與儲存訊息物件的類別所用的介面。

### 設定資料庫

如需 LangChain 中支援的 Google `ChatMessageHistory` 提供者清單，請參閱
[Memory](https://python.langchain.com/docs/integrations/providers/google/#memory)。

首先，依照 LangChain 的文件安裝並使用相關套件，設定您選擇的資料庫（例如 Firestore、Bigtable 或 Spanner）：

- [Firestore（原生模式）](https://python.langchain.com/docs/integrations/memory/google_firestore/)
- [Bigtable](https://python.langchain.com/docs/integrations/memory/google_bigtable/)
- [Spanner](https://python.langchain.com/docs/integrations/memory/google_spanner/)

接著，依下列方式定義 `get_session_history` 函式：

### Firestore（原生模式）

```python
def get_session_history(session_id: str):
    from langchain_google_firestore import FirestoreChatMessageHistory
    from google.cloud import firestore

    client = firestore.Client(project="PROJECT_ID")
    return FirestoreChatMessageHistory(
        client=client,
        session_id=session_id,
        collection="TABLE_NAME",
        encode_message=False,
    )
```

### Bigtable

```python
def get_session_history(session_id: str):
    from langchain_google_bigtable import BigtableChatMessageHistory

    return BigtableChatMessageHistory(
        instance_id="INSTANCE_ID",
        table_id="TABLE_NAME",
        session_id=session_id,
    )
```

### Spanner

```python
def get_session_history(session_id: str):
    from langchain_google_spanner import SpannerChatMessageHistory

    return SpannerChatMessageHistory(
        instance_id="INSTANCE_ID",
        database_id="DATABASE_ID",
        table_name="TABLE_NAME",
        session_id=session_id,
    )
```

最後，建立代理程式並將其以 `chat_history` 傳入：

```python
from vertexai import agent_engines

agent = agent_engines.LangchainAgent(
    model=model,
    chat_history=get_session_history,  # <- new
)
```

查詢代理程式時，請務必傳入 `session_id`，讓代理程式能「記住」過去的問題與答案：

```python
agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?",
    config={"configurable": {"session_id": "SESSION_ID"}},
)
```

您可以確認後續查詢會保留該工作階段的記憶：

```python
response = agent.query(
    input="How much is 100 USD?",
    config={"configurable": {"session_id": "SESSION_ID"}},
)

print(response)
```

## 自訂提示詞範本

提示詞範本有助於將使用者輸入轉換為給模型的指示，
並用於引導模型的回應，協助它理解上下文並
產生相關且連貫的語言輸出。如需詳細資訊，請參閱
[ChatPromptTemplates](https://python.langchain.com/v0.2/docs/concepts/#chatprompttemplates)。

預設提示詞範本依序組織為下列區段。

| 區段 | 說明 |
|---|---|
| 選用：系統指示 | 適用於所有查詢的代理程式指示。 |
| 選用：聊天記錄 | 對應過去工作階段聊天記錄的訊息。 |
| 使用者輸入 | 來自使用者、待代理程式回應的查詢。 |
| Agent Scratchpad | 代理程式在使用工具並進行推理以形成給使用者的回應時所建立的訊息（例如透過函式呼叫）。 |

如果您建立代理程式時未
指定自己的提示詞範本，系統會產生預設提示詞範本，其完整內容如下：

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents.format_scratchpad.tools import format_to_tool_messages

prompt_template = {
    "user_input": lambda x: x["input"],
    "history": lambda x: x["history"],
    "agent_scratchpad": lambda x: format_to_tool_messages(x["intermediate_steps"]),
} | ChatPromptTemplate.from_messages([
    ("system", "{system_instruction}"),
    ("placeholder", "{history}"),
    ("user", "{user_input}"),
    ("placeholder", "{agent_scratchpad}"),
])
```

在下列範例中，當您實例化代理程式時，
您是隱含地使用完整的提示詞範本：

```python
from vertexai import agent_engines

system_instruction = "I help look up the rate between currencies"

agent = agent_engines.LangchainAgent(
    model=model,
    system_instruction=system_instruction,
    chat_history=get_session_history,
    tools=[get_exchange_rate],
)
```

您可以用自己的提示詞範本覆寫預設提示詞範本，並
在建構代理程式時使用它，例如：

```python

from vertexai import agent_engines

custom_prompt_template = {
    "user_input": lambda x: x["input"],
    "history": lambda x: x["history"],
    "agent_scratchpad": lambda x: format_to_tool_messages(x["intermediate_steps"]),
} | ChatPromptTemplate.from_messages([
    ("placeholder", "{history}"),
    ("user", "{user_input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = agent_engines.LangchainAgent(
    model=model,
    prompt=custom_prompt_template,
    chat_history=get_session_history,
    tools=[get_exchange_rate],
)

agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?",
    config={"configurable": {"session_id": "SESSION_ID"}},
)
```

## 自訂協調（orchestration）

所有 LangChain 元件都實作了 [Runnable
介面](https://python.langchain.com/v0.2/docs/concepts/#runnable-interface)，
為協調提供輸入與輸出結構定義。
[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt)
類別需要建構一個 runnable，才能回應查詢。依預設，
[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt)
會透過[將模型與
工具綁定](https://python.langchain.com/v0.2/docs/how_to/tool_calling)來建構這樣的 runnable，並使用一個
[`AgentExecutor`](https://api.python.langchain.com/en/latest/agents/langchain.agents.agent.AgentExecutor.html)；
若[已啟用聊天記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#chat-history)，該 `AgentExecutor` 會被包裝進
[`RunnableWithMessageHistory`](https://api.python.langchain.com/en/latest/runnables/langchain_core.runnables.history.RunnableWithMessageHistory.html) 中。

如果您打算（i）實作一個執行確定性步驟集合的
代理程式（而非進行開放式推理），或（ii）以類似 ReAct 的方式提示代理程式，
為其執行的每個步驟註解其背後的思考，您可能會想自訂協調邏輯。為此，您
必須在建立
[`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt)
時，指定 `runnable_builder=` 引數並提供一個具備下列簽章的 Python 函式，以覆寫預設的 runnable：

```python
from typing import Optional
from langchain_core.language_models import BaseLanguageModel

def runnable_builder(
    model: BaseLanguageModel,
    *,
    system_instruction: Optional[str] = None,
    prompt: Optional["RunnableSerializable"] = None,
    tools: Optional[Sequence["_ToolLike"]] = None,
    chat_history: Optional["GetSessionHistoryCallable"] = None,
    model_tool_kwargs: Optional[Mapping[str, Any]] = None,
    agent_executor_kwargs: Optional[Mapping[str, Any]] = None,
    runnable_kwargs: Optional[Mapping[str, Any]] = None,
    **kwargs,
):
```

其中

- `model` 對應從 `model_builder` 回傳的聊天模型（請參閱[定義並設定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#custom-model)）、
- `tools` 與 `model_tool_kwargs` 對應要使用的工具與設定（請參閱[定義並使用工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#define-function)）、
- `chat_history` 對應儲存聊天訊息的資料庫（請參閱[儲存聊天記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#chat-history)）、
- `system_instruction` 與 `prompt` 對應提示詞設定（請參閱[自訂提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#prompt-template)）、
- `agent_executor_kwargs` 與 `runnable_kwargs` 是您可用於自訂待建構 runnable 的關鍵字引數。

這提供了自訂協調邏輯的不同選項。

### ChatModel

在最簡單的情況下，如需建立一個沒有協調邏輯的代理程式，您可以
覆寫 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 的 `runnable_builder`，使其直接回傳 `model`。

```python
from vertexai import agent_engines
from langchain_core.language_models import BaseLanguageModel

def llm_builder(model: BaseLanguageModel, **kwargs):
    return model

agent = agent_engines.LangchainAgent(
    model=model,
    runnable_builder=llm_builder,
)
```

### ReAct


如需以您自己的 ReAct 代理程式（依據您自己的 `prompt`，請參閱[自訂提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt#prompt-template)）覆寫預設的[工具呼叫行為](https://python.langchain.com/v0.1/docs/modules/model_io/chat/function_calling/)，
您需要覆寫 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 的 `runnable_builder`。

```python
from typing import Sequence
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from langchain_core.tools import BaseTool
from langchain import hub

from vertexai import agent_engines

def react_builder(
    model: BaseLanguageModel,
    *,
    tools: Sequence[BaseTool],
    prompt: BasePromptTemplate,
    agent_executor_kwargs = None,
    **kwargs,
):
    from langchain.agents.react.agent import create_react_agent
    from langchain.agents import AgentExecutor

    agent = create_react_agent(model, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, **agent_executor_kwargs)

agent = agent_engines.LangchainAgent(
    model=model,
    tools=[get_exchange_rate],
    prompt=hub.pull("hwchase17/react"),
    agent_executor_kwargs={"verbose": True}, # Optional. For illustration.
    runnable_builder=react_builder,
)
```

### LCEL 語法

如需使用 LangChain Expression Language（LCEL）建構下列圖形，

       Input
       /   \
     Pros  Cons
       \   /
      Summary

您需要覆寫 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 的 `runnable_builder`：

```python
from vertexai import agent_engines

def lcel_builder(*, model, **kwargs):
    from operator import itemgetter
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.runnables import RunnablePassthrough
    from langchain_core.output_parsers import StrOutputParser

    output_parser = StrOutputParser()

    planner = ChatPromptTemplate.from_template(
        "Generate an argument about: {input}"
    ) | model | output_parser | {"argument": RunnablePassthrough()}

    pros = ChatPromptTemplate.from_template(
        "List the positive aspects of {argument}"
    ) | model | output_parser

    cons = ChatPromptTemplate.from_template(
        "List the negative aspects of {argument}"
    ) | model | output_parser

    final_responder = ChatPromptTemplate.from_template(
        "Argument:{argument}\nPros:\n{pros}\n\nCons:\n{cons}\n"
        "Generate a final response given the critique",
    ) | model | output_parser

    return planner | {
        "pros": pros,
        "cons": cons,
        "argument": itemgetter("argument"),
    } | final_responder

agent = agent_engines.LangchainAgent(
    model=model,
    runnable_builder=lcel_builder,
)
```

### LangGraph

如需使用 [LangGraph](https://langchain-ai.github.io/langgraph/) 建構下列圖形：

       Input
       /   \
     Pros  Cons
       \   /
      Summary

您需要覆寫 [`LangchainAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.LangchainAgent.md.txt) 的 `runnable_builder`：

```python
from vertexai import agent_engines

def langgraph_builder(*, model, **kwargs):
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langgraph.graph import END, MessageGraph

    output_parser = StrOutputParser()

    planner = ChatPromptTemplate.from_template(
        "Generate an argument about: {input}"
    ) | model | output_parser

    pros = ChatPromptTemplate.from_template(
        "List the positive aspects of {input}"
    ) | model | output_parser

    cons = ChatPromptTemplate.from_template(
        "List the negative aspects of {input}"
    ) | model | output_parser

    summary = ChatPromptTemplate.from_template(
        "Input:{input}\nGenerate a final response given the critique",
    ) | model | output_parser

    builder = MessageGraph()
    builder.add_node("planner", planner)
    builder.add_node("pros", pros)
    builder.add_node("cons", cons)
    builder.add_node("summary", summary)

    builder.add_edge("planner", "pros")
    builder.add_edge("planner", "cons")
    builder.add_edge("pros", "summary")
    builder.add_edge("cons", "summary")
    builder.add_edge("summary", END)
    builder.set_entry_point("planner")
    return builder.compile()

agent = agent_engines.LangchainAgent(
    model=model,
    runnable_builder=langgraph_builder,
)

# Example query
agent.query(input={"role": "user", "content": "scrum methodology"})
```

## 後續步驟

指南

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


了解依據您的開發需求，在 Agent Platform Runtime 上部署代理程式的五種方式。

指南

### [使用 LangChain 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt)


搭配 Agent Platform Runtime 使用 LangChain 代理程式。

指南

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署一個基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

疑難排解

### [疑難排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


了解如何解決建立自訂代理程式時的常見錯誤。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
