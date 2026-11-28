---
title: "使用 Gemini Enterprise Agent Platform 建構"
original_title: "Build with Gemini Enterprise Agent Platform"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build"
lastmod: "2026-11-20T00:25:16+00:00"
---

[影片](https://www.youtube.com/watch?v=eIBrvOUbufY)

Gemini Enterprise Agent Platform 提供最全方位的代理程式建構方式，專為配合您目前的起點而設計。

您可以使用 Agent Development Kit (ADK)——一套用於開發與部署 AI 代理程式的開源框架——或是您選擇的任何其他開源框架。您可以使用 Gemini 模型，或任何可透過 Gemini Enterprise Agent Platform Model Garden 存取的其他模型。

Agent Platform 提供一整套 Google Cloud 工具與連線功能，包括 RAG、進階搜尋、接地服務與地圖。Agent Platform 也確保與生態系無縫整合，支援透過 Model Context Protocol (MCP) 與 Agent-to-Agent (A2A) 通訊協定進行跨代理程式協作，讓代理程式能輕鬆連結整個企業。

## 在主控台中建立代理程式

總覽

### [Agent Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt)


探索 Agent Garden 中預先建構的代理程式。

總覽

### [Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt)


使用 Agent Studio 建構您的代理程式。

## Agent Platform 上的 Managed Agents API（預覽）

總覽

### [Managed Agents API on Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)


瞭解 Agent Platform 上的 Managed Agents API，這是一個以設定為導向、REST 優先的環境，用於建構自主代理程式。

指南

### [建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)


瞭解如何使用 REST API 建立、更新、列出、取得與刪除代理程式。

指南

### [與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)


瞭解如何在執行階段與代理程式互動、管理工作階段狀態，並動態覆寫設定。

參考資料

### [Managed Agents API on Agent Platform 沙箱環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)


瞭解隔離的沙箱容器、權限，以及預先安裝的套件與工具。

## 使用框架建立代理程式

使用熱門開源框架或 Google 提供的 ADK，以程式碼優先的方式建立代理程式。

### 開始使用

快速入門

### [Agent Platform Runtime 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt)


使用 Python SDK 建立代理程式。

快速入門

### [Agent Platform Runtime 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk.md.txt)


使用 Agent Development Kit (ADK) 建立代理程式。

指南

### [Agent Platform Runtime 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)


設定您的環境以使用 Agent Platform Runtime。

總覽

### [建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)


瞭解如何使用 Agent Platform Runtime 建立代理程式。

### 框架

總覽

### [Agent Development Kit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)


使用 Agent Development Kit (ADK) 建立、部署並協調編排代理式架構，從簡單工作到複雜工作流程皆可。

指南

### [建立 Agent2Agent 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt)


使用 Agent Platform Runtime 建立 Agent2Agent 代理程式。

指南

### [建立 Agent Development Kit 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)


使用 Agent Platform Runtime 建立 Agent Development Kit 代理程式。

指南

### [建立 AG2 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt)


使用 Agent Platform Runtime 建立 AG2 代理程式。

指南

### [建立自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)


使用 Agent Platform Runtime 建立自訂代理程式。

指南

### [建立 LangChain 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt)


使用 Agent Platform Runtime 建立 LangChain 代理程式。

指南

### [建立 LangGraph 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt)


使用 Agent Platform Runtime 建立 LangGraph 代理程式。

指南

### [建立 LlamaIndex Query Pipeline 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt)


使用 Agent Platform Runtime 建立 LlamaIndex Query Pipeline 代理程式。

## 驗證

指南

### [使用三方 OAuth 進行驗證](https://docs.cloud.google.com/iam/docs/auth-with-3lo.md.txt)


使用驗證管理工具，透過三方 OAuth 向服務進行驗證。

指南

### [使用雙方 OAuth 進行驗證](https://docs.cloud.google.com/iam/docs/auth-with-2lo.md.txt)


使用驗證管理工具，透過雙方 OAuth 向服務進行驗證。

指南

### [使用 API 金鑰進行驗證](https://docs.cloud.google.com/iam/docs/auth-with-api-key.md.txt)


使用驗證管理工具，透過 API 金鑰向服務進行驗證。
