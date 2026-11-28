---
title: "擴展"
original_title: "Scale"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 提供下列功能，協助您在正式環境中無縫擴展代理程式。

將 AI 代理程式導入正式環境，需要高效能的執行階段，以及一套系統化的方法來持續改進。隨著組織建構複雜、動態的應用程式，Agent Platform 提供全代管環境，讓開發人員能在全球規模下處理測試、發布管理與可靠性，讓團隊能完全專注於應用程式的建立。平台在四個關鍵領域提供不可或缺的服務：

- **無伺服器效率：** 利用全代管的 Agent Runtime 部署與擴展代理程式，無須管理底層基礎架構，並透過內建的可觀測性確保可靠效能。
- **脈絡管理：** 利用 Agent Platform Sessions 與 Agent Platform Memory Bank 維持持續對話的狀態，並擷取可長期保存的記憶，實現高度個人化且自然的使用者互動。
- **持續提升品質：** 利用 Example Store 與 Evaluation Service 測試、監控並追蹤代理程式行為，建立持續的意見回饋迴圈與資料飛輪，隨時間反覆精進代理程式效能。
- **安全的沙箱執行：** 讓代理程式透過動態 Code Execution 與 Agent Platform Computer Use 安全地解決複雜的運算問題並自動化工作流程，使其能執行指令碼，或模擬人類與圖形介面的互動方式。

## Agent Runtime

部署、營運並擴展代理式應用程式。

### 部署與管理代理程式

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


瞭解如何依據您的開發需求，以五種方式在 Agent Platform Runtime 上部署代理程式。

Guide

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署至 Agent Platform 代管執行階段的代理程式。

Guide

### [管理代理程式存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt)


瞭解如何管理部署在 Agent Platform 上的代理程式存取權，例如代理程式身分、服務帳戶、API 金鑰與 OAuth 用戶端。

### 監控代理程式

Guide

### [設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)


瞭解如何為代理程式啟用 Cloud Trace 並查看追蹤記錄，以分析查詢回應時間與已執行的作業。

Guide

### [設定記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt)


瞭解如何為部署在 Agent Platform 上的代理程式設定 Cloud Logging。

Guide

### [設定監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt)


瞭解如何使用內建指標、自訂指標與快訊，監控 Agent Platform 中的代理程式。

### 使用代理程式

Guide

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


透過 Agent Platform Runtime 使用代理程式。

Guide

### [使用自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt)


透過 Agent Platform Runtime 使用自訂代理程式。

Guide

### [使用 LangChain 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt)


透過 Agent Platform Runtime 使用 LangChain 代理程式。

Guide

### [使用 LangGraph 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt)


透過 Agent Platform Runtime 使用 LangGraph 代理程式。

Guide

### [使用 LlamaIndex Query Pipeline 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent.md.txt)


透過 Agent Platform Runtime 使用 LlamaIndex Query Pipeline 代理程式。

Guide

### [使用 Agent2Agent 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent.md.txt)


透過 Agent Platform Runtime 使用 Agent2Agent 代理程式。

Guide

### [使用 Agent Development Kit 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt)


透過 Agent Platform Runtime 使用 Agent Development Kit (ADK) 代理程式。

Guide

### [使用 AG2 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt)


透過 Agent Platform Runtime 使用 AG2 代理程式。

### 安全性與效能

Guide

### [使用 IAM 代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)


瞭解如何使用 Identity Access Management (IAM) 代理程式身分，為 Agent Platform 提供安全性與存取管理功能。

Guide

### [透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Agent Runtime 流量，實現安全且受治理的連線。

Guide

### [使用雙向串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt)


瞭解如何使用雙向串流，透過 Agent Platform 建構即時應用程式。

Guide

### [最佳化並擴展 Agent Platform Runtime 效能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale.md.txt)


瞭解使用部署參數最佳化並擴展 Agent Platform Runtime 效能的最佳做法。

Guide

### [搭配 Agent Platform Runtime 使用 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface.md.txt)


瞭解如何設定 Private Service Connect (PSC) 介面，將代理程式安全連線至您的 VPC 並管理網際網路存取。

## Sessions

儲存使用者與代理程式之間的個別互動。
Overview

