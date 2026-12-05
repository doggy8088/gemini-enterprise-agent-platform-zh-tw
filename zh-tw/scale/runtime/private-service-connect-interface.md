---
title: "Private Service Connect 介面"
original_title: "Private Service Connect Interface"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface"
lastmod: "2026-12-04T00:47:42+00:00"
---

Agent Runtime 支援 Private Service Connect 介面（PSC 介面）與 DNS 對等互連，可提供私密且安全的輸出流量，讓您的代理程式能安全存取 VPC 或地端網路中的資源。

<br />

本文說明搭配 Agent Runtime 使用 PSC 介面的總覽與設定細節。

## 總覽

您的代理程式部署在安全的 Google 代管網路中，無法存取您的 Virtual Private Cloud（VPC）網路。PSC 介面會在您的網路與代理程式之間建立私密且安全的橋接，是與 VPC、地端及多雲環境中私密代管服務互動的建議方案。

設定 PSC 介面後，Agent Runtime 會在代理程式執行所在的 Google 持有租戶專案中佈建一個介面。此介面會直接連線至您專案中的[網路連結](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments.md.txt)。代理程式與 VPC 之間的所有流量都在 Google 的網路內安全傳輸，絕不經過公開網際網路。

除了提供私密存取之外，使用 VPC Service Controls 時也必須有 PSC 介面才能啟用網際網路存取。

代理程式能否存取公開網際網路，取決於專案的安全設定，具體而言就是您是否使用 VPC Service Controls。

- **未使用 VPC Service Controls**：當您只為代理程式設定 PSC 介面時，代理程式的流量會路由至您的 VPC。依預設，您的 VPC 不會為這類流量提供通往公開網際網路的輸出路徑。若要為代理程式啟用網際網路存取，您必須在 VPC 內明確設定輸出路徑。例如，您可以在 VPC 中設定專用的 Proxy VM。詳情請參閱 [Agent Runtime PSC Interface Codelab](https://codelabs.developers.google.com/agent-engine-psc-interface-private)。

- **使用 VPC Service Controls**：當您的專案屬於 VPC Service Controls 邊界的一部分時，邊界會封鎖代理程式預設的網際網路存取，以防止資料外洩。若要讓代理程式在此情境下存取公開網際網路，您必須明確設定一條安全的輸出路徑，將流量路由經過您的 VPC。建議的做法是在 VPC 邊界內設定 Proxy 伺服器，並建立 Cloud NAT 閘道，讓 Proxy VM 能存取網際網路。

## Private Service Connect 介面的設定細節

若要使用 Private Service Connect 介面為已部署的代理程式啟用私密連線能力，您需要在使用者專案中設定 VPC 網路、子網路與網路連結。

### 子網路 IP 範圍需求

Agent Runtime 要求每個 Agent Engine 使用者專案至少有一個 /28 子網路。

網路連結的子網路支援 RFC 1918 與非 RFC 1918 位址，但 `100.64.0.0/20` 與 `240.0.0.0/4` 子網路除外。Agent Runtime 只能連線至可從指定網路路由的 RFC 1918 IP 位址範圍，無法連線至私下使用的公開 IP 位址或下列非 RFC 1918 範圍：

- `100.64.0.0/20`
- `192.0.0.0/24`
- `192.0.2.0/24`
- `198.18.0.0/15`
- `198.51.100.0/24`
- `203.0.113.0/24`
- `240.0.0.0/4`

詳情請參閱[設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。

### 搭配共用 VPC 使用 Private Service Connect 介面

您可以搭配[共用 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 架構使用 Private Service Connect 介面：將 Agent Runtime 建立在服務專案中，同時使用中央主專案的網路。

若要讓服務專案使用主專案的網路，服務專案的 Agent Platform Service Agent 需要在主專案上擁有 Compute Network User（`roles/compute.networkUser`）角色。

請完成下列步驟：

1. 在主專案中[建立子網路](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#add-subnets)。

2. 在服務專案或主專案中[建立網路連結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#create-network-attachment)。網路連結可以建立在任何與共用 VPC 相連的專案中，但我們建議將網路連結放在服務專案，以簡化權限管理：

   - **網路連結位於服務專案（建議）**：將 Compute Network Admin（`roles/compute.networkAdmin`）角色授予服務專案的 Agent Platform Service Agent。服務代理程式需要此角色，才能更新網路連結以接受來自 Google 內部專案的流量。如果您不想使用 Compute Network Admin 角色，也可以改為建立一個具備下列權限的[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)，並將該角色授予服務專案的 Agent Platform Service Agent：

     - `compute.networkAttachments.get`
     - `compute.networkAttachments.update`
     - `compute.regionOperations.get`

     <br />

   - **網路連結位於主專案**：請完成下列步驟：

     1. 在主專案中啟用 Agent Platform API。詳情請參閱[設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#before-you-begin)。

     2. 如果主專案中尚不存在 Agent Platform Service Agent，請使用下列指令建立：

        ```bash
        gcloud beta services identity create --service=aiplatform.googleapis.com --project=PROJECT_ID
        ```

        其中 <var translate="no">PROJECT_ID</var> 是您的專案 ID。
     3. 將 Compute Network Admin（`roles/compute.networkAdmin`）角色授予主專案的 Agent Platform Service Agent。詳情請參閱[設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#before-you-begin)。如果您不想使用 Compute Network Admin 角色，也可以改為建立一個具備下列權限的[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)，並將該角色授予主專案的 Agent Platform Service Agent：

        - `compute.networkAttachments.get`
        - `compute.networkAttachments.update`
        - `compute.regionOperations.get`

        <br />

     4. 在主專案上，將 Compute Network User（`roles/compute.networkUser`）角色授予服務專案的 Agent Platform Service Agent，該服務專案即為部署代理程式所在的專案。如果您不想使用 Compute Network User 角色，也可以改為建立一個具備 `compute.networkAttachments.get` 權限的[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)，並在主專案上將該角色授予服務專案的 Agent Platform Service Agent。只要網路連結位於與部署代理程式的專案不同的專案中，就適用此要求。

### DNS 對等互連

Private Service Connect 介面提供安全的網路路徑，DNS 對等互連則提供服務探索機制。使用 PSC 介面時，您需要知道 VPC 網路中服務的具體 IP 位址。雖然可以使用內部 IP 位址連線至服務，但對於 IP 可能變動的正式環境系統並不建議這麼做。透過 DNS 對等互連，已部署的代理程式可以使用穩定、易讀的 DNS 名稱（而非 IP 位址）連線至您 VPC 網路中的服務。DNS 對等互連讓已部署的代理程式能使用您 VPC 中 Cloud DNS 私人區域的記錄來解析 DNS 名稱。詳情請參閱[設定私人 DNS 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set-up-private-dns-peering)。

## 限制

搭配 Agent Runtime 使用 Private Service Connect 介面有下列限制：

- 若不重新建立資源，就無法變更 Runtime 代理程式現有的 Private Service Connect 介面。

## 後續步驟

指南

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


瞭解依據開發需求在 Agent Platform Runtime 上部署代理程式的五種方式。
