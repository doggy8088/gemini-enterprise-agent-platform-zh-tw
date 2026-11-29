---
title: "使用 Private Service Connect 存取 Vertex 生成式 AI"
original_title: "Vertex PSC Gen AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-gen-ai"
lastmod: "2026-11-20T00:25:30+00:00"
---

地端主機可以透過公開網際網路，或透過使用 Private Service Connect
(PSC) 搭配 Cloud VPN 或 Cloud Interconnect 的混合式網路架構，
以私人方式連接 Agent Platform。兩種選項都提供 SSL/TLS
加密。但私人選項的效能好得多，
因此建議用於關鍵應用程式。

在本教學課程中，您將使用
[高可用性 VPN (HA VPN)](https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview.md.txt#ha-vpn)
透過 Cloud NAT 公開存取 Agent Platform；
並透過兩個 Virtual Private Cloud (VPC) 網路
以私人方式存取，這兩個網路可作為多雲和地端私人連線的基礎。

本教學課程的對象是熟悉 Gemini Enterprise Agent Platform、
VPC、Google Cloud 控制台和
[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 的企業網路管理員、資料
科學家和研究人員。熟悉
[Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)
會有幫助，但不是必要條件。

![使用 Private Service Connect 存取 Agent Platform 的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-psc-gen-ai1.png)

## 目標

- 建立兩個 VPC 網路，如上圖所示：
  - 其中一個（`onprem-vpc`）代表地端網路。
  - 另一個（`vertex-networking-vpc`）用於存取 Agent Platform 的 REST API。
- 部署 HA VPN 閘道、Cloud VPN 通道和 Cloud Router，以連接 `vertex-networking-vpc` 和 `onprem-vpc`。
- 建立 Private Service Connect (PSC) 端點，將請求轉送至 GenAI REST API。
- 在 `vertex-networking-vpc` 中設定 Cloud Router 自訂通告路由，向 `onprem-vpc` 宣告 Private Service Connect 端點的路由。
- 在 `onprem-vpc` 中建立 Compute Engine VM 執行個體，代表透過 HA VPN 向 GenAI REST API 傳送請求的用戶端應用程式。

## 費用


在本文件中，您會使用下列 Google Cloud 的計費元件：


- [Artifact Registry](https://docs.cloud.google.com/artifact-registry/pricing)
- [Cloud NAT](https://docs.cloud.google.com/nat/pricing)
- [Cloud Storage](https://docs.cloud.google.com/storage/pricing)
- [Cloud VPN](https://docs.cloud.google.com/network-connectivity/pricing#vpn-pricing)
- [Compute Engine](https://cloud.google.com/compute/all-pricing)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
- [Virtual Private Cloud](https://docs.cloud.google.com/vpc/pricing)


若要根據預計用量產生費用估算，
請使用[定價計算機](https://docs.cloud.google.com/products/calculator)。
新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)資格。

<br />

完成本文件所述的工作後，您可以刪除所建立的資源，
以避免持續計費。如需更多資訊，請參閱
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-gen-ai.md.txt#clean-up)。

## 開始之前

1. 在 Google Cloud 控制台中，前往專案選取器頁面。

   [前往專案選取器](https://console.cloud.google.com/projectselector2/home/dashboard)
2. 選取或建立 Google Cloud 專案。

   **選取或建立專案所需的角色**
   - **選取專案**：選取專案不需要特定的 IAM 角色——您可以選取任何已獲授角色的專案。
   - **建立專案**：若要建立專案，您需要 Project Creator 角色（`roles/resourcemanager.projectCreator`），其中包含 `resourcemanager.projects.create` 權限。[瞭解如何授予
     角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。
3.
   [確認已為您的 Google Cloud 專案啟用計費功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

4. 如果您不是專案擁有者，專案擁有者必須授予您 `roles/resourcemanager.projectIamAdmin ` IAM 角色。您需要擁有此角色，才能為自己和服務帳戶授予 IAM 角色和權限。
5. 開啟 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor.md.txt) 以執行本教學課程中列出的指令。Cloud Shell 是 Google Cloud 的互動式殼層環境，可讓您從網頁瀏覽器管理專案和資源。
6. 在 Cloud Shell 中，將目前的專案設為您的 Google Cloud 專案 ID，並將相同的專案 ID 儲存到 `projectid` 殼層變數中：

   ```
     projectid="PROJECT_ID"
     gcloud config set project ${projectid}
   ```
   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。如有需要，您可以在 Google Cloud 控制台中找到專案 ID。如需更多資訊，請參閱[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。
7.
   將角色授予您的使用者帳戶。請針對下列每一個
   IAM 角色各執行一次下列指令：
   `
   roles/compute.instanceAdmin.v1,
   roles/compute.networkAdmin,
   roles/compute.securityAdmin,
   roles/dns.admin,
   roles/iap.tunnelResourceAccessor,
   roles/iam.serviceAccountCreator,
   roles/iam.serviceAccountUser,
   roles/iam.serviceAccountDeleter,
   roles/resourcemanager.projectIamAdmin,
   roles/servicedirectory.editor,
   roles/servicemanagement.quotaAdmin,
   roles/aiplatform.user
   `

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替換下列項目：
   - `PROJECT_ID`：您的專案 ID。
   - `USER_IDENTIFIER`：您的使用者帳戶的識別碼。例如，`myemail@example.com`。
   - `ROLE`：您授予使用者帳戶的 IAM 角色。
8. 
9.


   啟用 DNS、
   IAM、
   Compute Engine、
   Service Usage、
   和 Agent Platform API（若尚未啟用）：


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
   建立了該專案，透過 Owner 角色（`roles/owner`）您可能已經擁有這項權限。否則，您可以透過
   Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable dns.googleapis.com iam.googleapis.com compute.googleapis.com serviceusage.googleapis.com aiplatform.googleapis.com
   ```

<br />

## 建立兩個 VPC 網路：`vertex-networking-vpc` 和 `onprem-vpc`

在本節中，您將建立兩個 VPC 網路：一個是存取 Gemini Enterprise Agent Platform 生成式 AI
（又稱為 GenAI）API 的主要網路，
另一個則是模擬地端網路。

### 建立 VPC 網路

1. 建立用於存取 GenAI API 的 VPC 網路（`vertex-networking-vpc`）：

   ```bash
   gcloud compute networks create vertex-networking-vpc --subnet-mode custom
   ```
2. 建立用於模擬地端網路的 VPC 網路（`onprem-vpc`）：

   ```bash
   gcloud compute networks create onprem-vpc --subnet-mode custom
   ```
3. 在 `onprem-vpc` 網路中，建立名為 `onprem-vpc-subnet1` 的子網路，主要 IPv4 範圍為
   `172.16.10.0/24`：

   ```bash
   gcloud compute networks subnets create onprem-vpc-subnet1 \
      --range 172.16.10.0/24 \
      --network onprem-vpc \
      --region us-central1
   ```
4. 在 Google Cloud 控制台中，前往
   **VPC 網路**頁面中的**目前專案中的網路**分頁。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list?pageTab=CURRENT_PROJECT_NETWORKS)
5. 在 VPC 網路清單中，確認兩個
   網路已建立：`vertex-networking-vpc` 和 `onprem-vpc`。

6. 在 **VPC 網路**頁面中，按一下**目前專案中的子網路**分頁。

7. 在 VPC 子網路清單中，確認
   `onprem-vpc-subnet1` 子網路已在 `onprem-vpc` 網路中建立。

## 設定混合式連線

在本節中，您將建立兩個互相連接的 HA VPN
閘道。其中一個位於
`vertex-networking-vpc` VPC 網路。另一個位於
`onprem-vpc` VPC 網路。
每個閘道都包含一個
Cloud Router 和一對 VPN 通道。

### 建立 HA VPN 閘道

1. 在 Cloud Shell 中，建立
   `vertex-networking-vpc` VPC 網路的 HA VPN 閘道：

   ```bash
   gcloud compute vpn-gateways create vertex-networking-vpn-gw1 \
      --network vertex-networking-vpc \
      --region us-central1
   ```
2. 建立 `onprem-vpc`
   VPC 網路的 HA VPN 閘道：

   ```bash
   gcloud compute vpn-gateways create onprem-vpn-gw1 \
      --network onprem-vpc \
      --region us-central1
   ```
3. 在 Google Cloud 控制台中，前往
   **VPN** 頁面中的 **Cloud VPN 閘道**分頁。

   [前往 VPN](https://console.cloud.google.com/hybrid/vpn?tab=gateways)
4. 在 VPN 閘道清單中，確認兩個閘道（
   `vertex-networking-vpn-gw1` 和 `onprem-vpn-gw1`）已建立，
   且每個閘道都有兩個 IP 位址。

### 建立 Cloud Router

1. 在 Cloud Shell 中，為
   `vertex-networking-vpc` VPC 網路建立 Cloud Router：

   ```bash
   gcloud compute routers create vertex-networking-vpc-router1 \
      --region us-central1\
      --network vertex-networking-vpc \
      --asn 65001
   ```
2. 為 `onprem-vpc` VPC 網路建立 Cloud Router：

   ```bash
   gcloud compute routers create onprem-vpc-router1 \
      --region us-central1\
      --network onprem-vpc\
      --asn 65002
   ```

### 將 Cloud NAT 閘道新增至 `onprem-vpc` VPC 網路

在本步驟中，您將 Cloud NAT 閘道新增至
`onprem-vpc` VPC 網路的 Cloud Router。
Cloud NAT 閘道可為沒有外部 IP 位址的 Compute Engine
虛擬機器 (VM) 執行個體提供對外連線。

1. 在 Cloud Shell 中，將 Cloud NAT 閘道新增至 `onprem-vpc-router1`
   Cloud Router：

   ```bash
   gcloud compute routers nats create us-central-cloudnat-onprem \
      --router=onprem-vpc-router1 \
      --auto-allocate-nat-external-ips \
      --nat-all-subnet-ip-ranges \
      --region us-central1
   ```
2. 在 Google Cloud 控制台中，前往 **Cloud Router** 頁面。

   [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
3. 在 Cloud Router 清單中，確認 `vertex-networking-vpc-router1` 和
   `onprem-vpc-router1` 已建立。您可能需要重新整理
   Google Cloud 控制台瀏覽器分頁，才能看到新的值。

4. 在 Cloud Router 清單中，按一下 `onprem-vpc-router1`。

5. 在**路由器詳細資料**頁面中，確認 `us-central-cloudnat-onprem`
   Cloud NAT 閘道已建立。

### 建立 VPN 通道

1. 在 `vertex-networking-vpc` 網路中，建立名為
   `vertex-networking-vpc-tunnel0` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create vertex-networking-vpc-tunnel0 \
      --peer-gcp-gateway onprem-vpn-gw1 \
      --region us-central1 \
      --ike-version 2 \
      --shared-secret [ZzTLxKL8fmRykwNDfCvEFIjmlYLhMucH] \
      --router vertex-networking-vpc-router1 \
      --vpn-gateway vertex-networking-vpn-gw1 \
      --interface 0
   ```
2. 在 `vertex-networking-vpc` 網路中，建立名為
   `vertex-networking-vpc-tunnel1` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create vertex-networking-vpc-tunnel1 \
      --peer-gcp-gateway onprem-vpn-gw1 \
      --region us-central1 \
      --ike-version 2 \
      --shared-secret [bcyPaboPl8fSkXRmvONGJzWTrc6tRqY5] \
      --router vertex-networking-vpc-router1 \
      --vpn-gateway vertex-networking-vpn-gw1 \
      --interface 1
   ```
3. 在 `onprem-vpc` 網路中，建立名為
   `onprem-vpc-tunnel0` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create onprem-vpc-tunnel0 \
      --peer-gcp-gateway vertex-networking-vpn-gw1 \
      --region us-central1\
      --ike-version 2 \
      --shared-secret [ZzTLxKL8fmRykwNDfCvEFIjmlYLhMucH] \
      --router onprem-vpc-router1 \
      --vpn-gateway onprem-vpn-gw1 \
      --interface 0
   ```
4. 在 `onprem-vpc` 網路中，建立名為
   `onprem-vpc-tunnel1` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create onprem-vpc-tunnel1 \
      --peer-gcp-gateway vertex-networking-vpn-gw1 \
      --region us-central1\
      --ike-version 2 \
      --shared-secret [bcyPaboPl8fSkXRmvONGJzWTrc6tRqY5] \
      --router onprem-vpc-router1 \
      --vpn-gateway onprem-vpn-gw1 \
      --interface 1
   ```
5. 在 Google Cloud 控制台中，前往 **VPN** 頁面。

   [前往 VPN](https://console.cloud.google.com/hybrid/vpn)
6. 在 VPN 通道清單中，確認四個 VPN 通道已
   建立。

## 建立 BGP 工作階段

Cloud Router 使用邊界閘道通訊協定 (BGP) 在您的
VPC 網路（在本例中為 `vertex-networking-vpc`）
與地端網路（以 `onprem-vpc` 代表）之間交換路由。在 Cloud Router 上，
您需要為地端路由器設定介面和 BGP 對等項目。
介面和 BGP 對等項目設定合起來構成 BGP 工作階段。
在本節中，您將為 `vertex-networking-vpc` 建立兩個 BGP 工作階段，
並為 `onprem-vpc` 建立兩個 BGP 工作階段。

設定好路由器之間的介面和 BGP 對等項目後，
路由器會自動開始交換路由。

### 為 `vertex-networking-vpc` 建立 BGP 工作階段

1. 在 Cloud Shell 中，於 `vertex-networking-vpc` 網路中，為
   `vertex-networking-vpc-tunnel0` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface vertex-networking-vpc-router1 \
      --interface-name if-tunnel0-to-onprem \
      --ip-address 169.254.0.1 \
      --mask-length 30 \
      --vpn-tunnel vertex-networking-vpc-tunnel0 \
      --region us-central1
   ```
2. 在 `vertex-networking-vpc` 網路中，為
   `bgp-onprem-tunnel0` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer vertex-networking-vpc-router1 \
      --peer-name bgp-onprem-tunnel0 \
      --interface if-tunnel0-to-onprem \
      --peer-ip-address 169.254.0.2 \
      --peer-asn 65002 \
      --region us-central1
   ```
3. 在 `vertex-networking-vpc` 網路中，為
   `vertex-networking-vpc-tunnel1` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface vertex-networking-vpc-router1 \
      --interface-name if-tunnel1-to-onprem \
      --ip-address 169.254.1.1 \
      --mask-length 30 \
      --vpn-tunnel vertex-networking-vpc-tunnel1 \
      --region us-central1
   ```
4. 在 `vertex-networking-vpc` 網路中，為
   `bgp-onprem-tunnel1` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer vertex-networking-vpc-router1 \
      --peer-name bgp-onprem-tunnel1 \
      --interface if-tunnel1-to-onprem \
      --peer-ip-address 169.254.1.2 \
      --peer-asn 65002 \
      --region us-central1
   ```

### 為 `onprem-vpc` 建立 BGP 工作階段

1. 在 `onprem-vpc` 網路中，為
   `onprem-vpc-tunnel0` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface onprem-vpc-router1 \
      --interface-name if-tunnel0-to-vertex-networking-vpc \
      --ip-address 169.254.0.2 \
      --mask-length 30 \
      --vpn-tunnel onprem-vpc-tunnel0 \
      --region us-central1
   ```
2. 在 `onprem-vpc` 網路中，為
   `bgp-vertex-networking-vpc-tunnel0` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer onprem-vpc-router1 \
      --peer-name bgp-vertex-networking-vpc-tunnel0 \
      --interface if-tunnel0-to-vertex-networking-vpc \
      --peer-ip-address 169.254.0.1 \
      --peer-asn 65001 \
      --region us-central1
   ```
3. 在 `onprem-vpc` 網路中，為
   `onprem-vpc-tunnel1` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface onprem-vpc-router1  \
      --interface-name if-tunnel1-to-vertex-networking-vpc \
      --ip-address 169.254.1.2 \
      --mask-length 30 \
      --vpn-tunnel onprem-vpc-tunnel1 \
      --region us-central1
   ```
4. 在 `onprem-vpc` 網路中，為
   `bgp-vertex-networking-vpc-tunnel1` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer onprem-vpc-router1 \
      --peer-name bgp-vertex-networking-vpc-tunnel1 \
      --interface if-tunnel1-to-vertex-networking-vpc \
      --peer-ip-address 169.254.1.1 \
      --peer-asn 65001 \
      --region us-central1
   ```

### 驗證 BGP 工作階段的建立

1. 在 Google Cloud 控制台中，前往 **VPN** 頁面。

   [前往 VPN](https://console.cloud.google.com/hybrid/vpn/list)
2. 在 VPN 通道清單中，確認每個通道的
   **BGP 工作階段狀態**欄位中的值已從
   **設定 BGP 工作階段**變更為 **BGP 已建立**。您可能需要重新整理
   Google Cloud 控制台瀏覽器分頁，才能看到新的值。

## 建立 Private Service Connect (PSC) 端點

在本節中，您將為 Google API 建立 Private Service Connect (PSC) 端點，
`onprem-vpc` 網路中的 VM 執行個體將使用該端點，從您的 `onprem-vpc` 網路存取 GenAI API。

*Private Service Connect (PSC) 端點*是 `onprem-vpc` 網路中的內部 IP
位址，該網路中的用戶端可以直接存取。這個端點是透過部署轉送規則來建立，
該規則會將符合 PSC 端點 IP 位址的網路流量
導向一組 Google API，具體來說是
[all-apis](https://docs.cloud.google.com/vpc/docs/about-accessing-google-apis-endpoints.md.txt#supported-apis)
組合。

PSC 端點的 IP 位址（`192.168.0.1`）將在後續步驟中，由
`vertex-networking-vpc-router` Cloud Router 以自訂通告路由的方式
通告至 `onprem-vpc` 網路。

1. 保留全域內部 IP 位址以指派給端點：

   ```bash
   gcloud compute addresses create psc-googleapi-ip \
      --global \
      --purpose=PRIVATE_SERVICE_CONNECT \
      --addresses=192.168.0.1 \
      --network=vertex-networking-vpc
   ```
2. 建立端點，以及將端點連接至 Google API 和服務的轉送規則：

   ```bash
   gcloud compute forwarding-rules create pscvertex \
      --global \
      --network=vertex-networking-vpc\
      --address=psc-googleapi-ip \
      --target-google-apis-bundle=all-apis
   ```
3. 列出已設定的 PSC 端點，並確認 `pscvertex` 端點
   已建立：

   ```bash
   gcloud compute forwarding-rules list  \
      --filter target="(all-apis OR vpc-sc)" --global
   ```
4. 取得已設定 PSC 端點的詳細資料，並確認 IP
   位址為 `192.168.0.1`：

   ```bash
   gcloud compute forwarding-rules describe \
      pscvertex --global
   ```

## 為 `vertex-networking-vpc` 建立自訂路由通告

在本節中，您將為 `vertex-networking-vpc-router1`（`vertex-networking-vpc` 的 Cloud Router）
建立[自訂通告路由](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)，
向 `onprem-vpc` 網路通告 PSC 端點的 IP 位址。

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 頁面。

   [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
2. 在 Cloud Router 清單中，按一下 `vertex-networking-vpc-router1`。

3. 在**路由器詳細資料**頁面中，按一下
   **編輯**。

4. 在**通告路由**區段中，針對**路由**，選取
   **建立自訂路由**。

5. 勾選**通告 Cloud Router 可見的所有子網路**核取方塊，
   繼續通告 Cloud Router 可用的子網路。
   啟用此選項可模擬預設通告模式下 Cloud Router 的行為。

6. 按一下**新增自訂路由**。

7. 針對**來源**，選取**自訂 IP 範圍**。

8. 針對 **IP 位址範圍**，輸入下列 IP 位址：

       192.168.0.1

9. 針對**說明**，輸入下列文字：

       Custom route to advertise Private Service Connect endpoint IP address

10. 按一下**完成**，然後按一下**儲存**。

### 驗證 `onprem-vpc` 已得知通告的路由

1. 在 Google Cloud 控制台中，前往**路由**頁面。

   [前往路由](https://console.cloud.google.com/networking/routes/list)
2. 在**有效路由**分頁中，執行下列操作：

   1. 針對**網路**，選擇 `onprem-vpc`。
   2. 針對**區域**，選擇 `us-central1 (Iowa)`。
   3. 按一下**檢視**。
   4. 在路由清單中，確認有名稱開頭為
      `onprem-vpc-router1-bgp-vertex-networking-vpc-tunnel0` 和
      `onprem-vpc-router1-bgp-vfertex-networking-vpc-tunnel1` 的項目，且兩者的
      **目的地 IP 範圍**皆為 `192.168.0.1/32`。
      （`192.168.0.1` 是 PSC 端點的 IP 位址。）

      如果這些項目沒有立即出現，請等候幾分鐘，
      然後重新整理 Google Cloud 控制台瀏覽器分頁。

## 在地端網路中設定 VM 執行個體

在本節中，您將在
`onprem-vpc` VPC 網路中建立 Compute Engine VM 執行個體。這個 VM 執行個體
模擬連接至 PSC 端點並
存取 GenAI API 的地端用戶端。

### 建立使用者代管服務帳戶

在本教學課程中，您將遵循
Compute Engine 和 IAM
[最佳做法](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)，建立使用者代管服務帳戶。

1. 在 Cloud Shell 中，執行
   下列指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的
   專案 ID：

       projectid=PROJECT_ID
       gcloud config set project ${projectid}

2. 建立服務帳戶：

   ```bash
   gcloud iam service-accounts create user-managed-sa
   ```
3. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
      --member="serviceAccount:user-managed-sa@$projectid.iam.gserviceaccount.com" \
      --role="roles/aiplatform.user"
   ```

### 建立 `on-prem-client` VM 執行個體

在本步驟中，您將建立 VM 執行個體，該執行個體使用
Private Service Connect IP 位址（`192.168.0.1`）透過 HA VPN 存取 Google
API。

若要讓 Identity-Aware Proxy (IAP) 連接至您的
VM 執行個體，請建立防火牆規則，該規則：

- 適用於您想透過 IAP 存取的所有 VM 執行個體。（在本例中，只有 `on-prem-client`。）
- 允許來自 IP 範圍 `35.235.240.0/20` 的 TCP 流量通過通訊埠 22。此範圍包含 IAP 用於 [TCP 轉送](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding.md.txt#gcloud)的所有 IP 位址。

1. 建立 `on-prem-client` VM 執行個體。下列指令也會安裝
   `tcpdump` 和 `dnsutils` 套件，其中包含您稍後用來驗證 API 請求的 `tcpdump` 和
   `dig` 公用程式：

   ```bash
   gcloud compute instances create on-prem-client \
      --zone=us-central1-a \
      --image-family=debian-11 \
      --image-project=debian-cloud \
      --subnet=onprem-vpc-subnet1 \
      --scopes=https://www.googleapis.com/auth/cloud-platform \
      --no-address \
      --shielded-secure-boot \
      --service-account=user-managed-sa@$projectid.iam.gserviceaccount.com \
      --metadata startup-script="#! /bin/bash
         sudo apt-get update
         sudo apt-get install tcpdump dnsutils -y"
   ```
2. 建立名為 `ssh-iap-on-prem-vpc` 的 IAP 防火牆規則：

   ```bash
   gcloud compute firewall-rules create ssh-iap-on-prem-vpc \
      --network onprem-vpc \
      --allow tcp:22 \
      --source-ranges=35.235.240.0/20
   ```

## 驗證對 Agent Platform 的公開網際網路存取

在本節中，您將使用
Identity-Aware Proxy 登入 `on-prem-client` VM 執行個體，然後透過對公開的
Gemini Enterprise Agent Platform 網域（`us-central1-aiplatform.googleapis.com`）執行 `dig`
指令，驗證對 Agent Platform API（包括 GenAI）的公開
連線。

1. 在 Cloud Shell（分頁一）中，執行
   下列指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的
   專案 ID：

       projectid=PROJECT_ID
       gcloud config set project ${projectid}

2. 使用 IAP 登入 `on-prem-client` VM 執行個體
   ：

   ```bash
   gcloud compute ssh on-prem-client --project=$projectid --zone=us-central1-a --tunnel-through-iap
   ```
3. 執行 `dig` 指令：

   ```bash
   dig us-central1-aiplatform.googleapis.com
   ```

   您應該會看到類似下列的 `dig` 輸出，
   其中回應區段中的 IP 位址是公開 IP 位址：

   ```bash
   ; <<>> DiG 9.16.44-Debian <<>> us-central1.aiplatfom.googleapis.com
   ;; global options: +cmd
   ;; Got answer:
   ;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 42506
   ;; flags: qr rd ra; QUERY: 1, ANSWER: 16, AUTHORITY: 0, ADDITIONAL: 1

   ;; OPT PSEUDOSECTION:
   ; EDNS: version: 0, flags:; udp: 512
   ;; QUESTION SECTION:
   ;us-central1.aiplatfom.googleapis.com. IN A

   ;; ANSWER SECTION:
   us-central1.aiplatfom.googleapis.com. 300 IN A  173.194.192.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.250.152.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  172.217.219.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  209.85.146.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  209.85.147.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.250.125.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.250.136.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.250.148.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  209.85.200.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  209.85.234.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.251.171.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  108.177.112.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.250.128.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  142.251.6.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  172.217.212.95
   us-central1.aiplatfom.googleapis.com. 300 IN A  74.125.124.95

   ;; Query time: 8 msec
   ;; SERVER: 169.254.169.254#53(169.254.169.254)
   ;; WHEN: Wed Sep 27 04:10:16 UTC 2023
   ;; MSG SIZE  rcvd: 321
   ```

## 設定並驗證對 Agent Platform 的私人存取

在本節中，您將設定對 Agent Platform 的私人存取，
讓傳送至公開服務端點
（`us-central1-aiplatform.googleapis.com`）的請求改為重新導向至您的
PSC 端點。PSC 端點接著會將請求轉送至

### 將 `/etc/hosts` 檔案更新為指向 PSC 端點

在本步驟中，您會在 `/etc/hosts` 檔案中新增一行，讓傳送至
公開服務端點（`us-central1-aiplatform.googleapis.com`）的請求
重新導向至 PSC 端點（`192.168.0.1`）。

1. 在 `on-prem-client` VM 執行個體（分頁一）中，使用文字編輯器，例如
   [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf)
   或
   [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)
   開啟 `/etc/hosts` 檔案：

   ```bash
   sudo vim /etc/hosts
   ```
2. 在檔案中新增下列行：

       192.168.0.1 us-central1-aiplatform.googleapis.com

   這一行會將 PSC 端點的 IP 位址（`192.168.0.1`）
   指派給 Gemini Enterprise Agent Platform Google API 的
   完整網域名稱（`us-central1-aiplatform.googleapis.com`）。

   編輯後的檔案應如下所示：

       127.0.0.1       localhost
       ::1             localhost ip6-localhost ip6-loopback
       ff02::1         ip6-allnodes
       ff02::2         ip6-allrouters

       192.168.0.1 us-central1-aiplatform.googleapis.com  # Added by you
       172.16.10.6 on-prem-client.us-central1-a.c.vertex-genai-400103.internal on-prem-client  # Added by Google
       169.254.169.254 metadata.google.internal  # Added by Google

3. 儲存檔案的方式如下：

   - 如果您使用 `vim`，請按 `Esc` 鍵，然後輸入 `:wq` 以儲存檔案並結束。
   - 如果您使用 `nano`，請輸入 `Control+O` 並按 `Enter` 以儲存檔案，然後輸入 `Control+X` 以結束。
4. 如下所示 Ping Gemini Enterprise Agent Platform
   端點：

   ```bash
   ping us-central1-aiplatform.googleapis.com
   ```

   `ping` 指令應傳回下列輸出。`192.168.0.1` 是
   PSC 端點 IP 位址：

   ```bash
   PING us-central1-aiplatform.googleapis.com (192.168.0.1) 56(84) bytes of data.
   ```
5. 輸入`Control+C` 以結束 `ping`。

6. 執行下列 `tcpdump` 指令，
   以驗證傳送線上預測請求至端點時的 DNS 解析和 IP 資料路徑：

   ```bash
    sudo tcpdump -i any port 53 -n or host 192.168.0.1
   ```

### 建立私人請求

在本步驟中，您將建立名為 `request.json` 的文字檔案，其中包含
傳送至 GenAI REST API 的範例 `curl` 請求的承載。
如需範例請求的詳細資訊，請參閱
[範例請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#sample_request)。

1. 讓 `tcpdump` 指令繼續在分頁一中執行，在 Cloud Shell 中按一下
   **開啟新分頁**，
   開啟新的 Cloud Shell 工作階段（分頁二）。

2. 在新的 Cloud Shell 工作階段（分頁二）中，執行下列指令，
   並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
3. 使用 IAP 登入 `on-prem-client` VM 執行個體
   ：

   ```bash
   gcloud compute ssh on-prem-client --project=$projectid --zone=us-central1-a --tunnel-through-iap
   ```
4. 執行下列指令，
   並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
5. 使用 `vim` 或 `nano` 等文字編輯器建立名為 `request.json` 的新
   檔案，其中包含下列文字：

   ```json
   {
      "contents": [{
         "role": "user",
         "parts": [{
            "text": "Give me ten interview questions for the role of program manager."
         }]
      }]
   }
   ```
6. 執行下列指令，將請求傳送至 PSC 端點，端點會將請求
   轉送至 GenAI API。當端點收到
   回應時，會將回應轉送回 `on-prem-client` VM：

   ```bash
   curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @request.json \
      "https://us-central1-aiplatform.googleapis.com/v1/projects/$projectid/locations/us-central1/publishers/google/models/gemini-2.0-flash-lite:generateContent"
   ```

   您應該會看到類似下列範例的回應：

   ```json
   {
      "predictions": [
         {
         "content": " 1. **What is your experience in managing programs?**\n2. **What are your strengths and weaknesses as a program manager?**\n3. **What is your approach to managing a program?**\n4. **How do you handle risks and challenges in a program?**\n5. **How do you communicate with stakeholders in a program?**\n6. **How do you measure the success of a program?**\n7. **What is your experience in working with cross-functional teams?**\n8. **What is your experience in managing budgets and resources?**\n9. **What is your experience in managing change in a program?**\n10. **What are your career goals as a program manager?**",
         "citationMetadata": {
            "citations": []
         },
         "safetyAttributes": {
            "categories": [
            "Finance",
            "Health"
            ],
            "blocked": false,
            "scores": [
               0.6,
               0.1
            ]
         }
         }
      ],
      "metadata": {
         "tokenMetadata": {
            "outputTokenCount": {
               "totalBillableCharacters": 505,
               "totalTokens": 153
            },
            "inputTokenCount": {
               "totalBillableCharacters": 54,
               "totalTokens": 12
            }
         }
      }
   }
   ```
7. 在分頁一中，確認 PSC
   端點 IP 位址（`192.168.0.1`）已用於從 `on-prem-client` VM 執行個體
   （子網路 `172.16.10.0/28`）存取
   Agent Platform API。

   從分頁一 Cloud Shell 中的 `tcpdump` 終端機，
   您可以看到不需要對 `us-central1-aiplatform.googleapis.com`
   進行 DNS 查詢，因為您新增至 `/etc/hosts` 檔案的那一行優先適用，且 PSC 端點的 IP 位址（`192.168.0.1`）
   已用於資料路徑。

   您應該會看到類似下列的 `tcpdump` 輸出：

   ```bash
   23:48:49.938797 ens4  Out IP 172.16.10.9.38578 > 192.168.0.1.443: Flags [P.], seq 2054:2093, ack 6264, win 501, options [nop,nop,TS val 2943864305 ecr 2340789954], length 39
   23:48:49.938947 ens4  Out IP 172.16.10.9.38578 > 192.168.0.1.443: Flags [P.], seq 2093:2117, ack 6264, win 501, options [nop,nop,TS val 2943864305 ecr 2340789954], length 24
   23:48:49.939839 ens4  Out IP 172.16.10.9.38578 > 192.168.0.1.443: Flags [F.], seq 2117, ack 6264, win 501, options [nop,nop,TS val 2943864306 ecr 2340789954], length 0
   23:48:49.940292 ens4  In  IP 192.168.0.1.443 > 172.16.10.9.38578: Flags [.], ack 2117, win 272, options [nop,nop,TS val 2340789958 ecr 2943864305], length 0
   23:48:49.940437 ens4  In  IP 192.168.0.1.443 > 172.16.10.9.38578: Flags [F.], seq 6264, ack 2117, win 272, options [nop,nop,TS val 2340789958 ecr 2943864305], length 0
   23:48:49.940442 ens4  Out IP 172.16.10.9.38578 > 192.168.0.1.443: Flags [.], ack 6265, win 501, options [nop,nop,TS val 2943864307 ecr 2340789958], length 0
   23:48:49.941193 ens4  In  IP 192.168.0.1.443 > 172.16.10.9.38578: Flags [.], ack 2118, win 272, options [nop,nop,TS val 2340789959 ecr 2943864306], length 0
   ```

## 清理

為避免因本教學課程使用的資源而向您的 Google Cloud 帳戶收費，請[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
（其中包含這些資源），或保留專案並刪除個別
資源。

您可以執行下列指令，在 Cloud Shell 中刪除專案中的個別資源：

```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
```

```bash
   gcloud compute firewall-rules delete ssh-iap-on-prem-vpc --quiet
```

```bash
   gcloud compute instances delete on-prem-client --zone=us-central1-a --quiet
```

```bash
   gcloud iam service-accounts delete user-managed-sa@$projectid.iam.gserviceaccount.com --quiet
```

```bash
   gcloud compute forwarding-rules delete pscvertex --global --quiet
```

```bash
   gcloud compute addresses delete psc-googleapi-ip --global --quiet
```

```bash
   gcloud compute vpn-tunnels delete vertex-networking-vpc-tunnel0 vertex-networking-vpc-tunnel1 onprem-vpc-tunnel0 onprem-vpc-tunnel1 --region=us-central1 --quiet
```

```bash
   gcloud compute routers nats delete us-central-cloudnat-onprem --router=onprem-vpc-router1 --region=us-central1 --quiet
```

```bash
   gcloud compute routers delete vertex-networking-vpc-router1 onprem-vpc-router1 --region=us-central1 --quiet
```

```bash
   gcloud compute vpn-gateways delete vertex-networking-vpn-gw1 onprem-vpn-gw1 --region=us-central1 --quiet
```

```bash
   gcloud compute networks subnets delete onprem-vpc-subnet1 --region=us-central1 --quiet
```

```bash
   gcloud compute networks delete onprem-vpc --quiet
```

```bash
   gcloud compute networks delete vertex-networking-vpc --quiet
```

## 後續步驟

- 瞭解[用於存取 Agent Platform 端點和服務的企業網路選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt)
- 瞭解如何[透過端點存取已發佈的服務](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt)。
- 瞭解 [Private Service Connect 的運作方式](https://docs.cloud.google.com/vpc/docs/private-service-connect-architecture.md.txt)以及它為何能提供顯著的效能優勢。
- 進一步瞭解[透過端點存取 Google API](https://docs.cloud.google.com/vpc/docs/about-accessing-google-apis-endpoints.md.txt)。
- 瞭解如何以及為何在大規模和[正式環境](https://codelabs.developers.google.com/codelabs/vertex-psc-googleapis#17)中使用 [DNS 轉送區域](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt#forwarding_zones)，而非更新 `/etc/hosts` 檔案。
- 進一步瞭解[自訂通告路由](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/advertised-routes.md.txt#overview-am)。
