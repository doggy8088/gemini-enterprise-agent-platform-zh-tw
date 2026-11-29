---
title: "網路安全總覽"
original_title: "Netsec Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 支援企業網路選項，可用於存取 Gemini Enterprise Agent Platform 端點與服務，協助您：

- 從地端或多雲環境安全存取您的 Gemini Enterprise Agent Platform 資源。
- 保護您的 Gemini Enterprise Agent Platform 成果免於外洩。
- 為您的 Gemini Enterprise Agent Platform 資源設定網路流量。

本頁適用於已熟悉 Google Cloud 網路概念的企業網路架構師與管理員。

## Gemini Enterprise Agent Platform 的公開存取

可從網際網路存取的 Gemini Enterprise Agent Platform 服務，在[從地端與多雲環境存取 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods)表格的 **Public internet** 欄中會有勾選符號 Yes。這些服務的 API 會解析為完整網域名稱 `REGION-aiplatform.googleapis.com`，該名稱會傳回可公開路由的 IP 位址。

## Gemini Enterprise Agent Platform 的私人存取選項

Gemini Enterprise Agent Platform 支援下列選項，可讓您私下存取 Gemini Enterprise Agent Platform 端點與服務，無需為您的 Google Cloud 資源指派外部 IP 位址：

- [以 Private Service Connect (PSC) 部署的 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt)可安全、私下且明確地存取 Gemini Enterprise Agent Platform 服務，無需 VPC 對等互連等複雜設定（這類設定會導致對等網路路由表交換與 IP 位址分配），讓連線至服務更加容易。它是服務消費者與生產者雙方的重要解決方案，可簡化網路管理並提升安全性。Private Service Connect 提供下列功能：
  - **PSC Endpoints**：消費者可以在其 VPC 中建立轉送規則，參照服務附件。這會在其網路內建立一個私人 IP 位址，讓內部資源（例如 VM）與透過混合式網路連線的跨雲端用戶端存取 Gemini Enterprise Agent Platform。
  - **PSC Backends**：消費者可以使用 PSC 網路端點群組 (NEG) 作為內部或外部區域負載平衡器的後端。這可啟用負載平衡器功能，例如：
    - 傳入流量的記錄與監控
    - 流量管理
    - Google Cloud Armor 整合
    - 透過 VPC 對等互連的傳遞性
