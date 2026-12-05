---
title: "使用 ADK 代理程式"
original_title: "Use an ADK agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent"
lastmod: "2026-12-04T00:47:42+00:00"
---

## 開始之前

本教學假設您已閱讀並依照下列文件中的說明操作：

- [建立 Agent Development Kit (ADK) 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)：將 `agent` 建立為 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp) 的執行個體。
- [使用者驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)：以使用者身分驗證，以便查詢代理程式。
- [匯入並初始化 SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#sdk-import)：初始化用戶端，以便取得已部署的執行個體（如有需要）。

## 取得代理程式的執行個體

若要查詢 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp)，您需要先
[建立新的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance) 或
[取得現有的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)。

若要取得與特定資源 ID 對應的 [`AdkApp`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp)：

### Agent Platform SDK

執行下列程式碼：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

adk_app = client.runtimes.get(name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID")

print(adk_app)
```

其中

- `PROJECT_ID` 是 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)，您在此專案下[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)並[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式，
- `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一，且
- `RESOURCE_ID` 是已部署代理程式作為 [`reasoningEngine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)的 ID。

### Python requests 程式庫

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

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

使用 Agent Platform SDK 時，`adk_app` 物件對應到
[`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`adk_app.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `adk_app.operation_schemas()` 回傳 `adk_app` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#supported-operations)。
- [`adk_app.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動
- [`adk_app.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動

本節其餘內容假設您已有一個名為 `adk_app` 的 `AgentRuntime` 執行個體。

## 支援的操作

`AdkApp` 支援下列操作：

- [`async_stream_query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#stream-responses)：串流查詢的回應。

- [`async_create_session`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#create-session)：建立新的工作階段。

- [`async_list_sessions`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#list-sessions)：列出可用的工作階段。

- [`async_get_session`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#get-session)：擷取特定的工作階段。

- [`async_delete_session`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#delete-session)：刪除特定的工作階段。

- [`async_add_session_to_memory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#add-session-to-memory)：產生工作階段的記憶。

- [`async_search_memory`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#search-memory)：擷取記憶。

若要列出所有支援的操作：

### Agent Platform SDK

執行下列程式碼：

```python
adk_app.operation_schemas()
```

### Python requests 程式庫

執行下列程式碼：

```python
import json

json.loads(response.content).get("spec").get("classMethods")
```

### REST API

以 curl 請求回應中的 `spec.class_methods` 表示。

## 管理工作階段

將代理程式部署至 Agent Platform 後，`AdkApp` 會使用雲端代管的工作階段。本節說明如何使用代管工作階段。

> [!NOTE]
> **注意：** 這些說明假設您在開發代理程式時，沒有使用 `session_service_builder` [自訂資料庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt#manage-sessions)。

### 建立工作階段

若要為使用者建立工作階段，請使用 [`AdkApp.async_create_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_create_session) 方法：

### Agent Platform SDK

```python
session = await adk_app.async_create_session(user_id="USER_ID")

print(session)
```

### Python requests 程式庫

執行下列程式碼：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_create_session",
    "input": {"user_id": "USER_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_create_session", "input": {"user_id": "USER_ID"},}'
```

- <var translate="no">USER_ID</var>：自行選擇使用者 ID，字元數上限為 128。
  例如 `user-123`。

工作階段會以 [ADK 工作階段物件](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典表示形式建立。

### 列出工作階段

若要列出某位使用者的工作階段，請使用 [`AdkApp.async_list_sessions`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_list_sessions) 方法：

### Agent Platform SDK

```python
response = await adk_app.async_list_sessions(user_id="USER_ID"):
for session in response.sessions:
    print(session)
```

### Python requests 程式庫

執行下列程式碼：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_list_sessions",
    "input": {"user_id": "USER_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_list_sessions", "input": {"user_id": "USER_ID"},}'
```

其中 <var translate="no">USER_ID</var> 是您定義的使用者 ID。例如 `user-123`。

若有回傳任何工作階段，它們會使用 [ADK 工作階段物件](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典形式。

### 取得工作階段

若要取得特定的工作階段，請使用 [`AdkApp.async_get_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_get_session) 方法：

### Agent Platform SDK

```python
session = await adk_app.async_get_session(user_id="USER_ID", session_id="SESSION_ID")

print(session)
```

### Python requests 程式庫

執行下列程式碼：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_get_session",
    "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_get_session", "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},}'
```

`session` 是 [ADK 工作階段物件](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典表示形式。

### 刪除工作階段

若要刪除工作階段，請使用 [`AdkApp.async_delete_session`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_delete_session) 方法：

### Agent Platform SDK

```python
await adk_app.async_delete_session(user_id="USER_ID", session_id="SESSION_ID")
```

### Python requests 程式庫

執行下列程式碼：

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import requests
import json

def get_identity_token():
  credentials, _ = google_auth.default()
  auth_request = google_requests.Request()
  credentials.refresh(auth_request)
  return credentials.token

response = requests.post(
  f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query",
  headers={
    "Content-Type": "application/json; charset=utf-8",
    "Authorization": f"Bearer {get_identity_token()}",
  },
  data=json.dumps({
    "class_method": "async_delete_session",
    "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},
  }),
)
print(response.content)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:query -d '{"class_method": "async_delete_session", "input": {"user_id": "USER_ID", "session_id": "SESSION_ID"},}'
```

## 串流查詢的回應

> [!NOTE]
> **注意：** `streamQuery` 請求的最長持續時間為 15 分鐘。若工作流程需要更長的執行時間，請改用[長時間執行的查詢工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#long-running-query-jobs)。

若要從工作階段中的代理程式串流回應，請使用 [`AdkApp.async_stream_query`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_stream_query) 方法：

### Agent Platform SDK

```python
async for event in adk_app.async_stream_query(
    user_id="USER_ID",
    #session_id="SESSION_ID",  # Optional
    message="What is the exchange rate from US dollars to SEK today?",
):
  print(event)
```

### Python requests 程式庫

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import json
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "async_stream_query",
        "input": {
            "user_id": "USER_ID",
            #"session_id": "SESSION_ID",
            "message": "What is the exchange rate from US dollars to SEK today?",
        },
    }),
    stream=True,
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "async_stream_query",
  "input": {
    "user_id": "USER_ID",
    "message": "What is the exchange rate from US dollars to SEK today?"
  }
}'
```

> [!NOTE]
> **注意：** `session_id=` 引數為選用。若未指定，系統會自動建立新的工作階段並用於處理該查詢。若提供的工作階段 ID 不存在，會回傳空回應。若您只是要確認代理程式是否可連通，建議省略此引數。

若您使用 Agent Platform SDK，應會收到對話的延續內容，形式如下列一連串字典：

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

### 處理串流錯誤

如果串流開始前發生錯誤，`:streamQuery` 會傳回標準的非 `200` HTTP 錯誤回應。一旦 Agent Platform 開始串流事件，HTTP `200 OK` 狀態標頭便已傳送，無法再變更。如果串流中途發生錯誤（例如未處理的例外狀況、下游速率限制，或未經授權的輸出請求），Agent Platform 會寫入最後一個 JSON 錯誤區塊（終端錯誤框架）並關閉串流：

```json
{
  "code": 429,
  "message": "429 RESOURCE_EXHAUSTED...",
  "errorCode": "429",
  "errorMessage": "429 RESOURCE_EXHAUSTED..."
}
```

解析回應時，請區分串流中可能出現的兩種錯誤：

- **終端執行階段錯誤框架**：僅包含使用 `camelCase` 的錯誤欄位（`errorCode` 與 `errorMessage`，以及選擇性的 `code` 與 `message`），不含事件中繼資料。此框架之後，串流即關閉。
- **ADK 事件錯誤**：在標準 ADK 事件物件內使用 `snake_case`（`error_code` 與 `error_message`），並附帶 `id`、`invocation_id` 與 `author` 等中繼資料欄位。

如果您直接使用 `requests` 或 `curl` 呼叫 `:streamQuery`，請檢查每個解析後的區塊是否含有終端錯誤框架，不要假設 HTTP `200 OK` 就表示查詢成功。如需瞭解終端錯誤框架格式與重試指引，請參閱[處理串流錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#handle-streaming-errors)。

### 以多模態內容查詢代理程式

若要將非文字或多模態內容（例如圖片、影片、音訊或
文件）傳送給代理程式，請將表示
[`types.Content`](https://googleapis.github.io/python-genai/genai.html#google.genai.types.Content)
物件的字典傳給 `async_stream_query` 的 `message=` 參數（或對 `types.Content`
執行個體呼叫 `content.model_dump(exclude_none=True, mode="json")`）。對於儲存在 Cloud Storage 中的檔案，請在 `parts` 中以
`file_data` 指定 `file_uri` 與 `mime_type`：

### Agent Platform SDK

```python
video_message = {
    "role": "user",
    "parts": [
        {
            "file_data": {
                "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
                "mime_type": "video/mp4",
            },
        },
        {
            "text": "Describe the attached media in 5 words!",
        },
    ],
}

async for event in adk_app.async_stream_query(
    user_id="USER_ID",
    #session_id="SESSION_ID",  # Optional
    message=video_message,
):
  print(event)
```

### Python requests 程式庫

```python
from google import auth as google_auth
from google.auth.transport import requests as google_requests
import json
import requests

def get_identity_token():
    credentials, _ = google_auth.default()
    auth_request = google_requests.Request()
    credentials.refresh(auth_request)
    return credentials.token

requests.post(
    f"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {get_identity_token()}",
    },
    data=json.dumps({
        "class_method": "async_stream_query",
        "input": {
            "user_id": "USER_ID",
            #"session_id": "SESSION_ID",
            "message": {
                "role": "user",
                "parts": [
                    {
                        "file_data": {
                            "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
                            "mime_type": "video/mp4",
                        },
                    },
                    {
                        "text": "Describe the attached media in 5 words!",
                    },
                ],
            },
        },
    }),
    stream=True,
)
```

### REST API

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse -d '{
  "class_method": "async_stream_query",
  "input": {
    "user_id": "USER_ID",
    "message": {
      "role": "user",
      "parts": [
        {
          "file_data": {
            "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
            "mime_type": "video/mp4"
          }
        },
        {
          "text": "Describe the attached media in 5 words!"
        }
      ]
    }
  }
}'
```

Gemini 支援的 MIME 類型清單，請參閱下列文件：

- [圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#supported-models)
- [影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#supported-models)
- [音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt#supported-models)
- [文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt)

## 長時間執行的查詢工作

對於可能需要較長時間才能完成的查詢（最長七天），您可以將其作為長時間執行的工作來執行。這些工作會以非同步方式執行。您可以稍後查看工作狀態並擷取結果。

> [!NOTE]
> **注意：** 長時間執行的工作只能在 2026 年 4 月 22 日（含）之後建立的 `reasoningEngine` 資源上執行。您無法更新先前建立的 `reasoningEngine` 資源來執行長時間執行的工作。

### 為非同步查詢部署代理程式

若要部署代理程式，請依照
[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)中的一般說明操作。
若採來源型部署，請將 `deploymentSpec.agentFramework` 欄位設為
`google-adk`。

若您自行建置容器映像檔並使用自訂 API 端點，
使用 SDK 建立代理程式時，必須加入下列環境變數：

```json
"env_vars" = {
    "API_ENDPOINT_PREFIX": "/api/myendpoint"
}
```

### 啟動長時間執行的查詢工作

開始之前，請將代理程式設定的執行階段身分（優先使用隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)；僅在代理程式使用預設服務代理程式時，才使用預設的 AI Platform Reasoning Engine Service Agent `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）授予 `roles/storage.objectCreator`（寫入輸出）與 `roles/storage.objectViewer`（讀取暫存的輸入查詢）角色，適用於輸入與輸出共用同一個 bucket 的儲存空間 bucket；若輸入與輸出分開，則在輸入 bucket 上授予 `roles/storage.objectViewer`，在輸出 bucket 上授予 `roles/storage.objectCreator`。（僅在輸入與輸出共用 bucket 的設定中，單獨使用 `roles/storage.objectCreator` 便已足夠，但前提是使用預設的 `gcp-sa-aiplatform-re` 服務代理程式，該服務代理程式在代理程式的專案中已具備 `storage.objects.get` 權限。）

> [!CAUTION]
> **注意：** 如果您的代理程式使用預設的 `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 服務代理程式，請注意，它會由專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用。專案中有權部署或更新代理程式的任何主體，都可以存取授予它的資源，因此請僅在專用的 bucket 上授予 bucket 角色，而非在專案層級授予。

若要啟動長時間執行的查詢工作：

### Agent Platform SDK

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)

response = client.runtimes.run_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "query": '{"input":{"user_id":"USER_ID", "message":"What is the exchange rate from US dollars to SEK today?"}}',
        "output_gcs_uri": "gs://GCS_BUCKET_NAME/OUTPUT_FILE",
    },
)
print(response)
```

使用 SDK 時，`output_gcs_uri` 可以是目錄或檔案名稱。若為檔案名稱，系統會使用該檔案儲存回應。若為目錄，系統會自動產生檔案來存放回應。無論哪種情況，輸入查詢都會儲存在與輸出檔案相同的目錄中，且檔案名稱前綴相同。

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

呼叫 REST API 時，`input_gcs_uri` 欄位必須指向包含
查詢的檔案。檔案內容必須是帶有 `input` 欄位的 JSON 物件，
與 `QueryReasoningEngineRequest` 的 `input` 欄位相符（例如
`{ "input": { "user_id": "hello", "message":"$QUERY"} }`）。若此輸入檔案位於
與輸出位置不同的 bucket 中（或您的代理程式使用隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)，而非預設的
`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`
服務代理程式），請確認代理程式設定的執行階段身分具備 `roles/storage.objectViewer` 角色，使其能存取輸入檔案所在的儲存空間 bucket。

`output_gcs_uri` 必須是檔案名稱。

### 查看長時間執行查詢工作的狀態

若要查看長時間執行查詢工作的狀態並擷取結果：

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

### 取消長時間執行的查詢工作

若要取消長時間執行的查詢工作，您必須持有長時間執行查詢工作回傳的 LRO 資源名稱。

### Agent Platform SDK

```python
response = client.runtimes.cancel_query_job(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "operation_name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
    },
)
```

### REST

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID:cancelAsyncQuery -d \
'{
  "name": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
  "operation_name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
}'
```

取消是非同步的。取消請求一旦被接受便會立即回傳，
但工作可能仍會透過 `check_query_job` 回報 `RUNNING` 狀態，
直到已在執行中的工作（例如阻塞式工具呼叫）完成為止。

工作取消後，其操作會以錯誤碼 `1`
（`CANCELLED`）與訊息 `Cancelled by user.` 完成。請注意，`check_query_job`
會將每個以錯誤完成的操作回報為 `FAILED` 狀態，
因此取消的工作會回報為 `FAILED`，而不是以獨立的
取消狀態表示。請檢查錯誤碼，以區分取消與真正的失敗。

## 管理記憶

若您在[代理程式定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt#manage-memories)中加入 `PreloadMemoryTool`
並將代理程式部署至 Agent Platform，`AdkApp` 會使用 [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)。本節
說明如何透過
[ADK 記憶服務](https://google.github.io/adk-docs/sessions/memory/#vertex-ai-memory-bank)的預設實作，從代理程式產生與擷取記憶。

記憶產生回呼、擷取工具與其他執行環境，請參閱[搭配 ADK 使用 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)。

### 將工作階段加入記憶

若要保留工作階段中有意義資訊的記憶（可在未來的
工作階段中使用），請使用 [`async_add_session_to_memory`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_add_session_to_memory) 方法：

### Agent Platform SDK

```python
await adk_app.async_add_session_to_memory(session="SESSION_DICT")
```

其中 `SESSION_DICT` 是 [ADK 工作階段物件](https://google.github.io/adk-docs/sessions/session/#the-session-object)的字典形式。

### 搜尋記憶

若要搜尋代理程式的記憶，您可以使用
[`async_search_memory`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.frameworks.AdkApp#vertexai_agent_engines_AdkApp_async_search_memory) 方法：

### Agent Platform SDK

```python
response = await adk_app.async_search_memory(
    user_id="USER_ID",
    query="QUERY",
)
print(response)
```

其中

- `USER_ID` 是相關記憶的範圍。
- `QUERY` 是要執行相似度搜尋的查詢。

## 後續步驟

- [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)。
- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
