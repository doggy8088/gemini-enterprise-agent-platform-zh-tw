---
title: "使用自訂代理程式"
original_title: "Use a Custom Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent"
lastmod: "2026-12-04T00:47:31+00:00"
---

> [!NOTE]
> **注意：** 本頁適用於從 Python 類別範本部署的自訂代理程式（pickled）。如果您部署的是自訂容器或使用 Dockerfile，請參閱 [Runtime 合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。

## 事前準備

本教學假設您已閱讀並遵循下列文件中的說明：

- [建立自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)：建立自訂 `agent`。
- [使用者驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)：以使用者身分驗證以查詢代理程式。
- [匯入並初始化 SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#sdk-import)：初始化用戶端以取得已部署的執行個體（如有需要）。

## 取得代理程式的執行個體

若要查詢代理程式，您首先需要一個代理程式執行個體。您可以[建立新的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)，或[取得代理程式現有的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)。

若要取得對應特定資源 ID 的代理程式：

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

- `PROJECT_ID` 是您[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所用的 Google Cloud 專案 ID，且
- `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。
- `RESOURCE_ID` 是已部署代理程式作為 [`reasoningEngine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)的 ID。

### requests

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

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK for Python 時，`agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)：包含已部署代理程式的相關資訊。您也可以呼叫 `agent.operation_schemas()`，回傳 `agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#supported-operations)。
- [`agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)：可進行同步的服務互動
- [`agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)：可進行非同步的服務互動

本節其餘部分假設您已有一個名為 `agent` 的執行個體。

## 列出支援的操作

在本機開發代理程式時，您可以存取並瞭解它支援的操作。若要使用[已部署的代理程式](https://docs.cloud.google.com/agent-builder/agent-engine/deploy)，您可以列舉它支援的操作：

### Agent Platform SDK

執行下列程式碼：

```python
print(agent.operation_schemas())
```

### requests

執行下列程式碼：

```python
import json

json.loads(response.content).get("spec").get("classMethods")
```

### REST

在 curl 請求回應的 `spec.class_methods` 中呈現。

每個操作的結構描述都是一個字典，記錄您可以呼叫的代理程式方法的相關資訊。支援的操作集取決於您開發代理程式所用的框架：

- [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#supported-operations)
- [Agent2Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent.md.txt#supported-operations)
- [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#supported-operations)
- [LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#supported-operations)
- [AG2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt#supported-operations)
- [LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent.md.txt#supported-operations)
- [自訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#custom-methods)

舉例來說，下列是 `LangchainAgent` 的 `query` 操作結構描述：

```python
{'api_mode': '',
 'name': 'query',
 'description': """Queries the Agent with the given input and config.
    Args:
        input (Union[str, Mapping[str, Any]]):
            Required. The input to be passed to the Agent.
        config (langchain_core.runnables.RunnableConfig):
            Optional. The config (if any) to be used for invoking the Agent.
    Returns:
        The output of querying the Agent with the given input and config.
""",            '        ',
 'parameters': {'$defs': {'RunnableConfig': {'description': 'Configuration for a Runnable.',
                                             'properties': {'configurable': {...},
                                                            'run_id': {...},
                                                            'run_name': {...},
                                                            ...},
                                             'type': 'object'}},
                'properties': {'config': {'nullable': True},
                               'input': {'anyOf': [{'type': 'string'}, {'type': 'object'}]}},
                'required': ['input'],
                'type': 'object'}}
```

其中

- `name` 是操作的名稱（即名為 `query` 的操作為 `agent.query`）。
- `api_mode` 是操作的 API 模式（同步為 `""`，串流為 `"stream"`）。
- `description` 是依據方法 docstring 撰寫的操作說明。
- `parameters` 是以 OpenAPI 結構描述格式表示的輸入引數結構描述。

## 使用支援的操作查詢代理程式

對於自訂代理程式，您可以使用開發代理程式時定義的下列任一查詢或串流操作：

- [`query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#query-agent)

- [`stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#stream-responses)

- [`async_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#async-query-agent)

- [`async_stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#async-stream-responses)

請注意，某些框架僅支援特定的查詢或串流操作：

| 框架 | 支援的查詢操作 |
|---|---|
| ADK | `async_stream_query` |
| LangChain | `query`、`stream_query` |
| LangGraph | `query`、`stream_query` |
| AG2 | `query` |
| LlamaIndex | `query` |

### 查詢代理程式

使用 `query` 操作查詢代理程式：

### Agent Platform SDK

```python
agent.query(input="What is the exchange rate from US dollars to Swedish Krona today?")
```

### requests

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
    headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "query",
        "input": {
            "input": "What is the exchange rate from US dollars to Swedish Krona today?"
        }
    })
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{
  "class_method": "query",
  "input": {
    "input": "What is the exchange rate from US dollars to Swedish Krona today?"
  }
}'
```

查詢回應是一個字串，類似於[本機應用程式測試](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-async-query)的輸出：

```python
{"input": "What is the exchange rate from US dollars to Swedish Krona today?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 從代理程式串流回應

使用 `stream_query` 操作從代理程式串流回應：

### Agent Platform SDK

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

for response in agent.stream_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
):
    print(response)
```

### requests

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "stream_query",
        "input": {
            "input": "What is the exchange rate from US dollars to Swedish Krona today?"
        },
    }),
    stream=True,
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "stream_query",
  "input": {
    "input": "What is the exchange rate from US dollars to Swedish Krona today?"
  }
}'
```

Agent Platform 會將回應串流為一系列反覆產生的物件。例如，一組三個回應可能如下所示：

```python
{'actions': [{'tool': 'get_exchange_rate', ...}]}  # first response
{'steps': [{'action': {'tool': 'get_exchange_rate', ...}}]}  # second response
{'output': 'The exchange rate is 11.0117 SEK per USD as of 2024-12-03.'}  # final response
```

#### 處理串流錯誤

如果錯誤發生在串流開始之前，`:streamQuery` 會傳回標準的非 `200` HTTP 錯誤回應。

一旦 Agent Platform 開始串流區塊，HTTP `200 OK` 回應標頭便已送出且無法變更。如果錯誤發生在串流中途，Agent Platform 會將最後一個 JSON 錯誤區塊（終端錯誤框架）寫入串流並將其關閉。

終端錯誤框架中的欄位取決於失敗的來源：

- **未處理的代理程式例外狀況或下游錯誤**（例如速率限制）包含 `code`、`message`、`errorCode` 與 `errorMessage`：

  ```json
  {
    "code": 429,
    "message": "429 RESOURCE_EXHAUSTED...",
    "errorCode": "429",
    "errorMessage": "429 RESOURCE_EXHAUSTED..."
  }
  ```
- **未經授權的對外（輸出）請求**包含 `errorCode`（設為標準狀態字串）與 `errorMessage`：

  ```json
  {
    "errorCode": "PERMISSION_DENIED",
    "errorMessage": "Egress request is not authorized."
  }
  ```

如果您直接透過 HTTP 呼叫 `:streamQuery`（例如使用 `requests` 或 `curl`），請檢查每個解析後的區塊是否含有 `errorCode` 與 `errorMessage`（舊版部署上則為 `code` 與 `message`），而不要只依賴 HTTP 狀態碼。對於 `429` 或 `503` 等暫時性錯誤，請使用指數退避重試請求。

### 以非同步方式查詢代理程式

如果您在[建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#async-query)時定義了 `async_query` 操作，Agent Platform SDK for Python 支援在用戶端以非同步方式查詢代理程式：

### Agent Platform SDK for Python

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

response = await agent.async_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
)
print(response)
```

查詢回應是一個字典，與[本機測試](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-async-query)的輸出相同：

```python
{"input": "What is the exchange rate from US dollars to Swedish Krona today?",
 # ...
 "output": "For 1 US dollar you will get 10.7345 Swedish Krona."}
```

### 以非同步方式從代理程式串流回應

如果您在[建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#async-stream-responses)時定義了 `async_stream_query` 操作，您可以使用代理程式的其中一個操作（例如 `async_stream_query`）以非同步方式串流回應：

### Agent Platform SDK for Python

```python
agent = client.runtimes.get("projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

async for response in agent.async_stream_query(
    input="What is the exchange rate from US dollars to Swedish Krona today?"
):
    print(response)
```

`async_stream_query` 操作在底層呼叫相同的 [`streamQuery` 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#stream-responses)，並以非同步方式將回應串流為一系列反覆產生的物件。例如，一組三個回應可能如下所示：

```python
{'actions': [{'tool': 'get_exchange_rate', ...}]}  # first response
{'steps': [{'action': {'tool': 'get_exchange_rate', ...}}]}  # second response
{'output': 'The exchange rate is 11.0117 SEK per USD as of 2024-12-03.'}  # final response
```

這些回應應與[本機測試](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#test-async-stream-query)期間產生的回應相同。如需串流中途的錯誤處理方式，請參閱[處理串流錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#handle-streaming-errors)。

## 長時間執行的查詢工作

對於可能需要很長時間才能完成的查詢（最長七天），您可以將其作為長時間執行的工作來執行。詳情請參閱[使用 ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#long-running-query-jobs)。

### 啟動長時間執行的查詢工作

若要啟動長時間執行的查詢工作：

### Agent Platform SDK for Python

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

response = client.runtimes.run_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "query": '{ "input": {"product": "Google"} }',
        "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE",
    },
)
print(response)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:asyncQuery -d \
'{
  "input_gcs_uri": "gs://GCS_BUCKET_NAME/INPUT_FILE",
  "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE"
}'
```

### 檢查長時間執行查詢工作的狀態

若要檢查長時間執行查詢工作的狀態並擷取結果：

### Agent Platform SDK

```python
response = client.runtimes.check_query_job(
    name="JOB_NAME",
    config={
        "retrieve_result": True,
    },
)
print(response)
```

## 後續步驟

- [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)。
- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
