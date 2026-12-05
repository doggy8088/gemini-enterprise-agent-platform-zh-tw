---
title: "Runtime 合約"
original_title: "Runtime Contract"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract"
lastmod: "2026-12-04T00:47:31+00:00"
---

Agent Runtime 的設計與應用程式框架無關。如果您選擇使用自訂容器或 Dockerfile 部署代理程式，您的容器必須遵守 Runtime 合約，才能成功處理查詢。

如需部署方法的詳細資訊，請參閱[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)。

## 限制與需求

若要在 Agent Runtime 上部署自訂容器，容器必須在通訊埠 `8080` 上監聽 `0.0.0.0` 的 HTTP 請求。

下列序列圖顯示用戶端、Agent Runtime 控制平面與您的自訂容器之間的請求流程：
<iframe src="https:///frame/gemini-enterprise-agent-platform/scale/runtime/runtime-contract_4283c15294751da7528bbe6f50fe898408dc46532afac0deed670d1ce125d374.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

#### 文字說明：請求流程序列圖

此圖說明用戶端（Client、SDK 或主控台）、Agent Runtime 控制平面（Gemini platform API 與控制平面）與監聽 `0.0.0.0:8080` 的使用者容器之間兩種請求流程：

1. **單次查詢流程**：
   1. 用戶端將 `POST /v1/projects/.../reasoningEngines/...:query` 傳送至 Agent Runtime 控制平面。
   2. Agent Runtime 控制平面將帶有 JSON 信封的 `POST /api/reasoning_engine` 轉送至使用者容器（`0.0.0.0:8080`）。
   3. 使用者容器將帶有 JSON 信封的 `HTTP 200 OK` 回傳至 Agent Runtime 控制平面。
   4. Agent Runtime 控制平面將結果酬載回傳給用戶端。
2. **串流查詢流程**：
   1. 用戶端將 `POST /v1/projects/.../reasoningEngines/...:streamQuery` 傳送至 Agent Runtime 控制平面。
   2. Agent Runtime 控制平面將帶有 JSON 信封的 `POST /api/stream_reasoning_engine` 轉送至使用者容器（`0.0.0.0:8080`）。
   3. 使用者容器將帶有 NDJSON 串流區塊的 `HTTP 200 OK` 回傳至 Agent Runtime 控制平面。
   4. Agent Runtime 控制平面將 SSE 回應事件串流至用戶端。

### 端點（選用）

