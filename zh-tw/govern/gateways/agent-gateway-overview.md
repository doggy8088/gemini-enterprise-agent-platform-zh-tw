---
title: "Agent Gateway 總覽"
original_title: "Agent Gateway Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview"
lastmod: "2026-11-28T10:08:12+00:00"
---

Agent Gateway 是 Google Cloud 代理程式治理的治理與安全
強制執行層。它扮演
所有代理式互動的軟體定義網路入口與出口點，
涵蓋受管理的執行階段、容器平台、基礎架構即服務 (IaaS)
虛擬機器與跨雲端環境。

Agent Gateway 讓企業安全與平台
管理員能為所有代理程式互動強制執行一致的最小權限安全
態勢，無論互動發生在人類使用者與
代理程式之間、代理程式與 Model Context Protocol (MCP) 工具之間，或自主代理程式
彼此之間。
[![Agent Gateway 與 Agent Platform 生態系。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/geap-architecture.png) Agent Gateway 與 Agent Platform 生態系（點按可放大）。

## 核心治理元件

下列 Agent Platform 元件共同運作，提供
統一的代理程式治理架構：

- **[Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)（誰發出了
  請求？）**：為每個代理程式指派唯一且安全的 ID（SPIFFE ID）。此
  身分扮演代理程式的數位簽章，用於驗證、存取
  控制與稽核。

  代理程式身分依預設以 Context-Aware Access 保護，該機制
  使用
  [mTLS](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt#mtls) 與
  [DPoP](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt#dpop) 強制執行端對端加密驗證。
- **[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)（哪些
  目的地已獲核准？）**：扮演組織中所有已核准
  代理程式、工具、Model Context Protocol (MCP) 伺服器與端點（例如
  必要的 Google Cloud API）的中央目錄。
  Agent Gateway 使用此目錄檢查權限，然後才
  允許連線。

- **[Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview-uap.md.txt)（允許哪些動作？）**：讓您實作豐富的代理式安全與治理
  政策集，控制哪些代理程式可以連接特定資源，以及允許
  通過的內容：

  - **[IAM Unified Access
    Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)**：將代理程式身分連結至 Agent Registry 中已核准工具與端點的存取規則。依預設，所有連線都會被阻擋，除非有明確的 IAM 政策授予存取權。
  - **[Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)**：附加至閘道的內容安全篩選器。Model Armor 即時掃描使用者提示詞與工具回應，阻擋提示詞注入攻擊、機敏資料外洩與有害內容。
  - **[Semantic governance
    policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview)**：以淺白語言撰寫的規則，控制代理程式如何使用工具。它們在執行階段強制執行業務規則，防止代理程式採取非預期的動作，例如執行不安全的工具組合。
  - **[Token management
    policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/token-management-overview)**：監控並歸屬大型語言模型 (LLM) token 用量的政策，並在您的代理程式與應用程式之間強制執行共用的 token 預算，防止 token 消耗失控與意外的成本飆升。
  - **[Custom authorization
    engines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)**：自訂授權擴充功能，讓您使用 Service Extensions 將授權決策委派給第三方系統。

  在內部，所有這些政策類型都透過使用 [authorization
  policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization) 或 [extension
  bindings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview) 強制執行，並
  透過 Service Extensions 管理。

  > [!WARNING]
  > token 管理政策與擴充功能繫結的支援即將推出。功能與時程可能變更。如要申請搶先體驗，[請在此註冊搶先
  > 預覽存取](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

- **[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)
  （政策在哪裡強制執行？）**：扮演用戶端至代理程式與代理程式至任意目的地之間網路流量的主要入口與出口點，並將
  安全與治理政策套用至所有通過閘道的流量。
  如需更多資訊，請參閱 [Agent Gateway 如何強制執行
  政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview#how-policies-are-enforced)。
  您也可以使用 [Agent Gateway for
  cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)
  （有限預覽），將治理延伸至 Google Cloud 之外的
  Kubernetes 叢集。

- **[Agent observability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt)**：
  Agent Gateway 為所有代理程式
  互動在網路層產生可觀測性遙測資料，並將其匯出至 Agent Observability，
  讓您全面瞭解代理程式的動作。

## 主要優點

Agent Gateway 處理在異質運算
執行階段之間大規模運作 AI 代理程式所涉及的安全、合規與網路
複雜性。

對於 AI 開發人員：

- **簡化創新：** 專注於建構代理程式邏輯，無需管理底層 VPC 路由、Envoy 設定或 mTLS 憑證輪替。
- **通訊協定調解：** 使用 Model Context Protocol (MCP)、Agent-to-Agent (A2A)、REST 或 gRPC 無縫連接代理程式，同時遵守企業治理標準。
- **框架無關：** 支援在任何執行階段環境中，以標準 AI 框架或自訂用戶端建構的代理程式。
- **安全傳輸與身分：** 自動終止 mTLS 交握，並與 Agent Platform 的 [Agent Identity Auth
  Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview) 整合，透明地處理 OAuth 2.0 交握與 Workload Identity Federation (WIF)。

對於企業安全團隊與平台管理員：

- **跨所有執行階段的集中治理：** 在受管理的執行階段、Google Kubernetes Engine (GKE) 叢集、Cloud Run 服務與非 Google Cloud Kubernetes 叢集之間，定義並強制執行統一的存取政策、工具 RBAC 與安全防護措施。
- **AI 安全防護措施：** 使用 Model Armor 等整合式安全供應商，攔截並淨化輸入提示詞與輸出工具酬載，阻擋提示詞注入、越獄與機敏資料外洩。
- **邊界安全與資料外洩防護：** 透過私有的 Virtual Private Cloud (VPC) 網路附件導向流量，強制執行嚴格的 VPC Service Controls 邊界規則。
- **端對端可觀測性：** 在 Cloud Logging 與 Cloud Trace 中擷取豐富的 Layer 7 與 Layer 8 OpenTelemetry 追蹤與存取記錄，實現完整的可稽核性。

## 受治理的存取路徑

Agent Gateway 提供兩條主要的受治理存取路徑：
**Client-to-Agent**（用於受治理用戶端存取的 Agent Gateway）
與 **Agent-to-Anywhere**（用於受治理代理程式
輸出存取的 Agent Gateway）。
[![Agent Gateway 運作模式。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-modes.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-modes.png) Agent Gateway 運作模式（點按可放大）。

- **Client-to-Agent（用於受治理
  用戶端存取的 Agent Gateway）：** 保護用戶端（例如 Web
  應用程式、開發人員 CLI 或外部系統）與代管代理程式或 MCP
  工具之間的通訊。閘道扮演前端政策強制執行點，
  強制執行用戶端請求授權政策並檢查提示詞。

- **Agent-to-Anywhere（用於受治理代理程式
  輸出存取的 Agent Gateway）：** 治理代理程式向
  外部工具、遠端 MCP 伺服器、SaaS API 或下游代理程式發起的輸出請求。
  強制執行與工作負載繫結的身分、目的地註冊表合規、
  Identity and Access Management (IAM) 存取政策與酬載淨化。如要
  治理在 Google Cloud 之外的 Kubernetes 叢集上執行的代理程式，
  請使用 [Agent Gateway for
  cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)
  （有限預覽）。

## 部署模式


> [!WARNING]
> **註冊搶先預覽存取**
>
> Agent Gateway 目前可用於在
> Gemini Enterprise Agent Platform、GKE 上執行的代理程式，以及在有限
> 預覽中用於在 Cloud Run 與 Google Cloud 之外的 Kubernetes
> 叢集上執行的代理程式。
> [請在此註冊搶先預覽存取](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

<br />

為了支援多元的 AI 應用程式架構，Agent Gateway
提供靈活的部署模式，決定閘道 Proxy
基礎架構的佈建、管理方式，以及與您的代理程式
工作負載的整合方式。無論您的代理程式是在全受管理的 Google Cloud
執行階段、自行管理的 Kubernetes 叢集、虛擬機器或
跨雲端環境中執行，Agent Gateway 都提供
依您的基礎架構控制偏好與
網路邊界需求量身打造的部署選項。
[![跨 Google 受管理基礎架構、您的 VPC 網路與跨雲端環境的 Agent Gateway 部署模式。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-deployment-models.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-deployment-models.svg) 跨基礎架構邊界的 Agent Gateway 部署模式（點按可放大）。

### 部署模式彙總

| 代理程式主機環境 | 支援的部署模式 | Proxy 基礎架構 | 文件 |
|---|---|---|---|
| [Agent Runtime 與 Gemini Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#managed-agw) | Google Cloud 上的 Agent Gateway（Google 受管理） | 不適用（Google 受管理） | [總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview.md.txt) [設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt) |
| [GKE](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#gke-agw) | Google Cloud 上的 Agent Gateway | Client-to-Agent：GKE Gateway API Agent-to-Anywhere（跨叢集與外部連線）：Secure Web Proxy Agent-to-Anywhere（Pod 對 Pod 連線）：Ambient networking | [總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview.md.txt) [設定用於受治理用戶端存取的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt) [設定用於受治理代理程式輸出存取的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt) |
| [Cloud Run](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#cloud-run-agw) | Google Cloud 上的 Agent Gateway | Client-to-Agent：Application Load Balancer Agent-to-Anywhere：Secure Web Proxy | [總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/cloud-run-overview.md.txt) [設定用於受治理代理程式輸出存取的 Agent Gateway](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run.md.txt) |
| [跨雲端環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#cross-cloud-agw)（非 Google Cloud） | Agent Gateway for cross-cloud | 由您在您的環境中管理的 Envoy Proxy | [總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt) [設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt) |

### Google Cloud 上的 Agent Gateway

Google Cloud 上的 Agent Gateway 治理在 Google Cloud 運算環境上執行的代理程式與 MCP
伺服器，包括
Agent Runtime、Gemini Enterprise、GKE 與
Cloud Run。依您的主機環境而定，Google 會
為您管理閘道 Proxy 基礎架構，或由您將
Agent Gateway 附加至您在自己專案中管理的 Proxy 與負載平衡資源。在所有 Google Cloud 執行階段中，您都使用
相同的中央控制平面來管理代理程式身分、
Agent Registry 項目與存取政策。

#### 適用於 Agent Runtime 與 Gemini Enterprise

Agent Gateway
提供完全由 Google 受管理、零維護的閘道基礎架構，直接代管於
Google Cloud 內。它專為在
Agent Runtime 與 Gemini Enterprise 上執行的代理程式最佳化。

- **架構與基礎架構：** Google 完全管理閘道管理服務與 Proxy 基礎架構。組織無需進行 Proxy 設定、容器管理或手動維護等額外工作。
- **關鍵功能：** 提供內建的零維護 mTLS 終止、IAP 存取政策、Model Armor 提示詞掃描與 DLP，以及 Semantic governance policies。
- **主要使用案例：** 非常適合在 Google Cloud 上建構無伺服器 AI 代理程式、希望獲得全面治理又不想管理網路基礎架構的企業團隊。

如需設定詳情，請參閱 [Agent Platform 上的
Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview)。

#### 適用於 GKE

Agent Gateway 將
Agent Platform 治理延伸至您在自己的 GKE 叢集上執行的代理程式
與 MCP 伺服器。平台
團隊使用 Kubernetes 原生資源與
Google Kubernetes Engine Gateway API 設定治理。治理
Agent Runtime 上代理程式的相同 Agent Identity、
Agent Registry 與政策，也同樣適用於 GKE 上的代理程式。

- **架構與基礎架構：** 您在自己的專案中執行 Proxy 基礎架構。
  - **Client-to-Agent：** 用戶端流量透過 GKE Gateway 進入您的叢集，該 Gateway 是區域 Application Load Balancer。
  - **Agent-to-Anywhere：** GKE ambient networking 在沒有 sidecar 的情況下，將輸出代理程式流量重新導向至 Secure Web Proxy，並在流量離開叢集之前強制執行政策。叢集內的代理程式對代理程式流量，則由依命名空間執行的 Layer 7 ambient Proxy 治理。
- **關鍵功能：** Kubernetes 原生政策設定、使用每個代理程式 SPIFFE 身分的身分型存取控制、Model Armor 對提示詞與回應的篩檢、輸出代理程式流量的 TLS 檢查，以及透過擴充功能繫結提供的自訂政策引擎。
- **主要使用案例：** 在 GKE 上執行代理程式，並希望使用既有的 Kubernetes 工具治理輸入、輸出與叢集內代理程式流量的平台與安全團隊。

如需設定詳情，請參閱 [GKE 版 Agent Gateway
總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview)。

#### 適用於 Cloud Run

Agent Gateway 將 Agent Platform
治理延伸至您部署在 Cloud Run 上的代理程式與 MCP
伺服器。您將 Agent Gateway 附加至
您已在自己專案中管理的 Google Cloud 網路基礎架構。Secure Web Proxy 治理代理程式的輸出流量，
Application Load Balancer 則治理通往代理程式的輸入流量。
Agent Gateway 根據代理程式與
呼叫者身分，在兩條路徑上強制執行政策，且無需變更代理程式程式碼。

- **架構與基礎架構：** 您在
  自己的專案中執行 Proxy 基礎架構。

  - **Client-to-Agent：** 對於 Client-to-Agent 流量，用戶端透過區域 Application Load Balancer 連接您的代理程式，外部負載平衡器供網際網路用戶端使用，內部負載平衡器供 VPC 網路中的用戶端使用。Agent Gateway 附加至負載平衡器，因此能在請求到達代理程式之前，授權並檢查每一個輸入請求。
  - **Agent-to-Anywhere：** 對於 Agent-to-Anywhere 流量，Cloud Run ambient networking 會攔截來自代理程式容器的輸出流量。接著透過 Direct VPC egress，經由攜帶代理程式身分的雙向驗證 (mTLS) 通道，將該流量轉送至您 VPC 網路中扮演政策強制執行點的 Secure Web Proxy 執行個體。

  您建立並管理 Secure Web Proxy 與負載平衡器資源，並保持
  對 VPC 網路、憑證與網路邊界的控制。
- **關鍵功能：** 針對工具、模型與 API 輸出呼叫的身分型存取政策、透過
  Identity-Aware Proxy (IAP) 與 IAM Unified Access Policies 對輸入用戶端請求的授權、
  Model Armor 在兩個方向上對提示詞、回應與工具酬載的篩檢、使用您控制的憑證授權單位對輸出流量進行的 TLS 檢查，以及跨多個
  Cloud Run 服務的一組中央政策，並透過
  擴充功能繫結提供自訂政策引擎。

- **主要使用案例：** 在
  Cloud Run 上執行代理程式，且需要集中治理輸入與
  輸出代理程式流量的安全與平台團隊。這包括需要在與應用程式執行階段分離的基礎架構上強制執行安全的組織，
  以及透過 hub-and-spoke VPC 網路路由流量以進行檢查的組織。

Cloud Run 代理程式的 Agent Gateway 支援
處於有限預覽階段。如要申請搶先體驗，
[請註冊預覽](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。如需架構、
支援區域與設定說明，請參閱
[Cloud Run 上的 Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/cloud-run-overview.md.txt)
與
[使用 Agent Gateway 治理代理程式](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run.md.txt)。

### Agent Gateway for cross-cloud

Agent Gateway for cross-cloud 將
Agent Platform 治理延伸至在
Google Cloud 之外的 Kubernetes 叢集上執行的代理程式，例如 Amazon EKS、Azure AKS、
Red Hat OpenShift 或您自己資料中心內的叢集。您在 Google Cloud 中集中管理治理，
政策則在您自己的
叢集內強制執行。

- **架構與基礎架構：** Google Cloud 代管管理平面，您在此定義代理程式身分、註冊表項目與政策。您將輕量、以 Envoy 為基礎的 Agent Gateway 及其支援元件部署至您的 Kubernetes 叢集。您負責叢集的網路，包括將代理程式流量路由至閘道。代理程式流量保留在您的環境中。只有您設定的政策檢查（例如 Model Armor 篩檢）會呼叫至 Google Cloud。
- **關鍵功能：** 治理來自代理程式的 Agent-to-Anywhere 流量、透過 workload identity federation 將 Kubernetes 工作負載憑證交換為 Agent Identity 憑證，以及強制執行您集中定義的政策（例如 Model Armor）。它也將 Agent Registry 與 Agent Observability（存取記錄與追蹤）延伸至 Google Cloud 之外的代理程式。
- **主要使用案例：** 在多個雲端或自己的資料中心內執行代理程式，並希望為所有代理程式提供一組治理政策、一個註冊表與一個代理程式活動檢視的企業。

Agent Gateway for cross-cloud 處於有限預覽階段。如需
詳情，請參閱 [Agent Gateway for cross-cloud
總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)。

## 支援的通訊協定

Agent Gateway 在所有部署模式中都支援標準的 HTTP 型代理式通訊
協定，包括：

- **Model Context Protocol (MCP)：** 透過 Server-Sent Events (SSE) 或 HTTP POST 請求，治理輸出與輸入的 MCP 工具呼叫。
- **Agent-to-Agent (A2A)：** 治理代理程式間的委派與工作執行 API。
- **REST 與 gRPC：** 支援跨 GKE、Cloud Run 與跨雲端部署的 HTTP/1.1 與 HTTP/2 (gRPC) 流量。

對於 MCP 流量，Agent Gateway 會檢查 JSON-RPC 請求，
擷取工具名稱與方法屬性，從而在所有部署模式中實現精細的工具存取
政策。如需詳情，請參閱 [根據
MCP 屬性進行授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#mcp-attributes)。

## 限制

- 每個 Agent Gateway 執行個體最多可治理 5,000 個在 Agent Registry 中註冊的資源。
- 請參閱下列頁面，瞭解與您所選部署模式與功能相關的限制：
  - [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#limitations)
  - [授權政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#limitations)
  - [VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt)

## API 與 gcloud 參考資料

如需 Agent Gateway 可用方法的詳情，請參閱
下列參考主題：

- gcloud 參考資料：[`gcloud network-services
  agent-gateways`](https://docs.cloud.google.com/sdk/gcloud/reference/network-services/agent-gateways)
- REST API 參考資料：[agentGateways](https://docs.cloud.google.com/service-mesh/docs/reference/network-services/rest/v1/projects.locations.agentGateways.md.txt)

## 後續步驟

程式碼研究室

### [程式碼研究室：使用 Agent Platform 治理代理式工作負載](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

總覽

### [Agent Gateway for cross-cloud 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt)


將 Agent Platform 治理、身分與安全政策延伸至 Google Cloud 之外的 Kubernetes 叢集。

總覽

### [Agent Gateway 合作夥伴](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agw-partners.md.txt)


探索與 Agent Gateway 整合的身分與 AI 安全供應商生態系。

指南

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯及刪除 Agent Gateway 資源。

指南

### [設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)


瞭解如何設定 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
