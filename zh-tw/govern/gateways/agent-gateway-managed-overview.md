---
title: "Agent Platform 上的 Agent Gateway 總覽"
original_title: "Agent Gateway Managed Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview"
lastmod: "2026-12-04T00:47:26+00:00"
---

Agent Platform 上的 Agent Gateway
為部署在 Agent Runtime 與 Gemini Enterprise 中的 AI 代理程式，
提供全受管理的流量治理與安全強制執行。

在此部署模式中，Google 會代管並管理所有閘道基礎架構，
讓您無需管理閘道代管基礎架構，即可定義存取規則、mTLS 終止與安全防護措施。

## 支援的存取路徑

Agent Platform 上的 Agent Gateway 可用的受治理存取路徑，
取決於您的代理程式執行階段
平台：

- **[Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)：** 同時支援 **Client-to-Agent**（輸入）與 **Agent-to-Anywhere**（輸出）模式。
- **[Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs/agents-overview.md.txt)：** 僅支援 **Agent-to-Anywhere**（輸出）模式。

[![Agent Gateway 運作模式。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-modes.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-modes.png) Agent Gateway 運作模式（點按可放大）。

下表彙總 Agent Gateway
針對每條存取路徑所支援的治理控制：

下表彙總每個治理元件
針對每條受治理存取路徑所扮演的角色：

| 治理層 | Client-to-Agent | Agent-to-Anywhere |
|---|---|---|
| **Identity** | 用戶端傳遞給閘道的用戶端身分或使用者憑證。 | 指派給代理程式、與工作負載繫結的 *agent identity*（SPIFFE ID 或 WIF token）。 |
| **Agent Registry** | 不適用於 Client-to-Agent 模式。 | 註冊輸出目標目的地資源（工具、MCP 伺服器、代理程式）。 |
| **存取控制政策** |||
| **IAM Unified Access Policies** | 不適用於 Client-to-Agent 模式。 | 由 Identity-Aware Proxy (IAP) 與 Principal Access Boundary (PAB) 政策，根據代理程式身分與目的地進行評估。 |
| **Model Armor 防護措施** | 即時掃描輸入的用戶端提示詞，檢查提示詞注入、越獄與有害內容。 | 檢查輸出的工具酬載與代理程式回應，防止機敏資料外洩。 |
| **Semantic governance policies** | 針對用戶端請求評估自然語言限制。 | 針對輸出的工具動作與代理程式委派評估自然語言限制。 |

## Agent Gateway 如何強制執行政策

通過 Agent Gateway 的流量會依流量方向，
接受特定的政策
評估。以下各節說明輸入與輸出請求通過
Agent Gateway 時的事件順序。
[![使用 Agent Gateway 的存取控制。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-access-control.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-gateway-access-control.png) 使用 Agent Gateway 的存取控制（點按可放大）。

### Client-to-Agent 強制執行

在 Client-to-Agent 模式中（僅支援部署於
Agent Runtime 的代理程式），對受
Agent Gateway 治理的代理程式所發出的請求，會經歷下列事件順序：

1. **用戶端請求**：用戶端（例如 CLI、Web 應用程式或開發人員工具）向代理程式傳送請求。該請求會被以 Client-to-Agent 模式運作的 Agent Gateway 攔截，該閘道扮演代理程式的前端。
2. **請求檢查**：Agent Gateway 使用附加至閘道的授權政策評估請求。
   - **Model Armor**：即時掃描輸入的使用者提示詞，阻擋提示詞注入攻擊、越獄與有害內容。
   - **Semantic governance policy**（若設定為取代 Model Armor）：針對輸入請求評估自然語言限制。
3. **請求轉送**：若所有檢查都通過，Agent Gateway 會將請求轉送至 Agent Runtime 中的目標目的地。

### Agent-to-Anywhere 強制執行

當在 Agent Runtime 或 Gemini Enterprise 中執行的代理程式
向外部工具、MCP 伺服器或其他代理程式發出輸出呼叫時，
該請求會經歷下列事件順序：

1. **輸出請求與攔截**：代理程式（以其指派的 *agent identity* 識別）發出輸出呼叫。該請求會被以 Agent-to-Anywhere 模式運作的 Agent Gateway 攔截。
2. **IAM、Principal Access Boundary 與 IAP 政策驗證**：IAP 會評估繫結至專案或直接繫結至 Agent Gateway 執行個體的 [IAM Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)，驗證該代理程式身分是否具備存取目的地的 `iap.resources.egressViaIAP` 權限。套用至代理程式身分的任何 Principal Access Boundary 政策也會一併評估。受 Principal Access Boundary 政策約束的代理程式身分，只能存取這些政策中指定的資源，從而將代理程式嚴格隔離在其指定的存取邊界內。
3. **Agent Registry 驗證**：Agent Gateway 會驗證目標目的地資源已在 Agent Registry 中註冊（若目的地未註冊，則解析目標端點 URL）。建議將目的地註冊於 Agent Registry，以強制執行精細的個別資源存取政策與工具層級控制。若目的地未在 Agent Registry 中註冊，則必須有明確以目的地 URL 為目標的 IAM 存取政策。依預設，若不存在相符的存取政策，請求將被拒絕。
4. **請求檢查**：若先前的檢查通過，
   Agent Gateway 會針對您可能已設定的下列任何其他
   安全防護措施評估請求：

   - **Model Armor**：檢查工具酬載與代理程式回應中的提示詞注入與機敏資料外洩。
   - **Semantic governance policies**：針對工具呼叫與代理程式動作評估自然語言限制 (NLC)。
   - **將授權委派給自訂授權引擎**：您可以使用 Service Extensions，將授權決策委派給自訂授權引擎。依設定的授權政策而定，一個或多個這類授權引擎可能會允許或拒絕請求。
5. **請求轉送**：若所有檢查都通過，Agent Gateway
   會將請求轉送至目標目的地。

## 在 Agent Platform 上部署 Agent Gateway

如要在 Google 受管理的
執行階段上部署並設定 Agent Gateway，請先按照一般設定主題設定閘道基礎架構
與存取政策，然後再參閱執行階段專屬指南，將流量從您的代理程式工作負載
導向閘道。

### 一般設定與政策設定

- **[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)：** 瞭解如何建立 `agentGateways` 資源、指派代理程式身分、在 Agent Registry 中註冊目的地工具，以及附加存取政策。
- **[透過 VPC
  連線設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity)：** 瞭解如何設定私有的 VPC 連線，讓 Agent Gateway 能將輸出流量傳送至您 VPC 網路中的資源。
- **[委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)：** 瞭解如何設定授權政策與擴充功能，將流量決策委派給 IAP、Model Armor、Semantic governance policies 或自訂的 Service Extensions 引擎。

### 執行階段專屬的流量路由

- **[透過 Agent Gateway 路由 Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)：** 瞭解如何設定 Agent Runtime 代理程式，透過 Agent Gateway 路由輸入（Client-to-Agent）與輸出（Agent-to-Anywhere）流量。
- **[透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt)：** 瞭解如何設定 Gemini Enterprise 應用程式，在連線至外部工具與 API 時透過 Agent Gateway 路由流量。

## 限制

下列限制適用於 Agent Platform 上的
Agent Gateway：

- 對於 Gemini Enterprise，不支援 Client-to-Agent 模式。
- 每個 Agent Gateway 執行個體最多可治理 5,000 個在 Agent Registry 中註冊的資源。
- 請參閱下列頁面，瞭解與您所選部署與功能相關的限制：
  - [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#limitations)
  - [授權政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#limitations)
  - [VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt)

## 後續步驟

指南

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯及刪除 Agent Gateway 資源。

指南

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

指南

### [設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)


瞭解如何設定 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
