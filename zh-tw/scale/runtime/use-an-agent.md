---
title: "使用 Agent Platform SDK"
original_title: "Using the Agent Platform SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent"
lastmod: "2026-12-04T14:44:13+00:00"
---

## 使用 Agent Platform SDK

使用 Agent Platform SDK 時，無論代理程式是在[本機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)執行，還是[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)到遠端，查詢代理程式的程式碼都相同。由於各框架支援的操作不盡相同，我們針對特定框架的範本提供使用說明：

| Framework | 說明 |
|---|---|
| [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt) | 依據 Google 內部最佳實務設計，適合開發 AI 應用程式的開發人員，或需要快速原型開發並部署穩健代理程式解決方案的團隊。 |
| [Agent2Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent.md.txt)（預覽版） | [Agent2Agent (A2A) 協定](https://a2a-protocol.org/)是一項開放標準，旨在讓 AI 代理程式之間能順暢溝通與協作。 |
| [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt) | 具備預先定義的設定與抽象層，基本使用情境較容易上手。 |
| [LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt) | 以圖形為基礎定義工作流程，並具備進階的人工介入（human-in-the-loop）與倒帶／重播功能。 |
| [AG2 (formerly AutoGen)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt) | AG2 提供多代理程式對話框架，作為建構 LLM 工作流程的高階抽象層。 |
| [LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent.md.txt)（預覽版） | LlamaIndex 的查詢管線提供高階介面，可建立檢索增強生成（RAG）工作流程。 |
| [Custom](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt) | 未使用特定框架範本開發與部署的代理程式。 |
| [Runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt) | 以自訂容器為基礎的代理程式所用的 HTTP API 規格。 |

## 使用在 localhost 上提供的代理程式

如果您透過 API 伺服器提供代理程式，且伺服器正在監聽 `http://localhost:PORT_NUMBER` 上的請求，則應將請求傳送至

    http://localhost:PORT_NUMBER/API_PATH

其中

- `PORT_NUMBER` 是伺服器監聽的通訊埠編號（例如 `8080`）
- `API_PATH` 是對應 API 端點的路徑（例如 [`run`](https://adk.dev/runtime/api-server/#run-agent-single-response) 或 [`run_sse`](https://adk.dev/runtime/api-server/#run-agent-streaming)）

## 透過底層 API 使用已部署的代理程式

如果您已[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式，則應將請求傳送至對應的端點：

    https://LOCATION-aiplatform.googleapis.com/reasoningEngines/v1/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/API_PATH

其中

- `PROJECT_ID` 是您[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所在的 Google Cloud 專案 ID
- `LOCATION` 是代理程式部署所在的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)
- `RESOURCE_ID` 是已部署代理程式的 ID，即 [`reasoningEngine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)
- `API_PATH` 是對應 API 端點的路徑

這個端點等同於將 localhost 基礎 URL 換成已部署代理程式的基礎 URL。如果您部署的是自訂容器，API 端點以及請求與回應的結構由 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt) 定義。

舉幾個例子來說，如果您是從 [Dockerfile](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-dockerfile) 或 [Container Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-container-image) 部署 [ADK API server](https://adk.dev/runtime/api-server)，可依下列方式呼叫 [API 端點](https://adk.dev/runtime/api-server/#api-endpoints)：

### [Run agent (single response)](https://adk.dev/runtime/api-server/#run-agent-single-response)

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run -d '{
  "appName": "my_sample_agent",
  "userId": "u_123",
  "sessionId": "s_abc",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the capital of France?"}]
  }
}'
```

### [Run agent (streaming)](https://adk.dev/runtime/api-server/#run-agent-streaming)

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/api/run_sse -d '{
  "appName": "my_sample_agent",
  "userId": "u_123",
  "sessionId": "s_abc",
  "newMessage": {
    "role": "user",
    "parts": [{"text": "What is the weather in New York?"}]
  },
  "streaming": true
}'
```

## 在 Google Cloud 主控台中使用已部署的代理程式

對於使用 ADK 開發的已部署代理程式，您可以透過 Google Cloud 主控台與代理程式互動：

1. 在 Google Cloud 主控台中，前往 **Agent Platform** 的 Deployments 頁面。

   [前往 Agent Platform Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

   所選專案底下的 Runtime 會顯示在清單中。您可以使用 **Filter** 欄位，依指定的資料欄篩選清單。
2. 按一下您的 runtime 名稱。

3. 按一下 **Playground** 分頁。

4. 您可以**輸入訊息**與代理程式互動，並按一下 **New
   Session** 與代理程式開始新的工作階段。

5. 如果您已[透過 OpenTelemetry 啟用追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing#write-traces)，就能在互動過程中查看代理程式行為的詳細資訊：

   - **Trace**：您與代理程式對話的追蹤記錄。

   - **Event**：您與代理程式對話期間所呼叫 API 與事件詳細資訊的圖表。

   - **State**：您與代理程式對話期間，代理程式的狀態資訊。

   - **Sessions**：與您的代理程式相關聯的工作階段清單。詳情請參閱[使用 Google Cloud 主控台或 API 呼叫進行管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api)

### Playground 支援

您可以使用下列框架試用您的代理程式：

| Framework | 與代理程式聊天 | 查看工作階段 |
|---|---|---|
| ADK | 支援 | 支援。代理程式必須實作 [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) 才能保存資料。 |
| Agent2Agent (A2A) | 支援。代理程式必須實作 [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) 才能保存資料。 | 支援。代理程式必須使用 Agent Platform Sessions，且代理程式必須將 `user_id` 值作為 context 物件的一部分傳送。關於如何將 `user_id` 值作為 agent executor 的一部分傳遞，請參閱 [Get started with A2A](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_a2a_on_agent_engine.ipynb#scrollTo=R-d-VhZi7RIM) 筆記本中的範例。 |

> [!NOTE]
> **注意：** 在 Playground 中不支援上傳本機檔案。若要將檔案（例如文件、圖片或音訊）傳送給 ADK 代理程式，請改用 Agent Platform SDK 或 API。詳情請參閱[以多模態內容查詢代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent#multimodal-content)。

## 後續步驟

- [評估代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。
- [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
- [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。
