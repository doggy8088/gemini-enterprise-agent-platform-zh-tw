---
title: "Google API 存取方式"
original_title: "Google API access methods"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods"
lastmod: "2026-11-20T00:25:30+00:00"
---

您的應用程式可以從 Google Cloud 內部，或從混合式（地端與多雲）網路，連線至 Google 正式環境中的 API。Google Cloud 提供下列公開與私人的存取選項，皆具備全球可連通性與 SSL/TLS 安全性：

1. [公開網際網路存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#internet)：將流量傳送至 `REGION-aiplatform.googleapis.com`。
2. [用於 Google API 的 Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#psc)：使用使用者自訂的內部 IP 位址（例如 `10.0.0.100`）存取 `REGION-aiplatform.googleapis.com`，或使用指派的 DNS 名稱（例如 `aiplatform-genai1.p.googleapis.com`）。

下圖說明這些存取選項。

![Architectural diagram of accessing Agent Platform API by public and private methods](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-access-google-apis.png)

部分 Gemini Enterprise Agent Platform 服務生產者要求您透過 [Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt) 或 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-interfaces.md.txt) 連線至其服務。這些服務列於 [Gemini Enterprise Agent Platform 的私人存取選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods) 表格中。

## 在區域與全域 Gemini Enterprise Agent Platform 端點之間選擇

區域 Gemini Enterprise Agent Platform 端點（`REGION-aiplatform.googleapis.com`）是存取 Google API 的標準方式。對於部署在多個 Google Cloud 區域的應用程式，除非您需要的模型或功能僅在區域提供，否則應強烈考慮使用全域端點（`aiplatform.googleapis.com`），以獲得一致的 API 呼叫方式與更穩健的設計。使用全域端點的好處包括：

- **模型與功能可用性**：Gemini Enterprise Agent Platform 中部分最新、專門或特定區域的模型與功能，最初或永久僅透過區域端點提供（例如 `us-central1-aiplatform.googleapis.com`）。如果您的應用程式依賴其中某項特定資源，就必須使用該資源所在位置對應的區域端點。這是決定端點策略時的主要限制。
- **簡化多區域設計**：如果某個模型支援全域端點，使用全域端點就不需要讓應用程式依目前部署區域動態切換 API 端點。單一靜態設定即可適用於所有區域，大幅簡化部署、測試與維運。
- 緩解速率限制（避免 `429` 錯誤）：對於支援的模型，透過全域端點傳送請求，會將流量在 Google 網路內部分散至最近的可用區域服務。這種分散方式通常有助於緩解局部服務壅塞或區域速率限制（`429`）錯誤，並運用 Google 的骨幹網路進行內部負載平衡。

如要查看合作夥伴模型的全球可用性，請參閱 Google Cloud 模型端點位置表格中的 [Global 分頁](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations#supported_models)，該表格也列出了[區域位置](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations#google_model_endpoint_locations)。

## Gemini Enterprise Agent Platform Shared VPC 注意事項

使用 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 是建立強大網路與組織治理的 Google Cloud 最佳做法。此模式透過指定一個由網路安全管理員管理的中央主專案，以及多個由應用程式團隊使用的服務專案，依設計區分職責。

這種區分讓網路管理員能集中管理並強制執行網路安全（包括防火牆規則、子網路與路徑），同時將資源建立與管理（例如 VM、GKE 叢集與帳單）委派給服務專案。

Shared VPC 透過以下方式實現多層次的區隔：

- **管理與帳單區隔**：每個服務專案（例如「Finance-AI-Project」或「Marketing-AI-Project」）都有自己的帳單、配額與資源所有權。這可避免單一團隊耗盡整個組織的配額，並提供清楚的成本歸屬。
- **IAM 與存取區隔**：您可以在專案層級套用精細的 Identity and Access Management (IAM) 權限，例如：
  - 「Finance Users」Google 群組僅在「Finance-AI-Project」中被授予 roles/aiplatform.user 角色。
  - 「Marketing Users」Google 群組僅在「Marketing-AI-Project」中被授予相同角色。
  - 此設定可確保財務群組中的使用者只能存取與其專案相關聯的 Gemini Enterprise Agent Platform 端點、模型與資源，與行銷團隊的 AI 工作負載完全隔離。
- **API 層級強制執行**：Gemini Enterprise API 端點本身即設計為強制執行這種以專案為基礎的區隔。如 API 呼叫結構所示，專案 ID 是 URI 的必要組成部分：

  ```python
  https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/publishers/google/models/${MODEL_ID}:streamGenerateContent
  ```

當使用者進行此呼叫時，系統會驗證已驗證的身分是否具備 URL 中所提供特定 `${PROJECT_ID}` 所需的 IAM 權限。如果使用者僅擁有「Finance-AI-Project」的權限，卻嘗試使用「Marketing-AI-Project」ID 呼叫 API，請求將遭到拒絕。這種方式提供穩健且可擴展的框架，確保組織在採用 AI 的同時，維持清楚的職責分離、成本與安全邊界。

## 透過公開網際網路存取 Agent Platform API

如果您的應用程式使用的 Google 服務在 [Gemini Enterprise Agent Platform 支援的存取方式表格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods) 中列為公開網際網路，您的應用程式可以對[服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#service-endpoint)（`REGION-aiplatform.googleapis.com` 或 `aiplatform.googleapis.com`）執行 DNS 查詢來存取 API，該查詢會傳回可公開路由的虛擬 IP 位址。只要有網際網路連線，您就能在世界任何地點使用 API。不過，從 Google Cloud 資源傳送至這些 IP 位址的流量仍會留在 Google 的網路內。如要限制對 Gemini Enterprise API 的公開存取，必須使用 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。

### 用於 Agent Platform API 的 Private Service Connect 端點

透過 Private Service Connect，您可以在 VPC 網路內使用全域內部 IP 位址建立私人端點。您可以為這些內部 IP 位址指派具意義的 DNS 名稱，例如 `aiplatform-genai1.p.googleapis.com` 與 `bigtable-adsteam.p.googleapis.com`。這些名稱與 IP 位址僅供您的 VPC 網路，以及透過混合式網路服務與其連線的任何地端網路內部使用。您可以控制哪些流量前往哪個端點，並能證明流量始終留在 Google Cloud 內。

- 您可以建立使用者自訂的全域 Private Service Connect 端點 IP 位址 (/32)。詳情請參閱 [IP 位址需求](https://docs.cloud.google.com/vpc/docs/about-accessing-google-apis-endpoints.md.txt#ip-address-requirements)。
- 您要在與 Cloud Router 相同的 VPC 網路中建立 Private Service Connect 端點。
- 您可以為這些內部 IP 位址指派具意義的 DNS 名稱，例如 `aiplatform-prodpsc.p.googleapis.com`。詳情請參閱[透過端點存取 Google API 簡介](https://docs.cloud.google.com/vpc/docs/about-accessing-google-apis-endpoints.md.txt)。
- 在 Shared VPC 中，請將 Private Service Connect 端點部署在主專案中。

## 部署注意事項

以下是一些重要注意事項，會影響您如何使用 Private Google Access 與 Private Service Connect 存取 Agent Platform API。

### Private Google Access

最佳做法是，在 VPC 子網路上[啟用 Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt#config-pga)，讓沒有外部 IP 位址的運算資源（例如 Compute Engine 與 GKE VM 執行個體）也能連線至 Google Cloud API 與服務（例如 Gemini Enterprise Agent Platform、Cloud Storage 與 BigQuery）。

### IP 廣播

您必須將 Private Google Access 子網路範圍或 Private Service Connect 端點 IP 位址，透過 Cloud Router 以自訂廣播路徑的形式，廣播至地端與多雲環境。詳情請參閱[廣播自訂 IP 範圍](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)。

### 防火牆規則

您必須確保地端與多雲環境的防火牆設定，允許來自 Private Google Access 或 Private Service Connect 子網路 IP 位址的出站流量。

### DNS 設定

- 您的地端網路必須設定 DNS 區域與記錄，讓對 `REGION-aiplatform.googleapis.com` 或 `aiplatform.googleapis.com` 的請求能解析至 [Private Google Access 子網路](https://docs.cloud.google.com/vpc/docs/configure-private-google-access-hybrid.md.txt#config-domain) 或 [Private Service Connect 端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt#on-premises) 的 IP 位址。
- 您可以建立 Cloud DNS 代管私人區域並使用 Cloud DNS 入站伺服器政策，或設定地端名稱伺服器。例如，您可以使用 [BIND](https://wikipedia.org/wiki/BIND) 或 [Microsoft Active Directory DNS](https://learn.microsoft.com/windows-server/networking/dns/dns-top)。
- 如果您的地端網路已連線至 VPC 網路，您可以使用 Private Service Connect，透過端點的內部 IP 位址，從地端主機存取 Google API 與服務。詳情請參閱[從地端主機存取端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt#on-premises)。
