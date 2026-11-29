---
title: "Private Service Connect 介面"
original_title: "PSC Interfaces"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-interfaces"
lastmod: "2026-11-20T00:25:09+00:00"
---

部分 Gemini Enterprise Agent Platform [服務生產者](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt)
要求您透過
[Private Service Connect 介面](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces.md.txt)
連線至其服務。
這些服務列於
[Gemini Enterprise Agent Platform 存取方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods)
表格中。

建立 Private Service Connect 介面時，系統也會建立一個至少有兩個網路介面的
VM 執行個體。第一個介面連線至生產者 VPC 網路中的子網路。第二個介面則向消費者網路中的
[網路附件](https://docs.cloud.google.com/vpc/docs/about-network-attachments.md.txt) 子網路
請求連線。若獲得接受，此介面會從消費者子網路取得一個內部 IP 位址。

在這條私密連線的服務生產者一端，有一個 VPC 網路，您的服務資源會在其中佈建。這個
網路是專為您建立的，只包含您的資源。
生產者與消費者網路之間的連線能力，是透過 Private Service Connect 介面建立的。

下圖顯示的 Gemini Enterprise Agent Platform Pipelines 架構中，
Gemini Enterprise 是在消費者的網路中啟用與管理。
Gemini Enterprise Agent Platform Pipelines 資源以 Google 代管的
基礎架構即服務（IaaS）形式，部署在服務生產者的 VPC
網路中。由於 Private Service Connect 介面是以消費者子網路的 IP 位址部署，
生產者的網路可以存取消費者學習到的路由，這些路由可橫跨 VPC 網路、
多雲環境與地端網路。

![image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-ai-psc-interfaces.png)

## 功能與限制

Private Service Connect
（PSC）介面的功能與限制如下：

- 服務消費者在其 VPC 網路中建立網路附件，這個資源代表私密連線中屬於他們的那一端。
- 服務生產者建立受管理的資源，並附帶一個參照消費者網路附件的 PSC 介面。
- 消費者接受連線後，PSC 介面會從消費者 VPC 網路的子網路取得一個內部 IP 位址，從而實現安全、私密且雙向的通訊。
- [網路附件的子網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set-up-vpc-network) 支援 RFC 1918 與非 RFC 1918 位址，但子網路 `100.64.0.0/10` 與 `240.0.0.0/4` 除外。
- Gemini Enterprise Agent Platform 只能連線至可從指定網路路由的 RFC 1918 IP 位址範圍。
- Private Service Connect 介面不支援外部 IP 位址。
- Gemini Enterprise Agent Platform 無法連線至私下使用的公開 IP 位址，或下列
  非 RFC 1918 範圍：

  - `100.64.0.0/10`
  - `192.0.0.0/24`
  - `192.0.2.0/24`
  - `198.18.0.0/15`
  - `198.51.100.0/24`
  - `203.0.113.0/24`
  - `240.0.0.0/4`

## Private Service Connect 連線偏好設定

Private Service Connect 在部署網路附件時提供連線偏好設定，
用來決定來自生產者的連線請求是自動接受，還是需要手動核准。在 Gemini Enterprise Agent Platform 中，
以「自動接受所有專案的連線」（`ACCEPT_AUTOMATIC`）或「接受所選專案的連線」
（`ACCEPT_MANUAL`）偏好設定存取網路附件時，處理方式如下：

- 設定為 `ACCEPT_MANUAL` 連線偏好設定的網路附件，在 Gemini Enterprise Agent Platform 中受到支援，無須在已接受的專案中設定 Gemini Enterprise Agent Platform 專案 ID。
- 對於 `ACCEPT_AUTOMATIC` 與 `ACCEPT_MANUAL` 兩種連線偏好設定，Gemini Enterprise Agent Platform 都會使用權限（`compute.networkAttachments.update` 與 `compute.regionOperations.get`），授權代管 Gemini Enterprise Agent Platform 的租戶專案將網路附件用於 PSC 介面部署。

如要進一步瞭解 IAM 與部署指南，請參閱
[為 Gemini Enterprise Agent Platform 資源設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。

## Private Service Connect 介面部署選項

如要建立 Private Service Connect 介面，請先在消費者 VPC 內部署一個與您的生產者服務位於相同區域的子網路。
請查看特定服務的需求，確認沒有應避免使用的子網路範圍。
接著建立一個參照該子網路的網路附件。建議您將分配給網路附件的子網路
專門保留給 Private Service Connect 介面部署使用。

下列頁面討論 Gemini Enterprise Agent Platform
Private Service Connect 介面的特定用途：

- [為管線設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt)
- [將 Private Service Connect 介面用於 Gemini Enterprise Agent Platform Training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)
- [在 Gemini Enterprise Agent Platform 上建立 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#enable-psc-i)
- [將 Private Service Connect 介面與 Agent Runtime 搭配使用](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/private-service-connect-interface)

## VPC Service Controls 注意事項

Gemini Enterprise Agent Platform 生產者的服務能否存取公開網際網路，
取決於您專案的安全性設定，具體而言取決於您是否
使用 VPC Service Controls。

- **未使用 VPC Service Controls**：代管 Gemini Enterprise Agent Platform 的 Google 代管租用環境保有其預設的網際網路存取能力。這類向外流量會直接從執行您的生產者服務的安全 Google 代管環境向外傳送。此行為的例外是 Agent Runtime，它不提供網際網路向外連線。您必須改為部署一台具有 RFC 1918 位址的 Proxy VM 來進行網際網路向外連線。
- **使用 VPC Service Controls**：當您的專案屬於 VPC Service Controls 邊界的一部分時，代管 Gemini Enterprise Agent Platform 的 Google 代管租用環境的預設網際網路存取會被邊界封鎖，以防止資料外洩。如要在此情境下允許存取公開網際網路，您必須明確設定一條安全的向外路徑，將流量透過您的 VPC 網路路由。建議的做法是在 VPC 邊界內設定 Proxy 伺服器，並建立 Cloud NAT 閘道，讓 Proxy VM 能存取網際網路。

如要進一步瞭解 VPC Service Controls 注意事項，請參閱
[搭配 Gemini Enterprise Agent Platform 使用 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。

## 部署注意事項

以下事項是關於從您的地端、
多雲與 VPC 工作負載，通訊至 Google 代管的
Gemini Enterprise Agent Platform 服務時的注意事項。

### Gemini Enterprise Agent Platform 子網路建議

下表列出支援 Private Service Connect 介面的 Gemini Enterprise Agent Platform
服務的建議子網路範圍。

| Gemini Enterprise Agent Platform feature | Recommended subnet range |
|---|---|
| Agent Platform Pipelines | /28 |
| Custom training jobs | /28 |
| Ray on Agent Platform | /28 |
| Agent Runtime | /28 |

### IP 放送

- 使用 Private Service Connect 介面連線至消費者 VPC 網路中的服務時，您要從 VPC 網路的[支援 IP 範圍清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set-up-vpc-network)中選擇一個 IP 位址。
- 根據預設，除非設定了自訂放送模式，否則 Cloud Router 會放送一般的 VPC 子網路。詳情請參閱[自訂放送](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes.md.txt#am-custom)。
- 網路附件與 Private Service Connect 介面之間的連線具有[傳遞性](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces.md.txt#other-networks)。生產者 VPC 網路中的工作負載可以與連線至消費者 VPC 網路的工作負載通訊。

### 防火牆規則

Private Service Connect 介面是由生產者機構建立與管理，
但它們位於消費者 VPC
網路中。為了消費者端的安全性，建議防火牆規則以消費者 VPC 網路的 IP 位址範圍為依據。您必須
更新防火牆規則，允許網路附件子網路存取
消費者的網路。詳情請參閱
[限制生產者至消費者的入站流量](https://docs.cloud.google.com/vpc/docs/configure-security-network-attachments.md.txt#producer-to-consumer-ingress)。

### 網域名稱解析

單獨使用 Private Service Connect 介面時，必須透過服務的內部 IP 位址連線至
服務。這並不是生產系統的建議做法，因為 IP 位址可能會變更，導致設定
脆弱易壞。

改為實作 DNS 對等互連後，Gemini Enterprise Agent Platform 生產者便能解析
並連線至您 VPC 以及地端或多雲網路中的服務。這是
透過查詢您 VPC 網路內 Cloud DNS 私人區域的記錄來達成的，可確保即使
底層 IP 位址有所變更，也能穩定、可靠地存取服務。

詳情請參閱
[設定私人 DNS 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set-up-private-dns-peering)。

## 後續步驟

- 瞭解 [網路附件規格](https://docs.cloud.google.com/vpc/docs/about-network-attachments.md.txt#specifications)。
- 試做 [將 Private Service Connect 介面與 Agent Platform Pipelines 搭配使用的程式碼研究室](https://codelabs.developers.google.com/psc-interface-pipelines)。
- 試做 [使用明確 Proxy 連線至非 rfc1918 端點並搭配 Agent Platform Pipelines 的程式碼研究室](https://codelabs.developers.google.com/pipelines-psc-interface-proxy)。
