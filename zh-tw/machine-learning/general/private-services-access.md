---
title: "私人服務存取"
original_title: "Private Services Access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access"
lastmod: "2026-11-20T00:25:09+00:00"
---

注意：對於支援 Private Service Connect (PSC) 的 Gemini Enterprise Agent Platform 服務，請使用 PSC，因為它是建議的連線方法。僅在 PSC 不可用的服務上使用私人服務存取。

<br />

在[Gemini Enterprise Agent Platform 的私人存取選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#private-access)表格的 **Private services access** 欄中有勾選符號 Yes 的 Gemini Enterprise Agent Platform 服務，要求您透過[私人服務存取](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt)連線至其服務。

這些由 Google 管理的 Gemini Enterprise Agent Platform 服務，支援與服務消費者的地端、多雲與 VPC 工作負載進行雙向通訊。

這種私人通訊完全透過內部 IP 位址進行。VM 執行個體不需要網際網路存取或外部 IP 位址，即可連線至可透過私人服務存取使用的服務。

Gemini Enterprise Agent Platform 提供託管於 Google 管理的 VPC 網路中的服務。私人服務存取可讓您透過 VPC Network Peering 連線，連線至這些 Gemini Enterprise Agent Platform 與第三方服務的內部 IP 位址。

下圖顯示一個[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)架構，其中用於訓練工作與管線工作的 Agent Platform API，會在服務專案（`serviceproject`）中啟用與管理，作為 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 部署的一部分。這些元件會以 Google 管理的 Infrastructure-as-a-Service (IaaS) 形式，部署在服務生產者的 VPC 網路中。服務消費者的 VPC 網路（`hostproject`）會透過私人服務存取連線存取這些服務。

![image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-private-services-access.png)

## 私人服務存取部署選項

您可以建立新的私人連線，或修改現有連線。在設定私人服務存取之前，請先了解選擇 VPC 網路與 IP 位址範圍的[考量事項](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#considerations)。

如要建立新的私人連線，您必須先建立[已分配的 IP 範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#procedure)，然後在您的 VPC 網路與 Google 管理的 Gemini Enterprise Agent Platform 服務之間建立[私人連線](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#creating-connection)。

或者，您也可以修改現有連線。如需更多資訊，請參閱[修改私人連線](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#modifying-connection)。

### Gemini Enterprise Agent Platform 子網路建議

下表列出 Gemini Enterprise Agent Platform 服務的建議子網路範圍。

| Gemini Enterprise Agent Platform feature | Recommended subnet range |
|---|---|
| Gemini Enterprise Agent Platform Pipelines | /21 |
| [Custom training jobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#reserving-ip-ranges) | /19 |
| Vector Search online queries | /16 |
| [Private services access endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt) | /21 |

## 部署考量事項

以下是一些重要考量事項，會影響您如何在地端、多雲與 VPC 工作負載與 Google 管理的 Gemini Enterprise Agent Platform 服務之間建立通訊。

### IP 放送

您必須將私人服務存取子網路範圍，作為自訂放送路由從 Cloud Router 放送。如需更多資訊，請參閱[放送自訂 IP 範圍](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)。

### VPC Network Peering

服務生產者的網路可能沒有正確的路由可將流量導向您的地端網路。依預設，服務生產者的網路只會從您的 VPC 網路得知子網路路由。因此，任何不是來自子網路 IP 範圍的請求，都會被服務生產者丟棄。

因此，在您的 VPC 網路中，您必須[更新對等連線](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#update-peer-connection)，將自訂路由匯出至服務生產者的網路。匯出路由會將您 VPC 網路中所有符合條件的靜態與動態路由（例如前往您地端網路的路由）傳送至服務生產者的網路。服務生產者的網路會自動匯入這些路由，然後可以透過 VPC 網路將流量傳回您的地端網路。

### 防火牆規則

您必須更新連接您的地端與多雲環境至 Google Cloud 的 VPC 網路防火牆規則，允許來自及前往私人服務存取子網路的傳入與傳出流量。
