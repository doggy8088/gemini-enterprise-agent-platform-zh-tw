---
title: "Agent Runtime"
original_title: "Runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如需查看 Gemini Enterprise Agent Runtime 的入門範例，
> 請在下列任一環境中執行「Building and Deploying an Agent with Gemini Enterprise Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/intro_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fagent-engine%2Fintro_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/agent-engine/intro_agent_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/intro_agent_engine.ipynb)

**Agent Runtime** 是一個完全代管、具明確設計取向的執行階段，可用來
部署、運作與擴展代理程式應用程式。Agent Runtime 抽象化了
底層基礎架構，讓您能專注於代理程式邏輯，而非
營運作業。

Agent Runtime 讓您可以：

- 透過代管執行階段與端對端管理功能[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)並擴展代理程式。
- 透過建置期安裝指令碼自訂代理程式的容器映像，安裝系統相依性。
- 使用 VPC-SC 合規以及驗證與 IAM 設定等安全功能。
- 存取模型與工具，例如[函式
  呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。
- 部署使用[不同語言與
  框架](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime#supported-frameworks)建構的代理程式，以及 [Agent2Agent 開放通訊協定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt)。

> [!NOTE]
> **注意：**由於 Agent Runtime 的名稱歷經多次變更，為維持向後相容性，API 參考文件中該資源的名稱為 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)。

## 在 Agent Runtime 上建立與部署

在 Agent Runtime 上建構代理程式的工作流程如下：

1. [**設定環境**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)：設定您的 Google Cloud 專案，並安裝最新版的 Agent Platform SDK for Python。
2. [**開發代理程式**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)：開發一個可部署在 Agent Runtime 上的代理程式。
3. [**部署代理程式**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)：將代理程式部署到 Agent Runtime 代管執行階段。
4. [**使用代理程式**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)：傳送 API 請求來查詢代理程式。
5. [**管理已部署的
   代理程式**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents)：管理與刪除您已部署到 Agent Runtime 的代理程式。

## 支援的語言與框架

只要代理程式應用程式可以容器化並符合[執行階段
合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)，Agent Runtime 就支援部署以任何程式
語言與代理程式框架撰寫的代理程式：

- **從容器映像部署**：如果您已為代理程式建構容器映像，
  您可以直接從 Artifact Registry 將其部署到 Agent Runtime。
  如需詳細資訊，請參閱
  [從容器映像部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-container-image)。

- **從 Dockerfile 部署**：如果您有已容器化的原始碼，您可以
  隨原始檔案一併提供 `Dockerfile`。Agent Runtime 會自動建構並
  部署容器映像。如需詳細資訊，請參閱
  [從 Dockerfile 部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-dockerfile)。

針對支援的語言與框架，另有更高層級的工具與 SDK
可簡化部署。下表說明 Agent Runtime 對各種代理程式框架提供的支援等級：

| 支援等級 | 代理程式框架 |
|---|---|
| **自訂範本**：您可以調整自訂範本，讓您的框架支援部署到 Agent Runtime。如需部署自訂容器，請參閱[執行階段合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。 | [CrewAI](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_crewai_agent_engine_customized_template.ipynb)、[自訂框架](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt) |
| **Agent Platform SDK 整合**：Agent Runtime 在 Agent Platform SDK 與文件中，為每個框架提供代管範本。 | [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt)、[LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt)、[AG2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt)、[LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt) |
| **完整整合**：各項功能已整合，可跨框架、Agent Runtime 與更廣泛的 Google Cloud 生態系運作。 | [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt) - **Python**：使用 [`adk` CLI](https://adk.dev/api-reference/cli/#adk-deploy-agent-engine) 部署。 - **Go**：使用 [`adkgo` CLI](https://github.com/google/adk-go) 部署。 |

## 使用 Agents CLI 在正式環境中部署

[影片](https://www.youtube.com/watch?v=ECYKo70pPNc)

[Agents CLI](https://google.github.io/agents-cli/) 是 Agent Platform 的統一
命令列介面與技能組。
它為程式設計代理程式與開發人員提供一條可預測的 Agent Development Lifecycle 路徑：建立範本、評估、部署、發佈與觀察。
Agents CLI 提供以下功能：

- **預先建構的代理程式範本：**ReAct、RAG、多代理程式等範本。
- **互動式 Playground**：測試您的代理程式並與之互動。
- **自動化基礎架構**：使用 [Terraform](https://cloud.google.com/docs/terraform) 簡化資源管理。
- **CI/CD 管線**：利用 Cloud Build 的自動化部署工作流程。
- **可觀測性**：內建支援 Cloud Trace 與 Cloud Logging。

如需開始使用，請參閱
[快速入門](https://google.github.io/agents-cli/)。

## 使用案例

如需透過端對端範例了解 Agent Runtime，請參閱下列
資源：

### 點按展開使用案例

| 使用案例 | 說明 | 連結 ||
|---|---|---|---|
| 透過連接公開 API 建構代理程式 | 在貨幣之間換算。建立一個連接到貨幣兌換應用程式的函式，讓模型能針對「今天歐元兌美元的匯率是多少？」等查詢提供準確答案。 | [Agent Platform SDK (Python) 筆記本 - Intro to Building and Deploying an Agent with Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/intro_agent_engine.ipynb) |
| 透過連接公開 API 建構代理程式 | 設計社區太陽能計畫。找出潛在地點、查詢相關政府機關與供應商，並檢視衛星影像以及地區與建築物的太陽能潛力，找出安裝太陽能板的最佳位置。 | [Agent Platform SDK (Python) 筆記本 - Building and Deploying a Google Maps API Agent with Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_google_maps_agent.ipynb) |
| 透過連接資料庫建構代理程式 | 與 AlloyDB 及 Cloud SQL for PostgreSQL 整合。 | [部落格文章 - Announcing LangChain on Gemini Enterprise Agent Platform for AlloyDB and Cloud SQL for PostgreSQL](https://cloud.google.com/blog/products/databases/alloydb-and-cloudsql-for-postgresql-on-langchain-on-vertex-ai) [Agent Platform SDK (Python) 筆記本 - Deploying a RAG Application with Cloud SQL for PostgreSQL to Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_cloud_sql_pg_rag_agent.ipynb) [Agent Platform SDK (Python) 筆記本 - Deploying a RAG Application with AlloyDB for PostgreSQL to Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_alloydb_rag_agent.ipynb) |
| 透過連接資料庫建構代理程式 | 使用能存取您資料庫中資料的工具建構代理程式。 | [Agent Platform SDK (Python) 筆記本 - Deploying an Agent with Agent Runtime and MCP Toolbox for Databases](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_mcp_toolbox_for_databases.ipynb) |
| 透過連接資料庫建構代理程式 | 使用自然語言查詢並理解結構化資料存放區。 | [Agent Platform SDK (Python) 筆記本 - Building a Conversational Search Agent with Agent Runtime and RAG on Agent Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_vertex_ai_search_rag_agent.ipynb) |
| 透過連接資料庫建構代理程式 | 使用自然語言查詢並理解圖形資料庫 | [部落格文章 - GenAI GraphRAG and AI agents using Agent Runtime with LangChain and Neo4j](https://www.googlecloudcommunity.com/gc/Cloud-Product-Articles/GenAI-GraphRAG-and-AI-agents-using-Vertex-AI-Reasoning-Engine/ta-p/789066) |
| 透過連接資料庫建構代理程式 | 使用自然語言查詢並理解向量儲存庫 | [部落格文章 - Simplify GenAI RAG with MongoDB Atlas and Agent Runtime](https://www.mongodb.com/developer/products/atlas/ragdeployment-vertex-ai-reasoning-engine/) |
| 使用 ADK 建構代理程式 | 使用 ADK 建構與部署代理程式。 | [Agent Development Kit -- Deploy to Agent Runtime](http://google.github.io/adk-docs/deploy/agent-engine) |
| 使用 ADK 建構代理程式 | 使用 OSS 框架建構代理程式 | 使用 OneTwo 開源框架建構與部署代理程式。 | [部落格文章 - OneTwo and Agent Runtime: exploring advanced AI agent development on Google Cloud](https://www.googlecloudcommunity.com/gc/Community-Blogs/OneTwo-and-Vertex-AI-Reasoning-Engine-exploring-advanced-AI/ba-p/788254) |
| 使用 ADK 建構代理程式 | 使用 OSS 框架建構代理程式 | 使用 LangGraph 開源框架建構與部署代理程式。 | [Agent Platform SDK (Python) 筆記本 - Building and Deploying a LangGraph Application with Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tutorial_langgraph.ipynb) |
| 偵錯與最佳化代理程式 | 使用 OpenTelemetry 與 Cloud Trace 建構並追蹤代理程式。 | [Agent Platform SDK (Python) 筆記本 - Debugging and Optimizing Agents: A Guide to Tracing in Agent Runtime](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/tracing_agents_in_agent_engine.ipynb) |
| 使用 A2A 通訊協定建構多代理程式系統（預覽） | 建構可互通的代理程式，無論其框架為何，都能與其他代理程式溝通與協作。 | 如需詳細資訊，請參閱 [A2A 通訊協定文件](https://a2a-protocol.org/)。 |

## 支援的地區

請參閱
[地點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)，
查看 Agent Runtime 支援地區的清單。

## 配額

請參閱[配額與系統
限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas)，查看
Agent Runtime 的配額資訊。

## 定價

如需 Agent Runtime 的定價資訊，請參閱 [Gemini Enterprise Agent Platform
定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

## 遷移至用戶端型 SDK

在 Agent Platform SDK 2.0.1 版中，`agent_engines` 模組經過重構，並更名為獨立套件 `google-cloud-agentplatform`（`agentplatform`）底下的個別模組（例如 `runtimes`、`sessions`、`sandboxes` 與 `memory_banks`）。此 SDK 採用用戶端型設計，主要基於以下關鍵原因：

- 與 [ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)（ADK）及 Google Gen AI SDK（`google-genai`）在標準型別表示方式上保持一致。這能確保不同 SDK 之間以一致且標準化的方式表示資料型別，簡化互通性並減少轉換成本。
- 針對多專案、多地點應用程式中的 Google Cloud 參數，提供用戶端層級的範圍界定。這讓應用程式能透過為每個用戶端執行個體（`client = agentplatform.Client(project=..., location=...)`）設定其專屬的專案與地點設定，管理跨不同 Google Cloud 專案與地理位置的資源互動。
- 提升 Gemini Enterprise Agent Platform 服務的可探索性與凝聚性（`client.runtimes`、`client.sessions`、`client.sandboxes` 與 `client.memory_banks`）。
- 提供一個輕量、解耦的套件（`google-cloud-agentplatform`），專為代理程式工作負載量身打造，同時生成式 AI 模組則遷移至 Google Gen AI SDK（`google-genai`）。

如需遷移至新 SDK 結構的詳細說明，請參閱下列指南：

- [Agent Runtime SDK 遷移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration.md.txt)：從 `vertexai.agent_engines` 遷移至 `agentplatform.Client().runtimes`。
- [Agent Platform SDK for Python：2.0.1 版遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt)：涵蓋套件解耦、模組淘汰，以及將生成式 AI 模組遷移至 Google Gen AI SDK 的整體指南。

## 後續步驟

指南

### [Agent Platform Runtime 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)


設定您的環境以使用 Agent Platform Runtime。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


取得 Agent Platform 開發支援。
