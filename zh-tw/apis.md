---
title: "API"
original_title: "APIs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 提供模型 API、平台 REST 與 RPC API、用戶端程式庫，以及命令列工具，協助你建構、部署及管理 AI agent、生成式 AI 應用程式與機器學習工作流程。本頁彙整 Agent Platform 中重要的模型 API 參考資料——例如 GenerateContent API、Interactions API、Gemini Live API，以及用於嵌入、微調與評估的 API——還有 RAG 與平台 SDK 參考資料。

<br />

## 模型 API

與 Gemini 及其他生成式 AI 模型互動，進行文字與多模態生成、即時串流、嵌入、自訂與評估。

### [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)


使用 Gemini 模型，以標準或串流回應生成文字與多模態內容。

### [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)


使用統一、具狀態且支援串流的介面，與模型和 agent 互動。

### [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt)


與 Gemini 模型進行低延遲、雙向的語音與視訊互動串流。

### [Embeddings API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt)


產生文字與多模態嵌入，用於語意搜尋、分類與檢索。

### [Tuning API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt)


使用監督式微調，自訂模型行為。

### [Gen AI 評估 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt)


使用評分標準與指標，以程式化方式評估生成式 AI 模型與 agent。

<br />

## RAG API

使用檢索增強生成（RAG），讓模型回應有所依據，並將 agent 連接到外部資料來源。

### [RAG API v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt)


使用 RAG Engine 管理 RAG 語料庫、匯入檔案，並檢索相關脈絡。

### [RAG 的檢索與生成輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained.md.txt)


瞭解檢索查詢與接地生成回應的結構。

## 平台 API

使用 SDK、命令列工具與服務層級 API，管理
Agent Platform 資源、基礎架構與開發環境。

### [用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt)


使用 Python、Go、Java、Node.js 與 C# 的 Google Gen AI SDK 與 Agent Platform SDK 進行開發。

### [REST API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)


探索 Agent Platform 服務的全部 HTTP REST 資源與方法。

### [RPC API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc.md.txt)


查看 Agent Platform 的 gRPC 服務定義與 protocol buffer 訊息。

### [gcloud CLI 參考資料](https://docs.cloud.google.com/sdk/gcloud/reference/ai.md.txt)


從命令列管理 Agent Platform 資源。

### [快速模式的 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference.md.txt)


使用精簡的 REST 端點與 API 金鑰，快速建立原型並測試生成式 AI 功能。

### [MCP 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/use-agent-platform-mcp.md.txt)


將 Model Context Protocol（MCP）用戶端與 agent 連接到 Agent Platform 工具。

### [Agent Retrieval](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest.md.txt)


建構、管理及查詢大規模向量相似度搜尋索引。

### [Agent Gateway](https://docs.cloud.google.com/service-mesh/docs/reference/network-services/rest/v1/projects.locations.agentGateways.md.txt)


設定並治理 agent、MCP 伺服器與外部工具之間的網路流量。

### [Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference.md.txt)


使用 REST、RPC、CLI 與用戶端程式庫，管理筆記本執行個體與開發環境。

<br />
