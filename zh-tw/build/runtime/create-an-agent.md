---
title: "建立代理程式"
original_title: "Create an agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent"
lastmod: "2026-11-20T00:25:16+00:00"
---

## 總覽

Agent Platform 支援部署以各種框架建構的代理程式。
開始之前，您必須先開發一個可部署到平台上的代理程式。

您也可以使用 Google 建構的預建代理程式，例如用於自主程式碼安全性的
[CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)
與用於多步驟研究綜整的 [Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)，或從
[Agent Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt) 中的預建範例著手。

Agents API 讓開發人員能從設定建構及部署代理程式。
這些代理程式在受保護的 Linux 沙箱中執行，運用
Antigravity harness，並提供工具與技能的存取能力。如需受管理代理程式的更多資訊，請參閱
[Agent Platform 上的 Managed Agents API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)。

開發代理程式最簡單的方式，是使用我們提供的框架專用範本之一。這些範本會處理代理程式
開發的常見面向，例如序列化物件，以及將初始化程式碼與
執行程式碼分開。我們為下列框架提供範本：

| Framework | 說明 |
|---|---|
| [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt) | 依據 Google 內部最佳做法設計，適合建構 AI 應用程式的開發人員，或需要快速建立原型並部署穩健代理程式解決方案的團隊。 |
| [Agent2Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt)（預覽） | [Agent2Agent (A2A) 通訊協定](https://a2a-protocol.org/) 是一項開放標準，旨在讓 AI 代理程式之間能無縫溝通與協作。 |
| [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt) | 因具備預先定義的設定與抽象，基本使用案例較容易實作。 |
| [LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt) | 以圖形為基礎定義工作流程的方法，具備進階的人機協作（human-in-the-loop）與倒轉／重播功能。 |
| [AG2 (formerly AutoGen)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt) | AG2 提供多代理程式對話框架，作為建構 LLM 工作流程的高階抽象。 |
| [LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt)（預覽） | LlamaIndex 的查詢管線提供高階介面，可建立檢索增強生成（Retrieval-Augmented Generation，RAG）工作流程。 |

如果您的使用案例不符合任何一個框架專用範本，您
可以[開發自己的自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)。

## Agent2Agent (A2A) 通訊協定

如果您正在建構多代理程式系統，我們強烈建議您檢視 [A2A
通訊協定](https://a2a-protocol.org/)。A2A 通訊協定是一項開放標準，
讓 AI 代理程式之間能無縫溝通與協作，無論其
底層框架為何。它已於 [2025 年 6 月由 Google Cloud 捐贈給 Linux
Foundation](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/)。
如要使用 A2A SDK 或試用範例，請查看 [GitHub
存放區](https://github.com/a2aproject/A2A)。

## 為平台建構

在建立要在 Agent Platform 上執行的代理程式時，請記住
您的代理程式是在受管理環境中執行。為確保相容性，請遵循
下列模式：

- **物件序列化**：平台會序列化您的代理程式物件以部署它。請確保您的代理程式狀態與工具可序列化（例如，避免在代理程式狀態中保留開啟的檔案控制代碼或網路 socket）。
- **生命週期分離**：將代理程式的初始化邏輯（載入模型、設定工具）與其執行邏輯（處理查詢）分開。提供的範本會自動處理這一點。

## 後續步驟

Guide

### [建立自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)


使用 Agent Platform Runtime 建立自訂代理程式。

Overview

### [Agent Platform 上的 Managed Agents API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)


瞭解 Agent Platform 上的 Managed Agents API，這是一個以設定為導向、REST 優先的環境，用於建構自主代理程式。

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


依據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

Guide

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

Resource

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