### [Sessions 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)


瞭解如何使用工作階段，維持與代理程式的對話狀態。

Guide

### [使用 Agent Development Kit 管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk.md.txt)


瞭解如何使用 Agent Development Kit 管理工作階段。

Guide

### [使用主控台或 API 呼叫管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api.md.txt)


瞭解如何使用主控台或 API 呼叫管理工作階段。

Guide

### [使用 IAM Conditions 控制工作階段存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt)


瞭解如何使用 IAM Conditions 控制工作階段存取權。

## Feedback service

Overview

### [Feedback service 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service.md.txt)


收集、管理並追蹤使用者的質性意見回饋，以及系統事件與遙測資料。

Guide

### [使用 Python SDK 或 REST API 管理意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/manage-with-sdk-or-api.md.txt)


瞭解如何使用 Python SDK 或 REST API 管理意見回饋項目與意見回饋脈絡。

Guide

### [在主控台中查看意見回饋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service/view-with-ui.md.txt)


瞭解如何在 的「Traces」分頁上，查看收到的最終使用者意見回饋與追蹤事件。

## Agent Platform Memory Bank

儲存並擷取工作階段中的資訊，讓代理程式互動更個人化

### 開始使用

Overview

### [Memory Bank 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)


瞭解如何使用 Memory Bank 儲存長期使用者偏好與事實。

Quickstart

### [Memory Bank API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt)


開始使用 Memory Bank API，管理長期記憶。

Quickstart

### [Agent Development Kit 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)


建構能回想使用者偏好的 ADK 代理程式。

Guide

### [設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)


瞭解如何設定 Memory Bank。

### 管理記憶

Guide

### [產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)


瞭解如何在 Memory Bank 中產生記憶。

Guide

### [擷取事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events.md.txt)


瞭解如何將事件擷取至 Memory Bank。

Guide

### [記憶設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles.md.txt)


瞭解如何在 Memory Bank 中使用記憶設定檔。

Guide

### [擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt)


瞭解如何擷取已產生與已上傳的記憶。

Guide

### [檢查記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)


瞭解如何檢查記憶修訂版本。

Guide

### [使用 IAM Conditions 控制 Memory Bank 存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt)


瞭解如何使用 IAM Conditions 控制 Memory Bank 存取權。

## Code Execution

在安全、隔離且代管的沙箱環境中執行程式碼
Overview

### [Code Execution 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt)


取得 Code Execution 的總覽。

Quickstart

### [Code Execution 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-quickstart.md.txt)


開始使用 Code Execution。

## 企業安全性

下表顯示各 Agent Platform 服務支援哪些企業安全性功能：

| Security feature | Agent Runtime | Agent evaluation | Sessions | Memory Bank | Example Store | Code Execution |
|---|---|---|---|---|---|---|
| [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt) | Yes | Yes | Yes | Yes | No | Yes |
| [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt) | Yes | Yes | Yes | Yes | No | Yes |
| [Data residency (DRZ)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt) at rest | Yes | Yes | Yes | Yes | No | Yes |
| [HIPAA](https://cloud.google.com/security/compliance/hipaa) | Yes | Yes | Yes | Yes | Yes | Yes |
| [Access Transparency in Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-transparency.md.txt) | Yes | No | Yes | Yes | No | No |
| Access Approval | Yes | No | Yes | Yes | No | No |

> [!NOTE]
> **注意：** 對於部署在 Agent Runtime 上的代理程式，CMEK 僅支援單一區域端點，不支援多區域端點（`us` 或 `eu`）。對於在沒有已部署執行階段的情況下建立、用來儲存 [Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#cmek) 或 [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt#cmek) 資料的獨立父項執行個體，CMEK 在區域與多區域端點皆受支援（`us` 搭配 `us` 金鑰，或 `eu` 搭配 `europe` 金鑰），但不支援 `global` 端點。詳情請參閱[支援的地區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt#multi-regional-and-global-endpoints)。

> [!NOTE]
> **注意：** Agent Platform Memory Bank 使用生成式 AI 模型來產生記憶。[機器學習 (ML) 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)會在 [Agent Platform Memory Bank 所使用的模型端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#generation-config)所在的特定區域或多區域內進行。