您的容器可以公開任何自訂 HTTP 端點。您可以將請求傳送至已部署代理程式的基礎 API 來呼叫這些自訂端點。詳情請參閱[透過基礎 API 使用已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt#use_deployed_agents_through_their_underlying_api)。

雖然這些端點在 API 層級是選用的，但實作它們可以啟用下列整合功能：

- **Python SDK 支援**：同時實作 `/api/reasoning_engine` 與 `/api/stream_reasoning_engine`，即可透過 [Gemini Enterprise Agent Platform Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt#sdk) 使用已部署的代理程式。
- **Playground 支援**：如果您想透過 Google Cloud 主控台的 Playground 與代理程式互動，就必須實作 `/api/stream_reasoning_engine`。詳情請參閱 [Playground 支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent#playground_support)。
- **健康狀態探測**：確保容器繫結至 `0.0.0.0:8080`，並在健康狀態檢查請求（例如 `GET /`）時以 HTTP `200 OK` 回應，即可讓控制平面執行存活與就緒探測。

如果您想使用這些功能，就必須實作下列端點：

- `/api/reasoning_engine`：用於處理傳送至 `reasoningEngines/query` REST API 的查詢，或 Python SDK 的同步與非同步查詢方法。
- `/api/stream_reasoning_engine`：用於處理傳送至 `reasoningEngines/streamQuery` REST API 的查詢，或 Python SDK 的串流查詢方法。

## 類別方法與執行模式

部署自訂容器時，您必須在部署規格的 `classMethods` 清單中宣告支援的類別方法。這些類別方法對應您在開發代理程式時定義的操作（請參閱[註冊自訂方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#custom-methods) 與[使用支援的操作查詢代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#query-operations)）。每個宣告的方法都有一個 `name` 與一個 `api_mode`，決定其路由方式：

| API 模式 | 執行類型 | 路由端點 |
|---|---|---|
| `""`（空字串）或 `"async"` | 單次（請求-回應） | `/api/reasoning_engine` |
| `"stream"` 或 `"async_stream"` | 串流 | `/api/stream_reasoning_engine` |

當用戶端呼叫某個方法時，Agent Runtime 服務會將 `POST` 請求傳送至您容器中對應的路由端點。請求的 JSON 主體包含 `class_method` 欄位（與方法名稱相符）與 `input` 欄位。

### 整合所需的必要方法

若要使用 Python SDK 或 Google Cloud 主控台 Playground，您的容器必須實作這些整合所預期的特定方法：

- **SDK 標準查詢**：需要 `query`（模式 `""` 或 `"async"`）與 `stream_query`（模式 `"stream"` 或 `"async_stream"`）。
- **Playground**：需要 `stream_query`（模式 `"stream"` 或 `"async_stream"`）。

### ADK 整合

如果您部署的是以 Agent Development Kit（ADK）建構的代理程式，您可以使用自選的程式語言與伺服器框架建構自己的 Proxy 容器。若要支援完整的 ADK 功能集，您的容器必須實作 ADK 合約定義的方法。詳情請參閱[使用 ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt) 與[註冊及管理 ADK 代理程式](https://docs.cloud.google.com/gemini/enterprise/docs/register-and-manage-an-adk-agent.md.txt)。

您可以參考 `AdkApp` 範本作為參考實作。詳情請參閱 [AdkApp 參考文件](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.agent_engines.AdkApp.md.txt) 與 [AdkApp 原始碼](https://github.com/googleapis/python-aiplatform/blob/main/vertexai/agent_engines/templates/adk.py)。

如果您希望在更新 ADK 版本時由 Google 自動處理更新，應該使用 ADK 提供的代理程式部署工具，而不是自行撰寫 API 伺服器。詳情請參閱 [ADK 部署文件](https://adk.dev/deploy/agent-runtime/deploy/)。

## API 規格

`/api/reasoning_engine` 與 `/api/stream_reasoning_engine` 都會接收 HTTP `POST` 請求，其 JSON 主體包含下列欄位：

- `class_method`（字串）：要呼叫的基礎代理程式方法名稱（例如 `query` 或 `stream_query`）。
- `input`（JSON 物件）：要傳遞給指定類別方法的引數。

### `/api/reasoning_engine`（單次）

- **請求方法**：`POST`
- **請求主體**：`json
  {
  "class_method": "query",
  "input": {
  "message": "What is the capital of France?"
  }
  }`
- **回應**：包含代理程式執行輸出的 JSON 物件。`json
  {
  "output": "The capital of France is Paris."
  }`

### `/api/stream_reasoning_engine`（串流）

- **請求方法**：`POST`
- **請求主體**：`json
  {
  "class_method": "stream_query",
  "input": {
  "message": "Tell me a short story."
  }
  }`
- **回應**：以行分隔的 JSON（ndjson）串流，每一行都是回應的一個 JSON 編碼區塊。`json
  {"output": "Once"}
  {"output": " upon"}
  {"output": " a time..."}`

- **錯誤處理**：如果容器在傳送第一個區塊之前發生錯誤，請傳回非 `200` 的 HTTP 狀態碼。串流開始後，HTTP `200 OK` 狀態標頭已傳送，無法再變更。如要回報串流中途的失敗，請寫入最後一個 JSON 錯誤區塊，包含 `errorCode` 與 `errorMessage`（例如 `{"errorCode"": "500"", "errorMessage"": "Internal error""}`），並關閉串流，讓用戶端與 Google Cloud 控制台 Playground 能夠偵測到錯誤。

### Keep-alive 探測端點（選用）

如果您在部署中設定了 [`keep_alive_probe`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#keep-alive-probe)，當執行個體沒有進行中的請求時，Agent Runtime 會定期輪詢您設定的 `http_get.path` 端點，檢查背景工作或記憶體內狀態是否需要讓容器保持運作（最長至最後一個請求完成後的 `max_seconds`，上限為 `3600` 秒）。

- **請求方法**：在 `http_get.port`（預設為通訊埠 `8080`）上對 `http_get.path`（例如 `/is_busy`）發出 `GET`。執行個體閒置時，每 10 秒輪詢一次，請求逾時為 1 秒。
- **忙碌回應（`2xx`）**：回傳任何 HTTP `200`--`299` 狀態碼，表示容器仍在忙碌中，可防止閒置縮減，直到最後一個請求完成後 `max_seconds` 屆滿為止。`json
  {
  "status": "busy"
  }`
- **閒置回應（非 `2xx`）**：回傳任何非 `2xx` 狀態碼（例如 `412 Precondition Failed` 或 `503 Service Unavailable`），或連續 3 次探測逾時，會將閒置執行個體標示為可縮減。Keep-alive 探測失敗不會終止進行中的請求處理。`json
  {
  "status": "idle"
  }`

## API 伺服器範例（Python）

以下是一個以 Python 撰寫的 FastAPI 伺服器範例，實作了 Agent Platform Runtime 合約。此伺服器包裝了一個範例代理程式（`SimpleAgent`），並處理路由與編碼。您可以將 `SimpleAgent` 換成您自己的代理程式實作。

若要執行此範例，請確保已安裝 `fastapi`、`uvicorn` 與 `pydantic`。

```python
import inspect
import json
import logging
import os
import uvicorn
from fastapi import FastAPI, encoders, responses
from pydantic import BaseModel

app = FastAPI()

# Define the request body structure
class QueryRequest(BaseModel):
    input: dict | None = None
    class_method: str

# Example Agent implementation
class SimpleAgent:
    def query(self, message: str) -> str:
        return f"Echo: {message}"

    async def stream_query(self, message: str):
        words = message.split()
        for word in words:
            yield {"output": word + " "}

agent = SimpleAgent()

def _encode_chunk_to_json(chunk):
    """Encodes a chunk to a JSON string with a newline."""
    try:
        json_chunk = encoders.jsonable_encoder(chunk)
        return json.dumps(json_chunk) + "\n"
    except Exception:
        logging.exception("Failed to encode chunk")
        return None

async def json_generator(output):
    async for chunk in output:
        encoded_chunk = _encode_chunk_to_json(chunk)
        if encoded_chunk is None:
            break
        yield encoded_chunk

async def _invoke_callable_or_raise(invocation_callable, invocation_payload):
    if inspect.iscoroutinefunction(invocation_callable):
        return await invocation_callable(**invocation_payload)
    else:
        return invocation_callable(**invocation_payload)

@app.get("/")
def health_check():
    """Health check endpoint for container readiness."""
    return {"status": "ok"}

@app.post("/api/reasoning_engine")
async def query_endpoint(request: QueryRequest) -> responses.JSONResponse:
    try:
        method = getattr(agent, request.class_method)
    except AttributeError:
        return responses.JSONResponse(
            status_code=400,
            content={"error": f"Method {request.class_method} not found on agent"}
        )

    output = await _invoke_callable_or_raise(method, request.input or {})

    try:
        json_serialized_content = encoders.jsonable_encoder({"output": output})
    except ValueError as encoding_error:
        logging.exception("Failed to JSON-encode response: %s", encoding_error)
        raise encoding_error
    return responses.JSONResponse(content=json_serialized_content)

@app.post("/api/stream_reasoning_engine")
async def stream_query_endpoint(request: QueryRequest) -> responses.StreamingResponse:
    try:
        method = getattr(agent, request.class_method)
    except AttributeError:
        return responses.StreamingResponse(
            content=iter([json.dumps({"error": f"Method {request.class_method} not found"})]),
            status_code=400,
            media_type="application/json"
        )

    output = await _invoke_callable_or_raise(method, request.input or {})
    return responses.StreamingResponse(
        content=json_generator(output),
        media_type="application/json",
    )

@app.get("/is_busy")
def keep_alive_endpoint() -> responses.JSONResponse:
    """Optional keep-alive probe endpoint for background tasks."""
    if getattr(agent, "has_active_background_tasks", False):
        return responses.JSONResponse(status_code=200, content={"status": "busy"})
    return responses.JSONResponse(status_code=412, content={"status": "idle"})

if __name__ == "__main__":
    # The container must listen on 0.0.0.0 and port 8080
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
```
