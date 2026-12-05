---
title: "建立自訂代理程式"
original_title: "Create a Custom Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent"
lastmod: "2026-12-04T00:47:36+00:00"
---

使用 Agent Runtime 開發自訂代理程式時，您會將代理程式的邏輯與功能定義為一個 Python 類別。這種以類別為基礎的做法讓您能靈活整合任何與 Python 相容的程式庫或服務，同時由 Agent Platform 負責代理程式執行個體的部署、擴展與管理。

<br />

下列步驟說明如何建立自訂範本，以實例化可部署在 Agent Platform 上的
代理程式：

1. [基本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#basic-example)
2. 選用：[串流回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#streaming-responses)
3. 選用：[註冊自訂方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#custom-methods)
4. 選用：[提供型別註解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#type-annotations)
5. 選用：[將追蹤傳送至 Cloud Trace](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#tracing)
6. 選用：[使用環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#environment-variables)
7. 選用：[與 Secret Manager 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#secret-manager)
8. 選用：[處理憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#handling-credentials)
9. 選用：[處理錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#handling-errors)

## 基本範例

以下 Python 類別是一個基本範例，作為實例化可部署在 Agent Platform 上的代理程式的範本（您可以為
`CLASS_NAME` 變數指定例如 `MyAgent` 的值）：

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
        location: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.location = location

    def set_up(self):
        import vertexai
        from langchain_google_vertexai import ChatVertexAI
        from langgraph.prebuilt import create_react_agent

        vertexai.init(project=self.project, location=self.location)

        model = ChatVertexAI(model_name=self.model_name)
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        return self.graph.invoke(**kwargs)
```

### 部署考量

撰寫 Python 類別時，以下三個方法很重要：

1. `__init__()`：
   - 此方法僅用於代理程式的設定參數。例如，您可以用此方法收集模型參數與[安全屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)，作為使用者的輸入引數。您也可以用此方法收集專案 ID、地區、應用程式憑證與 API 金鑰等參數。
   - 建構函式回傳的物件必須可被「pickle」（可序列化），才能部署到 Agent Runtime。因此，您應在 `.set_up` 方法中初始化服務用戶端並建立與資料庫的連線，而不要在 `__init__` 方法中進行。
   - 此方法為選用。若未指定，Agent Runtime 會使用該類別的預設 Python 建構函式。
2. `set_up()`：
   - 您必須用此方法定義代理程式的初始化邏輯。例如，您可以用此方法建立與資料庫或相依服務的連線、匯入相依套件，或預先計算用於處理查詢的資料。
   - 此方法為選用。若未指定，Agent Runtime 會假設代理程式在處理使用者查詢前，不需要呼叫 `.set_up` 方法。
3. `query()` / `stream_query()`：
   - 使用 `query()` 以單一結果回傳完整回應。
   - 使用 `stream_query()` 在回應產生時分塊回傳，實現串流體驗。`stream_query` 方法必須回傳可迭代物件（例如產生器），才能啟用串流。
   - 如果您想同時支援單一回應與串流互動，可以同時實作這兩個方法。
   - 您應為此方法撰寫清楚的 docstring，說明其功能、記錄其屬性，並為其輸入提供型別註解。避免在 `query` 與 `stream_query` 方法中使用可變引數。

### 在本機實例化代理程式

您可以使用下列程式碼建立代理程式的本機執行個體：

```python
agent = CLASS_NAME(
    model=model,  # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

### 測試 `query` 方法

您可以將查詢傳送至本機執行個體來測試代理程式：

```python
response = agent.query(
    input="What is the exchange rate from US dollars to Swedish currency?"
)

print(response)
```

回應是一個字典，類似於以下內容：

```python
{"input": "What is the exchange rate from US dollars to Swedish currency?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

## 以非同步方式查詢

如需以非同步方式回應查詢，您可以定義一個回傳 [Python Coroutine](https://peps.python.org/pep-0492/) 的方法（例如 `async_query`）。舉例來說，
下列範本擴充了基本範例，使其能以非同步方式回應，
且可部署在 Agent Platform 上：

```python
class AsyncAgent(CLASS_NAME):

    async def async_query(self, **kwargs):
        from langchain.load.dump import dumpd

        for chunk in self.graph.ainvoke(**kwargs):
            yield dumpd(chunk)

agent = AsyncAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

### 測試 `async_query` 方法

您可以呼叫 `async_query` 方法，在本機測試代理程式。以下為
範例：

```python
response = await agent.async_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
)
print(response)
```

回應是一個字典，類似於以下內容：

```python
{"input": "What is the exchange rate from US dollars to Swedish currency?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

## 串流回應

如需將回應串流至查詢，您可以定義一個名為 `stream_query`
的方法，逐一產生（yield）回應。舉例來說，下列範本擴充了基本
範例，使其能串流回應，且可部署在 Agent Platform 上：

```python
from typing import Iterable

class StreamingAgent(CLASS_NAME):

    def stream_query(self, **kwargs) -> Iterable:
        from langchain.load.dump import dumpd

        for chunk in self.graph.stream(**kwargs):
            yield dumpd(chunk)

agent = StreamingAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

使用串流 API 時，請留意以下幾個重點：

- **逾時上限**：串流回應的逾時上限為 15 分鐘。如果您的代理程式需要更長的處理時間，請考慮將工作拆分為較小的區塊。
- **串流模型與鏈**：LangChain 的 Runnable 介面[支援
  串流](https://python.langchain.com/docs/how_to/lcel_cheatsheet/#stream-a-runnable)，因此您不僅可以串流代理程式的回應，也可以串流模型與鏈的回應。
- **LangChain 相容性**：請注意，目前尚不支援 LangChain 的 `astream_event` 方法等非同步方法。
- **節流內容產生速度**：如果您遇到背壓（backpressure）問題（即生產者產生資料的速度快於消費者處理的速度），您應節流內容產生的速率。這有助於防止緩衝區溢位，並確保流暢的串流體驗。

### 測試 `stream_query` 方法

您可以呼叫 `stream_query` 方法並逐一迭代結果，
在本機測試串流查詢。以下為範例：

```python
import pprint

for chunk in agent.stream_query(
    input="What is the exchange rate from US dollars to Swedish currency?"
):
    # Use pprint with depth=1 for a more concise, high-level view of the
    # streamed output.
    # To see the full content of the chunk, use:
    # print(chunk)
    pprint.pprint(chunk, depth=1)
```

這段程式碼會在回應產生時，逐一印出回應的每個區塊。輸出
可能類似以下內容：

```bash
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...],
 'output': 'The exchange rate from US dollars to Swedish currency is 1 USD to '
           '10.5751 SEK. \n'}
```

在此範例中，每個區塊包含回應的不同資訊，
例如代理程式採取的動作、交換的訊息，以及最終
輸出。

## 以非同步方式串流回應

如需以非同步方式串流回應，您可以定義一個回傳[非同步
產生器](https://peps.python.org/pep-0525/)的方法（例如
`async_stream_query`）。舉例來說，下列
範本擴充了基本範例，使其能以非同步方式串流回應，且
可部署在 Agent Platform 上：

```python
class AsyncStreamingAgent(CLASS_NAME):

    async def async_stream_query(self, **kwargs):
        from langchain.load.dump import dumpd

        for chunk in self.graph.astream(**kwargs):
            yield dumpd(chunk)

agent = AsyncStreamingAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    project="PROJECT_ID",
    location="LOCATION",
)
agent.set_up()
```

### 測試 `async_stream_query` 方法

與測試[串流查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-stream-query)的程式碼類似，您可以
呼叫 `async_stream_query` 方法並逐一迭代結果，在本機測試代理程式。以下為範例：

```python
import pprint

async for chunk in agent.async_stream_query(
    input="What is the exchange rate from US dollars to Swedish currency?"
):
    # Use pprint with depth=1 for a more concise, high-level view of the
    # streamed output.
    # To see the full content of the chunk, use:
    # print(chunk)
    pprint.pprint(chunk, depth=1)
```

這段程式碼會在回應產生時，逐一印出回應的每個區塊。輸出
可能類似以下內容：

```bash
{'actions': [...], 'messages': [...]}
{'messages': [...], 'steps': [...]}
{'messages': [...],
 'output': 'The exchange rate from US dollars to Swedish currency is 1 USD to '
           '10.5751 SEK. \n'}
```

## 註冊自訂方法

依預設，`query` 與 `stream_query` 方法會註冊為已部署代理程式中的
操作。您可以覆寫預設行為，並使用 `register_operations` 方法定義要註冊的操作集合。
操作可以註冊為標準（以空字串
`""` 表示）或串流（`"stream"`）執行模式。

如需註冊多個操作，您可以定義一個名為
`register_operations` 的方法，列出代理程式部署後要提供給使用者的方法。在下列範例程式碼中，`register_operations`
方法會讓已部署的代理程式將 `query` 與 `get_state` 註冊為
同步執行的操作，並將 `stream_query` 與 `get_state_history` 註冊為
串流回應的操作：

```python
from typing import Iterable

class CustomAgent(StreamingAgent):

    def get_state(self) -> dict: # new synchronous method
        return self.graph.get_state(**kwargs)._asdict()

    def get_state_history(self) -> Iterable: # new streaming operation
        for state_snapshot in self.graph.get_state_history(**kwargs):
            yield state_snapshot._asdict()

    def register_operations(self):
        return {
            # The list of synchronous operations to be registered
            "": ["query", "get_state"],
            # The list of streaming operations to be registered
            "stream": ["stream_query", "get_state_history"],
        }
```

> [!NOTE]
> **注意：**您不需要同時為標準與串流操作註冊方法。例如，若只想支援標準操作，您可以在 `register_operations` 方法中回傳 `{"": ["query", "get_state"]}`，而無需為 `"stream"` 指定對應的方法清單。

您可以直接在代理程式的本機執行個體上呼叫自訂方法來測試它們，
方式與測試 [`query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-query) 與
[`stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-stream-query) 方法類似。

## 提供型別註解

您可以使用型別註解，指定代理程式方法的預期輸入與輸出型別。代理程式部署後，其支援操作的輸入與輸出僅支援可 JSON 序列化的型別。輸入與輸出的結構定義（schema）可以使用 `TypedDict` 或 Pydantic
模型來註解。

在下列範例中，我們將輸入註解為 `TypedDict`，並將
`.get_state` 的原始輸出（為 `NamedTuple`）透過其 `._asdict()` 方法轉換為可序列化的
字典：

```python
from typing import Any, Dict, TypedDict

# schemas.py
class RunnableConfig(TypedDict, total=False):
    metadata: Dict[str, Any]
    configurable: Dict[str, Any]

# agents.py
class AnnotatedAgent(CLASS_NAME):

    def get_state(self, config: RunnableConfig) -> dict:
        return self.graph.get_state(config=config)._asdict()

    def register_operations(self):
        return {"": ["query", "get_state"]}
```

## 將追蹤傳送至 Cloud Trace

如需搭配支援 OpenTelemetry 的檢測程式庫，將追蹤傳送至 Cloud Trace，您可以在 `.set_up` 方法中匯入並初始化它們。對於常見的代理程式框架，您或許能使用 [Open Telemetry Google Cloud
Integration](https://docs.cloud.google.com/trace/docs/setup/python-ot)，並搭配 [OpenInference](https://arize-ai.github.io/openinference/) 或
[OpenLLMetry](https://www.traceloop.com/docs/openllmetry/tracing/without-sdk) 等檢測框架。

舉例來說，下列範本是
[基本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#basic-example)的修改版，用於將追蹤匯出至 Cloud Trace：

### OpenInference

首先，使用 `pip` 安裝[所需套件](http://pypi.org/project/openinference-instrumentation-langchain)，
執行

```bash
pip install openinference-instrumentation-langchain==0.1.34
```

接著，匯入並初始化檢測器：

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
        location: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.location = location

    def set_up(self):
        # The additional code required for tracing instrumentation.
        from opentelemetry import trace
        from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import SimpleSpanProcessor
        from openinference.instrumentation.langchain import LangChainInstrumentor
        import google.cloud.trace_v2 as cloud_trace_v2
        import google.auth

        credentials, _ = google.auth.default()

        trace.set_tracer_provider(TracerProvider())
        cloud_trace_exporter = CloudTraceSpanExporter(
            project_id=self.project,
            client=cloud_trace_v2.TraceServiceClient(
                credentials=credentials.with_quota_project(self.project),
            ),
        )
        trace.get_tracer_provider().add_span_processor(
            SimpleSpanProcessor(cloud_trace_exporter)
        )
        LangChainInstrumentor().instrument()
        # end of additional code required

        import vertexai
        from langchain_google_vertexai import ChatVertexAI
        from langgraph.prebuilt import create_react_agent

        vertexai.init(project=self.project, location=self.location)

        model = ChatVertexAI(model_name=self.model_name)
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        return self.graph.invoke(**kwargs)
```

### OpenLLMetry

首先，使用 `pip` 安裝[所需套件](http://pypi.org/project/opentelemetry-instrumentation-langchain)，
執行

```bash
pip install opentelemetry-instrumentation-langchain==0.38.10
```

接著，匯入並初始化檢測器：

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
        location: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.location = location

    def set_up(self):
        # The additional code required for tracing instrumentation.
        from opentelemetry import trace
        from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import SimpleSpanProcessor
        from opentelemetry.instrumentation.langchain import LangchainInstrumentor
        import google.cloud.trace_v2 as cloud_trace_v2
        import google.auth

        credentials, _ = google.auth.default()

        trace.set_tracer_provider(TracerProvider())
        cloud_trace_exporter = CloudTraceSpanExporter(
            project_id=self.project,
            client=cloud_trace_v2.TraceServiceClient(
                credentials=credentials.with_quota_project(self.project),
            ),
        )
        trace.get_tracer_provider().add_span_processor(
            SimpleSpanProcessor(cloud_trace_exporter)
        )
        LangchainInstrumentor().instrument()
        # end of additional code required

        import vertexai
        from langchain_google_vertexai import ChatVertexAI
        from langgraph.prebuilt import create_react_agent

        vertexai.init(project=self.project, location=self.location)

        model = ChatVertexAI(model_name=self.model_name)
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        return self.graph.invoke(**kwargs)
```

## 使用環境變數

如需設定環境變數，請確保在開發期間可透過
`os.environ` 取得它們，並在部署代理程式時遵循[定義
環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#environment-variables)中的說明。

## 與 Secret Manager 整合

如需與 Secret Manager 整合：

1. 執行下列指令，安裝[用戶端程式庫](https://docs.cloud.google.com/python/docs/reference/secretmanager)

   ```bash
   pip install google-cloud-secret-manager
   ```
2. 遵循[管理密鑰的存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets.md.txt)中的說明，將 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）針對特定密鑰，授予您代理程式隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)（並限制代理程式上的 `aiplatform.reasoningEngines.update` 權限，僅允許已授權的主體修改以其身分執行的程式碼），或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)。由於直接在執行階段呼叫 `SecretManagerServiceClient` 讀取時，會使用代理程式設定的身分執行，請避免將密鑰存取權授予共用的預設 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）：專案中有權部署或更新代理程式的任何主體，都可以讀取授予它的密鑰（即使未使用 `secret_env`）。

3. 在 `.set_up` 方法中匯入並初始化用戶端，並在需要時取得
   對應的密鑰。舉例來說，下列範本是
   [基本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#basic-example)的修改版，使用[儲存在
   Secret Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#create-secret) 中的 API 金鑰供
   `ChatAnthropic` 使用：

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str,
        tools: Sequence[Callable],
        project: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.secret_id = secret_id # <- new

    def set_up(self):
        from google.cloud import secretmanager
        from langchain_anthropic import ChatAnthropic
        from langgraph.prebuilt import create_react_agent

        # Get the API Key from Secret Manager here.
        self.secret_manager_client = secretmanager.SecretManagerServiceClient()
        secret_version = self.secret_manager_client.access_secret_version(request={
            "name": "projects/PROJECT_ID/secrets/SECRET_ID/versions/SECRET_VERSION",
        })
        # Use the API Key from Secret Manager here.
        model = ChatAnthropic(
            model_name=self.model_name,
            model_kwargs={"api_key": secret_version.payload.data.decode()},  # <- new
        )
        self.graph = create_react_agent(model, tools=self.tools)

    def query(self, **kwargs):
        return self.graph.invoke(**kwargs)
```

## 處理憑證

代理程式部署後，可能需要處理不同類型的
憑證：

1. [應用程式預設憑證（ADC）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#application-default-credentials)，通常來自服務帳戶、
2. [OAuth](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#oauth)，通常來自使用者帳戶，以及
3. [身分提供者](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#identity-provider)，用於來自外部帳戶的憑證（工作負載身分聯盟）。

### 應用程式預設憑證

```python
import google.auth

credentials, project = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
```

它可以在程式碼中以下列方式使用：

```python
from typing import Callable, Sequence

class CLASS_NAME:
    def __init__(
        self,
        model: str = "meta/llama3-405b-instruct-maas",
        tools: Sequence[Callable],
        location: str,
        project: str,
    ):
        self.model_name = model
        self.tools = tools
        self.project = project
        self.endpoint = f"https://{location}-aiplatform.googleapis.com"
        self.base_url = f'{self.endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

    def query(self, **kwargs):
        import google.auth
        from langchain_openai import ChatOpenAI
        from langgraph.prebuilt import create_react_agent

        # Note: the credential lives for 1 hour by default.
        # After expiration, it must be refreshed.
        creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
        creds.refresh(google.auth.transport.requests.Request())

        model = ChatOpenAI(
            model=self.model_name,
            base_url=self.base_url,
            api_key=creds.token,  # Use the token from the credentials here.
        )
        graph = create_react_agent(model, tools=self.tools)
        return graph.invoke(**kwargs)
```

如需詳細資訊，請參閱[應用程式預設憑證的運作方式](https://cloud.google.com/docs/authentication/application-default-credentials)。

### OAuth

使用者憑證通常是使用 [OAuth
2.0](https://developers.google.com/identity/protocols/OAuth2) 取得。

如果您有存取 token（例如來自
[`oauthlib`](https://oauthlib.readthedocs.io/en/latest/)），您可以建立一個
`google.oauth2.credentials.Credentials` 執行個體。此外，如果您取得
更新 token（refresh token），您也可以指定更新 token 與 token URI，讓
憑證能自動重新整理：

```python
credentials = google.oauth2.credentials.Credentials(
    token="ACCESS_TOKEN",
    refresh_token="REFRESH_TOKEN",  # Optional
    token_uri="TOKEN_URI",          # E.g. "https://oauth2.googleapis.com/token"
    client_id="CLIENT_ID",          # Optional
    client_secret="CLIENT_SECRET"   # Optional
)
```

其中，`TOKEN_URI`、`CLIENT_ID` 與
`CLIENT_SECRET` 是依據[建立 OAuth 用戶端
憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#create-oauth-client-credential)而定。

如果您沒有存取 token，您可以使用 `google_auth_oauthlib.flow`
執行 [OAuth 2.0 授權許可
流程](https://developers.google.com/identity/protocols/oauth2/web-server)，
以取得對應的 `google.oauth2.credentials.Credentials` 執行個體（請遵循[與 Secret Manager 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#secret-manager)，將密鑰存取權授予隔離的代理程式身分或專用的自訂服務帳戶，而非共用的預設服務代理程式）：

```python
from google.cloud import secretmanager
from google_auth_oauthlib.flow import InstalledAppFlow
import json

# Get the client config from Secret Manager here.
secret_manager_client = secretmanager.SecretManagerServiceClient()
secret_version = secret_manager_client.access_secret_version(request={
    "name": "projects/PROJECT_ID/secrets/SECRET_ID/versions/SECRET_VERSION",
})
client_config = json.loads(secret_version.payload.data.decode())

# Create flow instance to manage the OAuth 2.0 Authorization Grant Flow steps.
flow = InstalledAppFlow.from_client_config(
    client_config,
    scopes=['https://www.googleapis.com/auth/cloud-platform'],
    state="OAUTH_FLOW_STATE"  # from flow.authorization_url(...)
)

# You can get the credentials from the flow object.
credentials: google.oauth2.credentials.Credentials = flow.credentials

# After obtaining the credentials, you can then authorize API requests on behalf
# of the given user or service account. For example, to authorize API requests
# to vertexai services, you'll specify it in vertexai.init(credentials=)
import vertexai

vertexai.init(
    project="PROJECT_ID",
    location="LOCATION",
    credentials=credentials, # specify the credentials here
)
```

如需詳細資訊，請參閱 [`google_auth_oauthlib.flow`
模組的文件](https://google-auth-oauthlib.readthedocs.io/en/latest/reference/google_auth_oauthlib.flow.html)。

### 身分提供者

如果您想使用電子郵件／密碼、電話號碼、Google、Facebook 或 GitHub 等社交提供者，或自訂驗證機制來驗證使用者，
您可以使用 [Identity Platform](https://cloud.google.com/identity-platform/docs)
或 [Firebase Authentication](https://firebase.google.com/docs/auth)，或任何
支援 OpenID Connect（OIDC）的身分提供者。

如需詳細資訊，請參閱[從 OIDC 身分提供者存取資源](https://googleapis.dev/python/google-auth/latest/user-guide.html#accessing-resources-from-an-oidc-identity-provider)。

## 處理錯誤

為確保 API 錯誤以結構化的 JSON 格式回傳，我們建議
在您的代理程式程式碼中使用 `try...except` 區塊實作錯誤處理，
並可將其抽象化為裝飾器（decorator）。

雖然 Agent Platform 能在內部處理各種狀態碼，
但 Python 在所有例外型別之間，缺乏以標準化方式表示帶有 HTTP 狀態碼的錯誤。在底層服務中嘗試將所有可能的
Python 例外對應至 HTTP 狀態，會
既複雜又難以維護。

更具可擴展性的做法是，在您的
代理程式方法中明確攔截相關例外，或使用像 `error_wrapper` 這樣可重複使用的裝飾器。接著，您可以
關聯適當的狀態碼（例如，透過為自訂例外加上 `code` 與
`error` 屬性，或專門處理標準例外），並將錯誤格式化為 JSON 字典作為回傳值。
這在代理程式方法本身只需極少的程式碼變更，
通常只需要加上裝飾器即可。

以下是您可以在代理程式中實作錯誤處理的範例：

```python
from functools import wraps
import json

def error_wrapper(func):
    @wraps(func)  # Preserve original function metadata
    def wrapper(*args, **kwargs):
        try:
            # Execute the original function with its arguments
            return func(*args, **kwargs)
        except Exception as err:
            error_code = getattr(err, 'code')
            error_message = getattr(err, 'error')

            # Construct the error response dictionary
            error_response = {
                "error": {
                    "code": error_code,
                    "message": f"'{func.__name__}': {error_message}"
                }
            }
            # Return the Python dictionary directly.
            return error_response

    return wrapper

# Example exception
class SessionNotFoundError(Exception):
    def __init__(self, session_id, message="Session not found"):
        self.code = 404
        self.error = f"{message}: {session_id}"
        super().__init__(self.error)

# Example Agent Class
class MyAgent:
    @error_wrapper
    def get_session(self, session_id: str):
        # Simulate the condition where the session isn't found
        raise SessionNotFoundError(session_id=session_id)


# Example Usage: Session Not Found
agent = MyAgent()
error_result = agent.get_session(session_id="nonexistent_session_123")
print(json.dumps(error_result, indent=2))
```

前述程式碼會產生以下輸出：
`json
{
"error": {
"code": 404,
"message": "Invocation error in 'get_session': Session not found: nonexistent_session_123"
}
}`

## 後續步驟

指南

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


了解依據您的開發需求，在 Agent Platform Runtime 上部署代理程式的五種方式。

指南

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


搭配 Agent Platform Runtime 使用代理程式。

指南

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署一個基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

疑難排解

### [疑難排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


了解如何解決建立自訂代理程式時的常見錯誤。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
