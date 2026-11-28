---
title: "代理程式"
original_title: "Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents"
lastmod: "2026-11-20T00:25:16+00:00"
---

建構、部署並管理使用推理與工具執行複雜企業工作的 AI 代理程式，例如自動化工作流程、跨多個系統探索資訊，以及產生內容。Gemini Enterprise Agent Platform 為整個代理程式生命週期提供端對端環境，包括低程式碼與程式碼優先的開發工具、受管理的執行階段，以及用於安全性、治理與可觀測性的整合服務。


[前往 Agent Platform](https://console.cloud.google.com/agent-platform/overview)
[建構代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt)

## 選擇您的開發路徑

根據您的技術需求與專業程度，您可以使用下列主要路徑建構代理程式：

- **[Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt)（低程式碼）：** 一個
  協作式、視覺化的工作區，可用於探索模型、設計提示詞，
  以及在不撰寫程式碼的情況下建構代理程式。非常適合快速原型設計與
  以業務為核心的代理程式。

- **[Agent Platform 上的 Managed Agents API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)（受管理的
  程式碼）：** 一個以設定為導向、REST 優先的 API，可用於在
  完全受管理的動作沙箱環境中建構自主代理程式。您可以
  使用 **Agents API** 建立並管理代理程式設定與
  掛載來源（例如技能與構件）的沙箱環境，並在
  執行階段使用 **Interactions API** 直接與您已部署的代理程式互動。

- **[Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk.md.txt)（自訂程式碼）：**
  一套功能強大的框架，讓開發人員建構複雜的多代理程式
  編排，並精細控制邏輯、工具與環境
  模擬。

## 平台架構

Agent Platform 提供一套整合工具與服務，透過四個關鍵支柱支援端對端的代理程式生命週期：

- **[建構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)**：使用低程式碼 Studio 或程式碼優先的 ADK 建立代理程式。存取 Model Garden 中超過 200 個基礎模型。
- **[擴充](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale.md.txt)**：將代理程式部署到完全受管理的執行階段，並整合工作階段管理與長期的 Agent Platform Memory Bank。
- **[治理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern.md.txt)**：以獨特身分保護代理程式、在 Registry 中集中管理工具存取，並使用 Agent Gateway 強制執行政策。
- **[最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)**：使用 Gen AI 評估提升品質，並透過 Cloud Observability 與 Topology 深入掌握運作狀況。

### 建構

建構支柱提供基礎模型與工具連線功能（包括
Model Garden、ADK 與 MCP）。主要元件包括：

- **[Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio.md.txt)：** 提供低程式碼的代理程式建立開發環境。
- **[Agent Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden.md.txt)：** 提供預先建構的代理程式範例程式庫，加速常見 AI 模式與用途的代理程式開發。
- **[CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)：** 提供自主 AI 程式碼安全性代理程式，可在您的程式碼集中尋找、驗證弱點並產生修補程式。
- **[Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)：** 提供自主研究代理程式，可規劃、執行並彙整多步驟研究報告。
- **[ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)：** 用於複雜代理程式與編排邏輯的程式碼優先開發。
- **[Model Garden](https://console.cloud.google.com/agent-platform/model-garden)：** 一個包含超過 200 個來自 Google、合作夥伴與開放原始碼社群的基礎模型的程式庫，可用於探索與實驗。

### 擴充

擴充支柱提供受管理的執行階段、無伺服器效率與長期
記憶體，用於部署與執行代理程式。主要元件包括：

#### Agent Runtime

[Gemini Enterprise Agent Platform 上的 Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt) 是一個完全受管理的執行階段環境
（Agent Runtime），用於託管、部署及擴充以
ADK 或其他工具建構的代理程式。

#### 工作階段

[Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) 用於
在單次對話過程中，保存使用者與代理程式之間的互動歷史記錄。工作階段提供持續
互動的情境，也是產生長期記憶體的來源。

#### Agent Platform Memory Bank

[Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt) 透過擷取、儲存
並在多個工作階段之間擷取使用者的個人化資訊，為代理程式提供長期記憶體，
進而實現個人化與跨工作階段的連續性。

### 治理

治理支柱提供全方位工具，用於管理 Agent Identities
（IAM）、Agent Gateway 與 Model Armor。主要元件包括：

#### AI 應用程式

[App Hub](https://docs.cloud.google.com/app-hub/docs/overview.md.txt) 應用程式以邏輯方式將提供業務功能的服務與工作負載分組。AI 應用程式在此概念上擴充了專門功能，例如函式呼叫、主動規劃與精心編排的代理程式網格。代理程式在部署後會自動對應到這些應用程式。

#### Agent Registry

一旦您的代理程式部署到 Agent Platform，它們會自動向 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) 註冊。在部署期間，您可以將代理程式連結到現有的 AI 應用程式，或自動建立新的應用程式。

此 Registry 為您自己的、Google 的與第三方的所有代理程式及 MCP 伺服器提供可查詢的集中式存放區。它會擷取重要的中繼資料，包括版本、框架（例如 ADK），以及 MCP 工具名稱與註解等功能。

查詢 Registry 以取得端點，並使用 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 設定受管理的 OAuth 2.0 連線，以進行使用者委派驗證。其底層的 [Agent Identity Auth Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager) 會處理 OAuth 與 refresh token 管理的複雜性，讓代理程式能安全地代表使用者呼叫工具，開發人員無須管理敏感憑證。

#### Agent Identity

部署代理程式時，代理程式必須設定 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)——一個獨特、SPIFFE 格式的 ID，作為共用服務帳戶的精細替代方案。它直接受 IAM 支援，讓管理員可以將特定權限（例如 Cloud Storage 值區或 BigQuery 資料集的權限）直接指派給代理程式。此身分也能與 [Agent Identity Auth Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager) 搭配使用，進行使用者委派的工具存取，並提供清晰的稽核軌跡。Agent Gateway 使用此身分，在所有代理程式互動中強制執行精細的存取控制。

#### Agent Gateway

代理程式流量由
[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)
管理，這是一個完全受管理的網路元件，負責管理代理程式的所有流量。它
作為執行階段的強制執行點，會攔截對工具或其他
代理程式的呼叫，以強制執行存取控制政策，並支援 Model Armor 對
工具呼叫與回應的檢查。請參閱 [Agent Gateway ISV 生態系](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agw-partners.md.txt)。

#### Application Design Center

[App Design Center](https://docs.cloud.google.com/application-design-center/docs/overview.md.txt)
協助您為 AI
應用程式設計並佈建安全的基礎架構範本。它確保相依服務——例如
Agent Gateway、Model Armor 安全性政策與
IAM 設定——在您的
環境中正確建立。App Design Center 簡化了確保治理
政策從代理程式部署那一刻起就被強制執行的流程。您可以複製並
自訂下列 Google 提供的範本：

- [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform.md.txt)。
- [Agent Platform with governance](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance.md.txt)。

### 最佳化

最佳化支柱提供鑑識可觀測性與評估工具，以提升
代理程式效能與品質。主要元件包括：

#### Cloud Observability

當您使用 ADK 部署時，[Cloud Observability 套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)（Cloud Trace、Cloud Logging、Cloud Monitoring 與 Topology）預設會從您的代理程式收集資訊，
提供對代理程式效能與行為的深入可見度。它
使用 Open Telemetry 通訊協定，從
Agent Platform、Agent Gateway 與 Model Armor 收集追蹤（執行路徑）、記錄（事件
與錯誤）及指標（延遲、token 使用量）。這套統一的遙測資料
讓您可以偵錯失敗、監控成本、追蹤代理程式
推理的完整路徑，並查看您的應用程式拓撲。

#### 評估

[Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)
讓您可以使用 Auto SxS 對代理程式品質進行線上評估。

## 常見用途

代理程式可以應用於各式各樣的企業情境：

- **客戶支援：** 自動回覆常見詢問，並透過將代理程式與您的知識庫及票證系統整合來解決票證。
- **資訊探索：** 讓使用者使用自然語言，跨零散的內部系統（例如 Drive、Jira 與 Slack）搜尋，以尋找專家或專案狀態。
- **業務營運：** 自動化重複性工作，例如安排會議、準備每日簡報或處理費用報告。
- **銷售與行銷：** 草擬個人化外展內容、彙整行銷活動成效，或使用即時企業資料研究潛在客戶。
- **軟體開發：** 協助開發人員偵錯程式碼、瀏覽複雜的存放庫，或排解基礎架構問題。

## 管理介面

Agent Platform 是平台與安全性
管理員管理整個代理程式生命週期的中央主控台。Gemini
Enterprise Admin 在 Gemini
Enterprise 執行個體內管理並新增代理程式。它與 Agent Registry 及 Agent Gateway 整合。
Google Workspace Admin Console 管理
Gemini Enterprise 代理程式與 Google Workspace 服務及資料之間的互動。

### Agent Platform

- **[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)**：查看、管理、版本控制、註冊並監控代理程式。
- **[Agent Gateway Management](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)**：設定、管理並監控 Agent Gateway 執行個體。
- **[Policy Enforcement](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)**：定義並套用 IAM 與 Model Armor 政策。
- **[Observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)**：監控代理程式指標、追蹤與記錄，並視覺化代理程式相依性與互動。
- **[Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies.md.txt)**：管理代理程式服務帳戶與權限。
- **[Security](https://docs.cloud.google.com/gemini-enterprise-agent-platform/security-findings.md.txt)**：與 Security Command Center 整合，進行威脅偵測。
- **[Audit Logging](https://docs.cloud.google.com/gemini-enterprise-agent-platform/security-findings.md.txt#iam-audit)**：追蹤代理程式活動。
- **[Build](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)**、**[Scale](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale.md.txt)** 與 **[Optimize](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)** 在 Agent Platform 內的工作流程。

### Gemini Enterprise Admin

- 管理 Gemini Enterprise 授權與使用者。
- 管理 Gemini Enterprise 執行個體與資料連接器。
- 連結到 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)，為 Gemini Enterprise 執行個體設定路由。
- 從 Agent and Tool Registry 將代理程式與工具新增到 Gemini Enterprise 執行個體（同時也支援 BYO-MCP 與 A2A 代理程式的既有路徑）。
- 管理 Gemini Enterprise 使用者對代理程式的權限。
- 使用 Google Cloud 工具為 Gemini Enterprise 代理程式啟用可觀測性（記錄、指標、追蹤）。
- 前往 Agent Platform 進行政策強制執行與額外的可觀測性功能。

### Google Workspace Admin Console

- 為 Google Workspace 使用者啟用或停用 Gemini Enterprise 服務。
- 管理 Google Workspace 使用者存取 Gemini Enterprise 代理程式的權限。
- 對代理程式資料存取強制執行 Google Workspace 網域政策。
- 針對代理程式互動的 Google Workspace Audit Logging。
- 引導管理員前往 Agent Platform 進行 [Agent Gateway 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)。
- 連結到 Agent Platform，以取得 [全方位的代理程式治理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern.md.txt)。

## 後續步驟

總覽

### [Build overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


瞭解如何在 Google Agent Platform 中建構代理程式。

總覽

### [Agent Development Kit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt)


使用 Agent Development Kit (ADK) 建立、部署並編排代理程式架構，從簡單工作到複雜工作流程皆可。

指南

### [Deploy agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


根據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

程式碼研究室

### [Codelab: Secure cross-cloud agentic AI applications](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


在 Securing Cross-Cloud Agentic AI Applications 程式碼研究室中，瞭解如何保護您的代理程式應用程式。

總覽

### [Policies overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)


取得 Google Agent Platform 中政策的總覽。

指南

### [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務評估該代理程式

資源

### [Gemini Enterprise Agent Ready](https://g.dev/cloud/gear-docs-ai-ml)


從使用 Gemini 進行原型設計，到部署安全、企業級的代理程式，並獲得 Google 專家的實作訓練與指導。
