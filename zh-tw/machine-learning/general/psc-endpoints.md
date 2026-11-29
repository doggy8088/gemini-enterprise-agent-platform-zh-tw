---
title: "PSC 端點"
original_title: "PSC Endpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints"
lastmod: "2026-11-20T00:25:30+00:00"
---

部分 Gemini Enterprise Agent Platform 服務生產者要求您透過 [Private Service Connect 端點](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt#endpoints)連線至其服務。這些服務列於 [Gemini Enterprise Agent Platform 存取方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods)表格中。它們支援從服務消費者的地端、多雲與 VPC 工作負載，到 Google 管理的 Gemini Enterprise Agent Platform 服務的單向通訊。用戶端使用內部 IP 位址連線至端點。Private Service Connect 會執行網路位址轉譯 (NAT)，將請求路由至服務。

服務消費者可以建立消費者端點，使用自己的內部 IP 位址存取這些 Gemini Enterprise Agent Platform 服務，無需離開其 VPC 網路或使用外部 IP 位址。該端點使用 Private Service Connect 轉送規則，連線至另一個 VPC 網路中的服務。

在私人連線的服務生產者端，有一個 VPC 網路，您的服務資源會在其中佈建。此網路是專為您建立的，且只包含您的資源。

下圖顯示一個 Vector Search 架構，其中 Vector Search API 會在服務專案（`serviceproject`）中啟用與管理，作為 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 部署的一部分。Vector Search Compute Engine 資源會以 Google 管理的 Infrastructure-as-a-Service (IaaS) 形式，部署在服務生產者的 VPC 網路中。

Private Service Connect 端點會部署在服務消費者的 VPC 網路（`hostproject`）中，用於索引查詢，此外還有用於私人索引建立的[適用於 Google API 的 Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/googleapi-access-methods.md.txt#psc)。

如需更多資訊，請參閱 [Private Service Connect 端點](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt#endpoints)。

![image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-psc-endpoints.png)

在設定 Private Service Connect 端點之前，請先了解存取[考量事項](https://docs.cloud.google.com/vpc/docs/about-accessing-vpc-hosted-services-endpoints.md.txt#limitations)。

## Private Service Connect 端點部署選項

Private Service Connect 服務附件是從生產者服務（例如 Gemini Enterprise Agent Platform）產生的。作為消費者，您可以在一或多個 VPC 網路中部署消費者端點，以取得服務生產者的存取權。

## 部署考量事項

下列各節討論從您的地端、多雲與 VPC 工作負載，到 Google 管理的 Gemini Enterprise Agent Platform 服務之間通訊的考量事項。

### Private Service Connect 後端

Google 不支援將 [Private Service Connect 後端](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends.md.txt)與 Gemini Enterprise Agent Platform 線上預測端點搭配使用。

### IP 放送

- 當您使用 Private Service Connect 連線至另一個 VPC 網路中的服務時，您會從您 VPC 網路中的[一般子網路](https://docs.cloud.google.com/vpc/docs/subnets#purpose)選擇一個 IP 位址。

- 依預設，Cloud Router 會放送一般 VPC 子網路，除非設定了自訂放送模式。如需更多資訊，請參閱[自訂放送模式](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes#am-custom)。

- 消費者端點的 IP 位址必須與服務生產者的服務附件位於相同區域。如需更多資訊，請參閱[服務附件](https://docs.cloud.google.com/vpc/docs/private-service-connect#service-attachments)與[透過端點存取已發布的服務](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services)。

### 防火牆規則

您必須更新連接您的地端與多雲環境至 Google Cloud 的 VPC 網路防火牆規則，允許傳出流量前往 Private Service Connect 端點子網路。如需更多資訊，請參閱[防火牆規則](https://docs.cloud.google.com/vpc/docs/manage-security-private-service-connect-consumers.md.txt#firewall-rules)。

### ServiceAttachment 重用

> [!NOTE]
> **Note:** 本節說明網路資源重用，這與[模型共同託管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt)不同，後者說明使用 `DeploymentResourcePool` 的運算資源重用。

當多個 Gemini Enterprise Agent Platform 預測端點設定為使用 Private Service Connect，且具有相同的專案允許清單時，它們可能會共用同一個 `ServiceAttachment` 資源。這可讓允許清單中的消費者專案，透過同一個 `ServiceAttachment` 連線至這些預測端點。此重用並不保證一定發生。

如果預測端點使用不同的專案允許清單，它們會使用不同的 `ServiceAttachment` 資源，以確保只接受來自其各自允許清單中專案的連線。

當多個預測端點共用一個 `ServiceAttachment` 時，建議您為該 `ServiceAttachment` 建立並重用一個 Private Service Connect 端點，而不是為每個預測端點建立各自的 Private Service Connect 端點。
