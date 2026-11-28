---
title: "使用 Gemini Enterprise Agent Platform 建構、擴展、治理與最佳化"
original_title: "Build, scale, govern, and optimize with Gemini Enterprise Agent Platform"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform"
lastmod: "2026-11-11T17:44:37+00:00"
---

# 使用 Gemini Enterprise Agent Platform 建構、擴展、治理與最佳化

**Gemini Enterprise Agent Platform** 是我們開放且全方位的平台，讓企業能以企業資料為基礎，快速建構、擴展、治理並最佳化企業級代理程式。它提供全端基礎架構與豐富的開發人員選擇，協助您將應用程式與工作流程轉變為強大、可靠且具全球規模的代理式系統。

[API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)
[在 Agent Studio 中開始使用](https://console.cloud.google.com/agent-platform/studio)
[取得 API 金鑰](https://console.cloud.google.com/agent-platform/studio/settings/api-keys)
![](https://www.gstatic.com/images/branding/productlogos/gemini_2025/v1/192px.svg)

## 建構生產就緒代理程式所需的一切

### 建構

- 使用 Agent Platform 建構 瞭解您可以使用哪些不同的工具與服務，透過 Agent Platform 建構代理程式。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)
- Agent Development Kit Agent Development Kit (ADK) 是一個模組化、與模型無關的框架，旨在讓建構與部署複雜 AI 代理程式的體驗，就像標準軟體開發一樣自然。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)
- Agent Garden 探索 Google 預先建構的代理程式庫。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt)
- Agent Studio 用於設計複雜多代理程式推理迴圈的低程式碼畫布。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt)
- Skill Registry Skill Registry 是一個安全、私密且低延遲的存放庫，用於管理與探索代理程式技能。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt)
- RAG Engine RAG Engine 協助您安全地將私有資料連接到 LLM，透過為模型提供相關且富含脈絡的資訊，減少幻覺並提升答案準確度。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)
- Vector Search Vector Search 是一個 AI 原生的搜尋引擎，將儲存與檢索整合為單一可擴展、自動調校的平台，簡化您為 AI 應用程式儲存、搜尋與管理資料的方式。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup.md.txt)
- Managed Agents API 一個以設定為導向、REST 優先的 API，用於在全代管沙箱中建構自主代理程式。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)

### 擴展

- 部署代理程式 使用 Python SDK、原始碼檔案或容器映像，在 Agent Engine 上部署代理程式。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)
- 管理已部署的代理程式 管理與更新已部署的代理程式，包括擴展與資源分配。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)
- 使用代理程式 透過 API 或 SDK 與已部署的代理程式互動。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)
- Agent Platform Sessions 管理多輪互動的對話工作階段與狀態。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)
- Agent Platform Memory Bank 儲存與擷取代理程式的長期記憶，以維持脈絡。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)
- 設定 Memory Bank 為您的代理程式設定並初始化 Memory Bank。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)
- 產生記憶 從代理程式互動中擷取並儲存記憶。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)
- 擷取記憶 擷取已儲存的記憶，為代理程式執行提供脈絡。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt)

### 治理

- Agent Gateway 用於路由、保護與監控代理程式流量的集中式閘道。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)
- 語意治理 設定政策，確保代理程式行為安全且符合法規。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)
- 內容安全 監控並篩選代理程式的輸入與輸出，確保安全與防護。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt)
- 身分與 IAM 使用 Google Cloud IAM 管理代理程式的存取控制與權限。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/assign-identity-iam)
- 分享代理程式 安全地跨專案或組織分享代理程式。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/share-agent.md.txt)

### 最佳化

- 代理程式評估 瞭解評估概念，以及如何評估代理程式效能。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)
- 可觀測性總覽 監控代理程式的健康狀態、延遲與資源用量。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)
- 追蹤 透過詳細的執行追蹤，為複雜的推理迴圈與工具呼叫除錯。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)
- 拓撲 將代理程式架構與相依性圖形視覺化。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/topology)
- 離線評估 在靜態資料集上執行評估，衡量品質與延遲。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline.md.txt)
- 模擬評估 模擬使用者互動，並依自訂標準評估代理程式行為。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-simulated.md.txt)
- 線上監控 在生產環境中持續監控並評估代理程式效能。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online.md.txt)
- 最佳化提示詞 自動調校並最佳化提示詞，提升代理程式回應品質與效率。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/optimize-agent.md.txt)

## 為開發人員而建，為企業而設計

- Gemini 為複雜代理式工作流程與程式開發最佳化的進階推理優先模型。包含 Gemini 3.1 Pro 與 Gemini 3 Flash。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#gemini-models)
- Veo 高品質影片生成模型，能從文字或圖片提示詞建立電影級影片。包含 Veo 3.1。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#veo-models)
- Lyria 從簡單的文字與圖片提示詞產生完整長度的音樂曲目與音訊片段。包含 Lyria 3。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#lyria-models)
- 合作夥伴模型 存取以代管 API 形式提供的精選第三方模型。包括 Claude、Grok 與 Mistral。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)
- 開放模型 從多種開放權重模型中選擇，並挑選最佳的服務選項。包括 Llama、DeepSeek、Mistral 與 Qwen。 [](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)

## 瞭解更多 Agent Platform 資訊

如需跨 Google Cloud 產品的高階產品總覽與行銷資訊，請造訪 Gemini Enterprise Agent Platform 產品頁面。
[前往 Agent Platform 產品頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform)
