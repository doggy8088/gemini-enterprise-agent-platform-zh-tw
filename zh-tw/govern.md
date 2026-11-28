---
title: "治理"
original_title: "Govern"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 為完整的代理程式開發生命週期提供一整套功能，協助代理程式開發人員與企業建構、擴充、治理並最佳化其代理程式應用程式。

治理功能提供了一個框架，能大規模探索、保護並稽核 AI 代理程式及其底層基礎架構，無論是在 Google Cloud 中，還是透過 [Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)（有限預覽）在 Google Cloud 之外的 Kubernetes 叢集中皆然。隨著機構部署複雜的代理程式工作流程，Govern 系列功能便成為管理員與安全團隊維持監督的中央指揮中心。
[![Agent Platform 治理生態系。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png) Agent Platform 治理生態系（按一下可放大）。

## 核心治理元件

下列 Agent Platform 元件相互協作，提供統一的代理程式治理架構：

- **[Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)（誰發出了請求？）**：為每個代理程式指派一個唯一且安全的 ID（SPIFFE ID）。這個身分如同代理程式的數位簽章，用於驗證、存取控管與稽核。

  代理程式身分預設即受 Context-Aware Access 保護，透過使用 [mTLS](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt#mtls) 與 [DPoP](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt#dpop) 強制執行端對端加密驗證。
- **[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)（哪些目的地已獲核准？）**：做為機構中所有已核准代理程式、工具、Model Context Protocol（MCP）伺服器與端點（例如必要的 Google Cloud API）的中央目錄。Agent Gateway 會在允許連線之前，先對照這個目錄檢查權限。

- **[Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview-uap.md.txt)（哪些動作是允許的？）**：讓您實作豐富的代理程式安全與治理政策，控管哪些代理程式可以連線到特定資源，以及哪些內容可以通過：

  - **[IAM Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)**：將代理程式身分與 Agent Registry 中已核准的工具與端點連結的存取規則。根據預設，所有連線都會遭到封鎖，除非有明確的 IAM 政策授予存取權。
  - **[Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)**：附加在閘道上的內容安全篩選器。Model Armor 會即時掃描使用者提示詞與工具回應，以封鎖提示詞注入攻擊、敏感資料外洩與有害內容。
  - **[Semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview)**：以白話語言撰寫的規則，用來控管代理程式如何使用工具。它們會在執行階段強制執行商業規則，防止代理程式採取非預期的動作，例如執行不安全的工具組合。
  - **[Token management policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/token-management-overview)**：監控並歸屬大型語言模型（LLM）token 使用量的政策，並在您的代理程式與應用程式之間強制執行共用的 token 預算，以防止 token 消耗失控與非預期的成本暴增。
  - **[Custom authorization engines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)**：自訂授權擴充功能，讓您透過 Service Extensions 將授權決策委派給第三方系統。

  在內部，所有這些政策類型都是透過 Service Extensions 管理的[授權政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)或[擴充功能繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview)來強制執行的。

  > [!WARNING]
  > token 管理政策與擴充功能繫結的支援即將推出。功能與時程可能有所變更。如要申請搶先體驗，請[在此註冊搶先預覽存取權](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

- **[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)（政策在哪裡強制執行？）**：做為用戶端到代理程式、以及代理程式到任何目的地之間網路流量的主要進入點與離開點，並對所有通過閘道的流量套用安全與治理政策。如需更多資訊，請參閱 [Agent Gateway 如何強制執行政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#how-policies-are-enforced)。您也可以使用 [Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)（有限預覽），將治理延伸到 Google Cloud 之外的 Kubernetes 叢集。

- **[Agent observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)**：Agent Gateway 會為所有代理程式互動在網路層產生可觀測性遙測資料，並將其匯出到 Agent Observability，讓您全面瞭解代理程式的動作。

## 建議的設定順序

為確保部署流程順利，我們建議您在設定受治理的 Agent Platform 環境時，依照下列順序進行：

1. **佈建 Agent Identities**：為您的代理程式佈建工作負載身分（SPIFFE ID）。操作說明請參閱[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。

2. **在 Agent Registry 中註冊目的地**：在 Agent Registry 中註冊目標工具、MCP 伺服器、端點與代理程式。操作說明請參閱 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)。

3. **設定 IAM 政策**：定義 IAM 存取政策，授予代理程式身分（SPIFFE ID）存取必要平台 API 與您已註冊目的地的權限。操作說明請參閱[設定 IAM 存取政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

   > [!TIP]
   > **提示：**如要在稽核模式下測試，請在 Google Cloud 主控台中選取「**僅稽核**」，或在授權擴充功能的 `metadata` 區塊中設定 `iamEnforcementMode: "DRY_RUN"`，以記錄評估結果而不封鎖存取。如要啟用主動強制執行，請在 Google Cloud 主控台中選取「**強制執行政策**」（建立閘道時會寫入 `iamEnforcementMode: "ENFORCED"`，更新現有閘道時則會移除 `iamEnforcementMode`），或在您的擴充功能設定中移除 `iamEnforcementMode`。

4. **設定 Model Armor 範本**：設定內容安全範本，檢查提示詞酬載與工具回應中是否有提示詞注入、越獄與敏感資料外洩。操作說明請參閱[設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)。

   > [!TIP]
   > **提示：**如要在稽核模式下測試，請在授權擴充功能的 `metadata` 區塊中設定 `enforcement_type: "INSPECT_ONLY"`，以記錄發現結果而不封鎖請求。設定 `enforcement_type: "INSPECT_AND_BLOCK"` 即可開始主動強制執行。

5. **設定 Semantic governance policies**：定義自然語言限制，規範工具使用，並在執行階段防止不安全的工具組合。操作說明請參閱[設定 Semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance)。

   > [!TIP]
   > **提示：**如要在稽核模式下測試，您可以在授權擴充功能的 `metadata` 區塊中設定 `sgpEnforcementMode: "DRY_RUN"`，以僅記錄的方式評估限制。移除 `sgpEnforcementMode` 參數（或將其設定為 `"ENFORCE"`），即可在執行階段強制執行自然語言規則。

6. **部署 Agent Gateway 並監控流量**：部署 Agent Gateway 以開始攔截流量。如果您以稽核模式啟用了任何存取控管機制，請查詢 Cloud Logging，產生一份彙整的「原本會被封鎖」報告，在將政策轉為主動強制執行之前，先確認存取評估符合預期。操作說明請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)與[稽核跨控管機制的試運行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)。

## Agent Registry、安全與共用

Overview

### [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)


Agent Registry 是一個集中式目錄，可讓您在 Google Cloud 中儲存、探索並治理伺服器、工具與 AI 代理程式。

Overview

### [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)


代理程式身分可讓代理程式以自身身分或代表最終使用者，安全地向雲端資源、端點與其他代理程式進行驗證。

Guide

### [Share an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/share-agent.md.txt)


瞭解如何共用代理程式。

Guide

### [Safety](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/safety.md.txt)


使用 Google Agent Platform，確保您的代理程式安全可靠。

Guide

### [View agent relationships](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt)


查看 Agent Registry 已知的所有代理程式與 MCP 伺服器之間的即時關係與流量。

## Agent Gateway for cross-cloud

Overview

### [Agent Gateway for cross-cloud overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt)


將 Agent Platform 的治理、身分與安全政策延伸到 Google Cloud 之外的 Kubernetes 叢集。

Guide

### [Set up Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt)


瞭解如何將 Agent Gateway for cross-cloud 部署到標準 Kubernetes 叢集。

## Policies

Guide

### [Configure semantic governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)


Semantic governance policies 提供額外的安全層，確保代理程式的動作符合使用者意圖與機構限制。

Overview

### [Policies overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)


取得 Google Agent Platform 中政策的總覽。

## Agent Gateway

Guide

### [Route Agent Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Agent Runtime 流量，以獲得安全且受治理的連線。

Codelab

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理程式工作負載。

Codelab

### [Codelab: Agent Gateway egress from Agent Runtime to Google MCP servers](https://codelabs.developers.google.com/agw-cuj-arun-egress-gmcp)


瞭解 AI 代理程式存取 Google Cloud Model Context Protocol（MCP）伺服器時的 Agent Gateway 輸出治理。

Codelab

### [Codelab: Agent Gateway egress from Agent Runtime to external MCP servers](https://codelabs.developers.google.com/agw-cuj-arun-egress-emcp)


瞭解 AI 代理程式存取外部 MCP 伺服器時的 Agent Gateway 輸出治理。

Codelab

### [Codelab: Agent Gateway egress from Agent Runtime to VPC networks](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc)


瞭解 AI 代理程式存取 VPC 網路中目的地時的 Agent Gateway 輸出治理。

Codelab

### [Codelab: Agent Gateway governance with cross-project Agent Runtime](https://codelabs.developers.google.com/agw-multiproject)


瞭解跨專案 Agent Runtime 代理程式的 Agent Gateway 治理。

Codelab

### [Codelab: Agent Gateway egress from Gemini Enterprise to custom MCP servers](https://codelabs.developers.google.com/agw-ge-custom-mcp-egress-vpc-registry)


瞭解如何為 Gemini Enterprise 設定私有的 Agent Gateway 輸出治理。

Overview

### [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


取得 Agent Gateway 的總覽。

Guide

### [Delegate authorization for Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor 或您自己的自訂授權服務。

Guide

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

Guide

### [Set up an Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)


瞭解如何設定 Agent Gateway。

Troubleshooting

### [Troubleshoot Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何疑難排解 Agent Gateway 連線問題。

Guide

### [Route Gemini Enterprise traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Gemini Enterprise 流量。

## Security

Codelab

### [Codelab: Secure cross-cloud agentic AI applications](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


瞭解如何在 Securing Cross-Cloud Agentic AI Applications Codelab 中保護您的跨雲端代理程式 AI 應用程式。

Resource

### [Whitepaper: Building secure multi-agent systems on Google Cloud](https://goo.gle/agent-security-enterprise)


瞭解如何在 Google Cloud 的 Gemini Enterprise Agent Platform 上建構安全的多代理程式架構。

Guide

### [View security findings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-security-findings.md.txt)


瞭解如何查看安全發現結果。

Guide

### [Configure Model Armor on a gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)


瞭解如何在閘道上設定 Model Armor。

Guide

### [Monitor content security](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt)


瞭解如何監控內容安全。

Guide

### [View Model Armor spans](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-model-armor-spans.md.txt)


瞭解如何查看 Model Armor 區間。