- [適用於 Google API 的 Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#psc)可讓您的 Google Cloud 資源或地端系統連線至您 VPC 網路中的端點，該端點會將請求轉送至 Google API 與服務。
- [Private Google Access](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#enable-pga)：
  - 讓您的 Google Cloud 資源透過 VPC 網路的預設網際網路閘道，連線至 Google API 與服務的[標準外部 IP 位址或 Private Google Access 網域與虛擬 IP (VIP) 位址](https://docs.cloud.google.com/vpc/docs/configure-private-google-access#config)。
  - 讓您的地端主機透過 Cloud VPN 通道或 VLAN 連結，使用 [Private Google Access 專用網域與 VIP](https://docs.cloud.google.com/vpc/docs/private-google-access-hybrid.md.txt#private-vips) 之一，連線至 Google API 與服務。
- [以私人服務存取 (PSA) 部署的 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access.md.txt)可在您的 Virtual Private Cloud (VPC) 網路與服務生產者（Gemini Enterprise Agent Platform）的 VPC 網路之間建立私人連線。私人服務存取的基礎架構是消費者與生產者網路之間的 VPC 對等互連，可讓網路之間交換路由。以下是私人服務存取 (PSA) 的功能與限制：
  - PSA 建立在 VPC Network Peering 之上。當您設定 PSA 時，Google Cloud 會在您的 VPC 網路與服務生產者的 VPC 網路之間建立對等連線。
  - PSA 的一項關鍵要求是，您（服務消費者）必須分配一個專用的內部 IP 位址範圍供服務生產者使用。此範圍會被保留，且無法在您自己的 VPC 中使用，這有助於防止 IP 位址衝突。
  - 連線建立後，服務生產者會在其自己的 VPC 網路內，使用您分配的位址範圍中的 IP 位址，佈建您請求的資源。這些資源會與您的專案隔離。
  - VPC 對等互連不具傳遞性。
  - Private Service Connect 透過端點、後端或介面，相較於私人服務存取提供了顯著的增強，包括網路傳遞性與較低的 IP 位址消耗。因此，Private Service Connect 是建議的解決方案。
- [以 PSC 介面部署的 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-interfaces.md.txt)可讓流量從服務生產者（Gemini Enterprise Agent Platform）的網路流向消費者的網路。這對於受管理服務需要與客戶 VPC、地端或多雲網路中的資源互動的情境非常有用。

## Gemini Enterprise Agent Platform 存取方法

下表顯示從地端與多雲環境連線至 Gemini Enterprise Agent Platform 服務時支援的存取方法。在此表中，勾選符號 Yes 表示支援該存取方法。如需將存取方法與特定 Gemini Enterprise Agent Platform 服務搭配使用的更多資訊，請按一下 *Learn more* 連結。

| Gemini Enterprise Agent Platform product | Public internet | Private Service Connect for Google APIs | Private Google Access | Private services access | Private Service Connect endpoint | Private Service Connect interface |
|---|---|---|---|---|---|---|
| Batch inferences | Yes | Yes | Yes |   |   |   |
| Datasets | Yes | Yes | Yes |   |   |   |
| Vertex AI Feature Store (Bigtable online serving) | Yes |   | Yes |   |   |   |
| Vertex AI Feature Store (optimized online serving) ([Deprecated](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)) | Yes |   |   |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_private) |   |
| Claude / Anthropic on Agent Platform | Yes | Yes | Yes |   |   |   |
| Generative AI on Gemini Enterprise Agent Platform (Gemini) | Yes | Yes | Yes |   |   |   |
| Model Registry | Yes | Yes | Yes |   |   |   |
| Online inference - dedicated public endpoint | Yes | Yes | Yes |   |   |   |
| Online inference - shared public endpoint | Yes | Yes | Yes |   |   |   |
| Online inference - dedicated private endpoint |   |   |   |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt) |   |
| Online inference - private endpoint |   |   |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt) |   |   |
| Vector Search (index creation) | Yes | Yes | Yes |   |   |   |
| Vector Search (index query) | Yes |   |   | Yes | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt) |   |
| Ray on Agent Platform (data plane) | Yes |   |   | Yes |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress) |
| Agent Platform Pipelines, custom training, Ray on Agent Platform (control plane) | Yes | Yes | Yes |   |   |   |
| Custom training (data plane) |   |   |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt) |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt) |
| Agent Platform Pipelines |   |   |   | Yes |   | Yes [Learn more](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt) |
| Agent Runtime | Yes | Yes | Yes |   |   | Yes [Learn more](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i) |

## 保護您的 Gemini Enterprise Agent Platform 資源

如要降低 Gemini Enterprise Agent Platform 資源的資料外洩風險，您可以使用 VPC Service Controls 將其置於服務範圍內。

- 如要了解 VPC Service Controls，請參閱 [VPC Service Controls 總覽](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt)。
- 如需詳細指引，請參閱 [VPC Service Controls 與 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。
- 如要了解費用，請查看[定價](https://cloud.google.com/vpc-service-controls/pricing)。

## 後續步驟

- 了解如何為 Gemini Enterprise Agent Platform [設定 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)。
- 了解如何[設定從 Gemini Enterprise Agent Platform 到其他網路的連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/hybrid-connectivity.md.txt)。
- 如需設定 VPC 網路的一般指引與最佳做法，請參閱[連線多個 VPC 網路](https://cloud.google.com/architecture/best-practices-vpc-design#connecting_multiple_networks)。
- 進一步了解如何使用 [Google Cloud Network Connectivity 產品](https://docs.cloud.google.com/network-connectivity/docs/how-to/choose-product.md.txt#google-cloud)，例如 Cloud VPN、Cloud Interconnect 與 Cloud Router，將您的非 Google Cloud（地端或多雲）網路連線至 Google Cloud Virtual Private Cloud (VPC) 主機網路。
