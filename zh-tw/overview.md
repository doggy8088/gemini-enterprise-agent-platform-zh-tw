---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

[影片](https://www.youtube.com/watch?v=j8qW5poBkEU) Gemini Enterprise Agent Platform 是整合式平台，可用於建構、部署、治理與最佳化企業級 AI 代理程式及以模型為基礎的解決方案。它由 Vertex AI 演進而來，支援完整的 AI 生命週期，從存取超過 200 個基礎模型，到部署與管理您的代理程式。

<br />

Agent Platform 以符合您現況的方式提供服務，備有適合各種技能程度的工具：

- **低程式碼開發：**
  - **Agent Studio：** 無需撰寫程式碼即可設計代理程式並與模型互動。
- **以程式碼為基礎的開發：**
  - **Colab Enterprise Notebooks：** 進行以程式碼為基礎的開發、資料分析與實驗。
  - **Agent Development Kit：** 以這個模組化、與模型無關的架構，建構能進行複雜推理與工具使用的精密代理程式。

為了滿足企業需求，Agent Platform 內建整合式安全性與治理功能。Agent Identity 可讓您為代理程式授予精細的權限。Agent Gateway 結合 Model Armor，可保護所有代理程式互動、執行執行階段政策，並協助防範威脅、確保營運合規。


## Gemini Enterprise Agent Platform 元件

![Agent Platform 圍繞四大支柱組織而成：建構、擴展、治理與最佳化。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/gemini-enterprise-agent-platform.svg) **圖 1：** Agent Platform 圍繞四大支柱組織而成：建構、擴展、治理與最佳化。

Gemini Enterprise Agent Platform 圍繞四大關鍵支柱組織而成：

- [建構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt#build)
- [擴展](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt#scale)
- [治理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt#govern)
- [最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt#optimize)

### 建構

使用這些工具與服務來設計、製作原型與開發您的 AI 代理程式。

- [**Agent Development Kit：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt) 用於建構與部署複雜 AI 代理程式的模組化、與模型無關的架構。
- [**Agent Studio：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt) 低程式碼視覺化畫布，用於設計、製作原型與管理代理程式推理迴圈與工作流程。
- [**Agent Garden：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt) 預先建構的代理程式與範本程式庫，可加速開發。
- [**CodeMender：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt) 自主式 AI 程式碼安全代理程式，可在您的程式碼庫中找出、驗證並修正漏洞。
- [**Model Garden：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 存取 Google 的前沿模型（例如 Gemini 模型）、第三方與開放原始碼模型。
- [**Gemini Enterprise Agent Platform 上的 RAG Engine：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 將私有企業資料安全地連接至 LLM，以提升答案準確度並減少幻覺。
- [**Vector Search：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt) AI 原生搜尋引擎，用於為 AI 應用程式儲存、搜尋與管理資料。
- [**Agent Platform 上的 Managed Agents API：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt) 以設定為導向、REST 優先的 API，可在全代管沙箱中建構自主代理程式。使用 **Agents API** 建立與管理代理程式設定及掛載了技能與構件等來源的沙箱環境，並使用 **Interactions API** 在執行階段直接與您部署的代理程式互動。

### 擴展

在高效能、有狀態的執行階段環境中部署與管理您的代理程式。

- [**使用 Agent Runtime 擴展代理程式：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale.md.txt) 用於部署與管理代理程式的高效能、可擴展執行階段環境，支援次秒級冷啟動與長時間執行的代理程式等功能。
- [**Agent Platform Sessions：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) 管理單一代理程式互動中的有狀態資料與上下文。
- [**Agent Platform Memory Bank：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt) 讓代理程式擁有持久記憶，並能在多個工作階段之間回想資訊。
- [**程式碼執行：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt) 讓 AI 代理程式在安全沙箱環境中產生並執行 Python 程式碼，以進行計算、資料分析與其他複雜邏輯。

### 治理

以企業級控制與政策，保護、編目與治理您的代理程式。

- [**Agent Registry：**](https://docs.cloud.google.com/agent-registry/overview.md.txt) 集中式目錄，用於在整個組織中探索、追蹤與管理所有代理程式、工具與 MCP 伺服器。
- [**Agent Identity：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 為每個代理程式提供全代管的專屬身分，實現安全的存取控制與稽核。
- [**Agent Gateway：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 集中式政策執行點，可治理所有代理程式工具呼叫、管理驗證並套用安全性政策。
- [**治理政策：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt) 包括內容保護與語意治理，可降低資料外洩等風險並確保合規。
- [**AI 威脅與漏洞掃描：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-security-findings.md.txt) 專為代理式系統設計的即時威脅偵測與漏洞掃描。
- [**AI Content Detection API：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/ai-content-detection.md.txt) 提供識別 AI 產生內容的方法，以支援負責任的媒體治理。

### 最佳化

評估、監控與改進您的代理程式，確保高品質與可靠性。

- [**代理程式評估：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt) 使用 Multi-Turn AutoRaters 與線上流量 Online Evaluation 等工具，系統化地評估代理程式品質。
- [**模擬與評估代理程式行為：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-simulated.md.txt) 產生合成測試情境，並以可設定的人物誌模擬多輪使用者互動，對代理程式邏輯進行壓力測試。
- [**可觀測性：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt) 全面的監控、記錄與追蹤工具，包括 Unified Trace Viewer，可詳細呈現代理程式的推理與效能，以利有效偵錯。
- [**最佳化代理程式提示詞：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/optimize-agent.md.txt) 透過分析失敗模式並提出針對性的更新，以程式化方式改進代理程式系統指令與工具說明。

## 如何使用本文件

Agent Platform 文件依章節組織，協助您找到所需資訊。

使用導覽分頁探索平台的不同領域：

- **Studio**：探索如何使用 Agent Studio 進行提示詞設計、模型微調，以及其他以 UI 為基礎的模型互動。
- **Agents**：探索如何使用 Agent Platform 的代理程式架構與工具，為企業用途建構、部署與管理 AI 代理程式。
- **Models**：瞭解 Agent Platform 中可用的生成式 AI 模型，包括 Gemini 模型，以及如何在應用程式中使用這些模型。
- **Notebooks**：尋找使用 Colab Enterprise notebooks 進行以程式碼為基礎的模型開發、資料分析與實驗的相關資訊。

## 後續步驟

Overview

### [建構總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


瞭解如何在 Google Agent Platform 中建構代理程式。

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


瞭解依您的開發需求在 Agent Platform Runtime 上部署代理程式的五種方式。

Guide

### [常見用途](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents.md.txt#common_use_cases)


探索代理程式的常見用途。
