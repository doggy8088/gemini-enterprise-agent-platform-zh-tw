---
title: "使用 Private Service Connect 從地端存取 Vector Search 索引"
original_title: "Vertex PSC Vector Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-vector-search"
lastmod: "2026-11-20T00:24:58+00:00"
---

地端主機可以透過公開網際網路，或透過使用 Private Service Connect
搭配 Cloud VPN 或 Cloud Interconnect 的混合式網路架構，
以私人方式連接 Vector Search 索引端點。兩種選項都提供 SSL/TLS
加密。但私人選項的效能好得多，
因此建議用於關鍵應用程式。

在本教學課程中，您將使用高可用性 VPN (HA VPN)
以私人方式存取 Vector Search 索引端點，
在兩個 Virtual Private Cloud (VPC) 網路之間進行，這兩個網路可作為多雲和地端私人連線的基礎。

本教學課程的對象是熟悉 Gemini Enterprise Agent Platform、
Virtual Private Cloud、Google Cloud 控制台和
[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 的企業網路管理員、資料
科學家和研究人員。熟悉
[Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)
會有幫助，但不是必要條件。

> [!NOTE]
> **注意：**您建立的 Vector Search 索引端點是公開端點。在正式環境中，您應[使用 VPC Service Controls 建立安全的周邊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以允許或拒絕透過公開網際網路存取 Vector Search 索引端點上的 Gemini Enterprise Agent Platform 和其他 Google API。本教學課程不涵蓋搭配 Gemini Enterprise Agent Platform 使用 VPC Service Controls 的做法。

![使用 Private Service Connect 從地端存取 Vector Search 索引的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-psc-vector-search.png)

## 目標

- 建立兩個 VPC 網路，如上圖所示：
  - 其中一個（`onprem-vpc`）代表地端網路。
  - 另一個（`vertex-networking-vpc`）用於 Vector Search 索引端點。
- 部署 HA VPN 閘道、Cloud VPN 通道和 Cloud Router，以連接 `vertex-networking-vpc` 和 `onprem-vpc`。
- 建立並部署 Vector Search 索引。
- 建立 Private Service Connect 轉送規則，將查詢轉送至 Vector Search 索引端點。
- 在 `vertex-networking-vpc` 中設定 Cloud Router 自訂通告路由，向 `onprem-vpc` 宣告索引端點的路由。
- 在 `onprem-vpc` 中建立 Compute Engine VM 執行個體，代表透過 HA VPN 向 Vector Search 索引端點傳送請求的用戶端應用程式。

## 費用


在本文件中，您會使用下列 Google Cloud 的計費元件：


- [Cloud NAT](https://docs.cloud.google.com/nat/pricing)
- [Cloud Storage](https://docs.cloud.google.com/storage/pricing)
- [Cloud VPN](https://docs.cloud.google.com/network-connectivity/pricing#vpn-pricing)
- [Compute Engine](https://cloud.google.com/compute/all-pricing)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)
- [Virtual Private Cloud](https://docs.cloud.google.com/vpc/pricing)


若要根據預計用量產生費用估算，
請使用[定價計算機](https://docs.cloud.google.com/products/calculator)。
新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)資格。

<br />

完成本文件所述的工作後，您可以刪除所建立的資源，
以避免持續計費。如需更多資訊，請參閱
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-vector-search.md.txt#clean-up)。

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

4. 開啟 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor.md.txt) 以執行本教學課程中列出的指令。Cloud Shell 是 Google Cloud 的互動式殼層環境，可讓您從網頁瀏覽器管理專案和資源。
5. 在 Cloud Shell 中，將目前的專案設為您的 Google Cloud 專案 ID，並將相同的專案 ID 儲存到 `projectid` 殼層變數中：

   ```
     projectid="PROJECT_ID"
     gcloud config set project ${projectid}
   ```
   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。如有需要，您可以在 Google Cloud 控制台中找到專案 ID。如需更多資訊，請參閱[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。
6. 如果您不是專案擁有者，請要求專案擁有者授予您 [Project IAM Admin (roles/resourcemanager.projectIamAdmin)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj.md.txt#resourcemanager.projectIamAdmin) 角色。您必須擁有此角色，才能在下一個步驟中授予 IAM 角色。
7.
   將角色授予您的使用者帳戶。請針對下列每一個
   IAM 角色各執行一次下列指令：
   `
   roles/aiplatform.user,
   roles/compute.instanceAdmin.v1,
   roles/compute.networkAdmin,
   roles/compute.securityAdmin,
   roles/dns.admin,
   roles/iam.serviceAccountAdmin,
   roles/iam.serviceAccountUser,
   roles/iap.admin,
   roles/iap.tunnelResourceAccessor,
   roles/notebooks.admin,
   roles/servicemanagement.quotaAdmin,
   roles/servicedirectory.editor,
   roles/storage.admin,
   roles/aiplatform.admin,
   roles/aiplatform.user,
   roles/resourcemanager.projectIamAdmin

   `

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替換下列項目：
   - `PROJECT_ID`：您的專案 ID。
   - `USER_IDENTIFIER`：您的使用者帳戶的識別碼。例如，`myemail@example.com`。
   - `ROLE`：您授予使用者帳戶的 IAM 角色。
8.


   啟用 DNS、IAM、Compute Engine、Notebooks 和 Agent Platform API（若尚未啟用）：


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
   建立了該專案，透過 Owner 角色（`roles/owner`）您可能已經擁有這項權限。否則，您可以透過
   Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable dns.googleapis.com iam.googleapis.com compute.googleapis.com notebooks.googleapis.com aiplatform.googleapis.com
   ```

## 建立 VPC 網路

在本節中，您將建立兩個 VPC 網路：一個用於建立
Vector Search 索引並將其部署至端點，另一個用於
私人存取該端點。

### 建立 Vector Search 索引端點的 VPC 網路（`vertex-networking-vpc`）

1. 建立索引端點的 VPC 網路：

   ```bash
   gcloud compute networks create vertex-networking-vpc --project=$projectid --subnet-mode custom
   ```
2. 建立名為 `workbench-subnet` 的子網路，主要 IPv4 範圍為
   `172.16.20.0/28`：

   ```bash
   gcloud compute networks subnets create workbench-subnet \
     --project=$projectid --range=172.16.20.0/28 \
     --network=vertex-networking-vpc \
     --region=us-central1 \
     --enable-private-ip-google-access
   ```
3. 建立名為 `psc-forwarding-rule-subnet` 的子網路，主要 IPv4 範圍為
   `172.16.30.0/28`：

   ```bash
   gcloud compute networks subnets create psc-forwarding-rule-subnet \
     --project=$projectid \
     --range=172.16.30.0/28 \
     --network=vertex-networking-vpc \
     --region=us-central1 \
     --enable-private-ip-google-access
   ```

### 建立私人存取端點的 VPC 網路（`onprem-vpc`）

1. 建立用於模擬地端網路的 VPC 網路
   （`onprem-vpc`）：

   ```bash
   gcloud compute networks create onprem-vpc \
     --subnet-mode custom
   ```
2. 在 `onprem-vpc` 網路中，建立名為 `onprem-vpc-subnet1` 的子網路，
   主要 IPv4 範圍為 `172.16.10.0/29`：

   ```bash
   gcloud compute networks subnets create onprem-vpc-subnet1 \
     --network onprem-vpc \
     --range 172.16.10.0/29 \
     --region us-central1
   ```

### 確認 VPC 網路設定正確

1. 在 Google Cloud 控制台中，前往
   **VPC 網路**頁面中的**目前專案中的網路**分頁。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list?pageTab=CURRENT_PROJECT_NETWORKS)
2. 在 VPC 網路清單中，確認兩個
   網路已建立：`vertex-networking-vpc` 和 `onprem-vpc`。

3. 按一下**目前專案中的子網路**分頁。

4. 在 VPC 子網路清單中，確認
   `workbench-subnet`、`psc-forwarding-rule-subnet` 和 `onprem-vpc-subnet1`
   子網路已建立。

### 建立 `on-prem-client` VM 執行個體

在本節中，您將建立 VM 執行個體，代表透過
HA VPN 向 Vector Search 索引端點傳送請求的用戶端應用程式。

1. 在 Cloud Shell 中，建立 `on-prem-client` VM 執行個體：

   ```bash
   gcloud compute instances create on-prem-client \
     --zone=us-central1-a \
     --image-family=debian-11 \
     --image-project=debian-cloud \
     --subnet=onprem-vpc-subnet1 \
     --scopes=https://www.googleapis.com/auth/cloud-platform \
     --no-address \
     --shielded-secure-boot \
     --metadata startup-script="#! /bin/bash
       sudo apt-get update
       sudo apt-get install tcpdump dnsutils -y"

   ```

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
4. 確認兩個
   閘道（`vertex-networking-vpn-gw1` 和 `onprem-vpn-gw1`）已建立，
   且每個閘道都有兩個介面 IP 位址。

### 建立 Cloud Router 和 Cloud NAT 閘道

在兩個 VPC 網路中，您各建立兩個
Cloud Router：一個通用路由器和一個區域路由器。在每個區域
Cloud Router 中，您會建立一個 Cloud NAT 閘道。
Cloud NAT 閘道可為沒有外部 IP 位址的 Compute Engine
虛擬機器 (VM) 執行個體提供對外連線。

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
3. 為
   `vertex-networking-vpc` VPC 網路建立區域 Cloud Router：

   ```bash
   gcloud compute routers create cloud-router-us-central1-vertex-nat \
     --network vertex-networking-vpc \
     --region us-central1
   ```
4. 在區域 Cloud Router 上設定 Cloud NAT 閘道：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1 \
     --router=cloud-router-us-central1-vertex-nat \
     --auto-allocate-nat-external-ips \
     --nat-all-subnet-ip-ranges \
     --region us-central1
   ```
5. 為 `onprem-vpc` VPC
   網路建立區域 Cloud Router：

   ```bash
   gcloud compute routers create cloud-router-us-central1-onprem-nat \
     --network onprem-vpc \
     --region us-central1
   ```
6. 在區域 Cloud Router 上設定 Cloud NAT 閘道：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1-on-prem \
     --router=cloud-router-us-central1-onprem-nat \
     --auto-allocate-nat-external-ips \
     --nat-all-subnet-ip-ranges \
     --region us-central1
   ```
7. 在 Google Cloud 控制台中，前往 **Cloud Router** 頁面。

   [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
8. 在 **Cloud Router** 清單中，確認下列路由器已建立：

   - `cloud-router-us-central1-onprem-nat`
   - `cloud-router-us-central1-vertex-nat`
   - `onprem-vpc-router1`
   - `vertex-networking-vpc-router1`

   您可能需要重新整理 Google Cloud 控制台瀏覽器分頁，才能看到新的值。
9. 在 Cloud Router 清單中，按一下 `cloud-router-us-central1-vertex-nat`。

10. 在**路由器詳細資料**頁面中，確認 `cloud-nat-us-central1`
    Cloud NAT 閘道已建立。

11. 按一下返回箭頭，
    返回**Cloud Router** 頁面。

12. 在路由器清單中，按一下 `cloud-router-us-central1-onprem-nat`。

13. 在**路由器詳細資料**頁面中，確認
    `cloud-nat-us-central1-on-prem` Cloud NAT 閘道已建立。

### 建立 VPN 通道

1. 在 Cloud Shell 中，於 `vertex-networking-vpc` 網路中，建立名為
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
6. 在 VPN 通道清單中，確認四個 VPN 通道已建立。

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
   gcloud compute routers add-interface   onprem-vpc-router1  \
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

### 驗證 `vertex-networking-vpc` 得知的路由

1. 在 Google Cloud 控制台中，前往 **VPC 網路**頁面。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list)
2. 在 VPC 網路清單中，按一下 `vertex-networking-vpc`。

3. 按一下**路由**分頁。

4. 在**區域**清單中選取 **us-central1 (Iowa)**，然後按一下**檢視**。

5. 在**目的地 IP 範圍**欄位中，確認 `onprem-vpc-subnet1`
   子網路的 IP 範圍（`172.16.10.0/29`）出現兩次。

### 驗證 `on-prem-vpc` 得知的路由

1. 按一下返回箭頭，
   返回 **VPC 網路**頁面。

2. 在 VPC 網路清單中，按一下 `on-prem-vpc`。

3. 按一下**路由**分頁。

4. 在**區域**清單中選取 **us-central1 (Iowa)**，然後按一下**檢視**。

5. 在**目的地 IP 範圍**欄位中，確認 `workbench-subnet`
   子網路的 IP 範圍（`172.16.20.0/28`）和 `psc-forwarding-rule-subnet`
   子網路的 IP 範圍（`172.16.30.0/28`）各出現兩次。

## 建立 Agent Platform Workbench 執行個體

在本節中，您將建立使用者代管服務帳戶，然後建立
使用該服務帳戶存取 Google Cloud 服務和 API 的 Agent Platform Workbench 執行個體。

### 建立服務帳戶

在本教學課程中，您將遵循
Compute Engine 和 IAM
[最佳做法](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)，建立使用者代管服務帳戶。

1. 在 Cloud Shell 中，建立名為
   `workbench-sa` 的服務帳戶：

   ```bash
   gcloud iam service-accounts create workbench-sa \
      --display-name="workbench-sa"
   ```
2. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/aiplatform.user"
   ```
3. 將
   [Storage Admin (`roles/storage.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/storage.admin"
   ```
4. 將
   [Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageAdmin)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/serviceusage.serviceUsageAdmin"
   ```

### 建立 Agent Platform Workbench 執行個體

建立 Agent Platform Workbench 執行個體，
並指定 `workbench-sa` 服務帳戶：

```bash
gcloud workbench instances create workbench-tutorial \
  --vm-image-project=deeplearning-platform-release \
  --vm-image-family=common-cpu-notebooks \
  --machine-type=n1-standard-4 \
  --location=us-central1-a \
  --subnet-region=us-central1 \
  --shielded-secure-boot=SHIELDED_SECURE_BOOT \
  --subnet=workbench-subnet \
  --disable-public-ip \
  --service-account-email=workbench-sa@$projectid.iam.gserviceaccount.com
```

## 建立並部署 Vector Search 索引

### 準備環境

1. 在 Google Cloud 控制台中，前往 **Agent Platform Workbench** 頁面中的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在 Agent Platform Workbench 執行個體名稱
   （`workbench-tutorial`）旁，按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體會開啟 JupyterLab。
3. 選取**檔案 \> 新增 \> 筆記本**。

4. 從**選取核心**選單中，選取 **Python 3 (Local)**，然後按一下
   **選取**。

5. 新筆記本開啟時，會有一個預設程式碼儲存格，
   您可以在其中輸入程式碼。它看起來像 `[ ]:`，後面接著一個文字欄位。
   文字欄位就是您貼上程式碼的地方。

   若要安裝 Agent Platform SDK for Python，請將下列程式碼貼入儲存格，
   然後按一下**執行
   選取的儲存格並前進**：

   ```bash
   !pip install --upgrade --user google-cloud-aiplatform google-cloud-storage
   ```
6. 在本步驟和後續每個步驟中，視需要按一下
   **在下方插入儲存格**新增程式碼儲存格，
   將程式碼貼入儲存格，然後按一下
   **執行選取的儲存格並前進**。

   若要在此 Jupyter 執行階段中使用新安裝的套件，您需要
   重新啟動執行階段：

   ```python
   # Restart kernel after installs so that your environment can access the new packages
   import IPython

   app = IPython.Application.instance()
   app.kernel.do_shutdown(True)
   ```
7. 設定下列環境變數，並將 <var translate="no">PROJECT_ID</var>
   替換為您的專案 ID。

   ```python
   # set project ID and location
   PROJECT_ID = "PROJECT_ID"
   LOCATION = "us-central1"

   # generate a unique id for this session
   from datetime import datetime
   UID = datetime.now().strftime("%m%d%H%M")
   ```

### 啟用 API

在您的 JupyterLab 筆記本中，執行下列指令，為
Compute Engine、Gemini Enterprise Agent Platform 和 Cloud Storage 啟用 API：

```python
! gcloud services enable compute.googleapis.com aiplatform.googleapis.com storage.googleapis.com \
  --project {PROJECT_ID}
```

### 在 Cloud Storage 值區中準備範例資料

在本教學課程中，我們使用與
[Vector Search 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt)相同的
[TheLook 資料集](https://console.cloud.google.com/marketplace/product/bigquery-public-data/thelook-ecommerce)。
如需這個資料集的詳細資訊，請參閱快速入門說明文件頁面。

在本節中，您將建立 Cloud Storage 值區，並將資料集的
嵌入檔案放入其中。在後續步驟中，您會使用這個檔案建立索引。

1. 在您的 JupyterLab 筆記本中，建立 Cloud Storage 值區：

   ```python
   BUCKET_URI = f"gs://{PROJECT_ID}-vs-quickstart-{UID}"
   ! gcloud storage buckets create $BUCKET_URI --location=$LOCATION --project=$PROJECT_ID
   ```
2. 將範例檔案複製到您的 Cloud Storage 值區。

   ```python
   ! gcloud storage cp "gs://github-repo/data/vs-quickstart/product-embs.json" $BUCKET_URI
   ```
3. 若要使用 Vector Search 執行查詢，您還需要將
   嵌入檔案複製到本機目錄：

   ```python
   ! gcloud storage cp "gs://github-repo/data/vs-quickstart/product-embs.json" . # for query tests
   ```

### 建立 Vector Search 索引

1. 在您的 JupyterLab 筆記本中，將嵌入載入 Vector Search：

   ```python
   # init the aiplatform package
   from google.cloud import aiplatform
   aiplatform.init(project=PROJECT_ID, location=LOCATION)
   ```
2. 使用 `create_tree_ah_index` 函式建立
   [MatchingEngineIndex](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt)
   （Matching Engine 是 Vector Search 的舊稱）：

   ```python
   # create Index
   my_index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
     display_name = f"vs-quickstart-index-{UID}",
     contents_delta_uri = BUCKET_URI,
     dimensions = 768,
     approximate_neighbors_count = 10,
   )
   ```

   `MatchingEngineIndex.create_tree_ah_index()` 方法會建立索引。
   在本教學課程中，這項工作大約需要 5 到 10 分鐘。
3. 在 Google Cloud 控制台中，前往
   **Vector Search** 頁面中的**索引**分頁。

   [前往索引](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
4. 確認有名稱開頭為
   `"vs-quickstart-index-"` 且包含正確時間戳記的索引。

5. 記下索引 ID。稍後部署索引時會需要這個 ID。

### 建立索引端點

1. 在 Cloud Shell 中，執行
   下列指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的
   專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   SERVICE_PROJECT=${projectid}
   REGION=us-central1
   VERTEX_ENDPOINT=$REGION-aiplatform.googleapis.com
   DISPLAY_NAME=vector-search
   ```
2. 建立索引端點：

   ```bash
   curl -H "Content-Type: application/json" \
     -H "Authorization: Bearer `gcloud auth print-access-token`" \
     https://$VERTEX_ENDPOINT/v1/projects/$SERVICE_PROJECT/locations/$REGION/indexEndpoints \
     -d '{displayName: "'$DISPLAY_NAME'", privateServiceConnectConfig: { enablePrivateServiceConnect: true, projectAllowlist: ["'$SERVICE_PROJECT'"] }}'
   ```
3. 確認索引端點已建立：

   ```bash
   gcloud ai index-endpoints list --region=us-central1
   ```

   輸出類似下列範例，其中索引
   端點 ID 為 `8151506529447575552`：

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       ---
       createTime: '2023-10-10T23:55:20.526145Z'
       displayName: vector-search
       encryptionSpec: {}
       etag: AMEw9yN2qytNiwT73uwYpz_7N_b2-O8D1AuNoDb5QjFmkU4ye5Gzk2oQlMZBR1XeoQ11
       name: projects/725264228516/locations/us-central1/indexEndpoints/8151506529447575552
       privateServiceConnectConfig:
         enablePrivateServiceConnect: true
         projectAllowlist:
         - vertex-genai-400103
         - vertex-genai-400103
       updateTime: '2023-10-10T23:55:21.951394Z'

4. 記下您的索引端點 ID。稍後部署
   索引時會需要這個 ID。

## 將索引部署至端點

在 Cloud Shell 中，執行下列指令，將索引
部署至端點：

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID \
  --deployed-index-id=vector_one \
  --display-name=vector-search \
  --index=INDEX \
  --project=$projectid \
  --region=us-central1
```

替換下列值：

- <var translate="no">INDEX_ENDPOINT_ID</var>：您建立的 Private Service Connect 索引端點的索引端點 ID
- <var translate="no">INDEX</var>：您要部署的索引 ID

輸出類似下列範例，其中
索引端點 ID 為 `8151506529447575552`：

    Using endpoint [https://us-central1-aiplatform.googleapis.com/]
    The deploy index operation [projects/725264228516/locations/us-central1/indexEndpoints/8151506529447575552/operations/6271807495283408896] was submitted successfully.

部署作業大約需要 10 到 15 分鐘。部署
索引時，系統會產生服務附件。

### 確認索引已部署至索引端點

1. 在 Google Cloud 控制台中，前往
   **Vector Search** 頁面中的**索引端點**分頁。

   [前往索引端點](https://console.cloud.google.com/agent-platform/matching-engine/index-endpoints)
2. 確認 `vector-search` 索引端點有一個同樣名為 `vector-search` 的已部署索引。

   如果索引端點名稱旁出現旋轉的藍色圓圈，
   表示索引仍在部署中。

### 取得索引端點的服務附件 URI

索引完全部署完成後，您可以取得服務附件 URI。

在 Cloud Shell 中，執行下列指令以取得服務
附件 URI：

```bash
gcloud ai index-endpoints list --region=us-central1 | grep -i  serviceAttachment:
```

在下列範例輸出中，服務附件 URI 為
`projects/je84d1de50cd8bddb-tp/regions/us-central1/serviceAttachments/sa-gkedpm-527af280e65971fd786aaf6163e798`。

    Using endpoint [https://us-central1-aiplatform.googleapis.com/]
     serviceAttachment: projects/je84d1de50cd8bddb-tp/regions/us-central1/serviceAttachments/sa-gkedpm-527af280e65971fd786aaf6163e798

請記下開頭為 `projects` 的 `serviceAttachment` URI，例如 `projects/je84d1de50cd8bddb-tp/regions/us-central1/serviceAttachments/sa-gkedpm-527af280e65971fd786aaf6163e798`。
在下一個步驟中，建立轉送規則時會需要它。

## 建立轉送規則

1. 在 Cloud Shell 中，保留 IP 位址，供轉送規則
   用於查詢 Vector Search 索引：

   ```bash
   gcloud compute addresses create vector-search-forwarding-rule \
     --region=us-central1 \
     --subnet=psc-forwarding-rule-subnet
   ```
2. 找出保留的 IP 位址：

   ```bash
   gcloud compute addresses list --filter="name=vector-search-forwarding-rule"
   ```
3. 建立轉送規則，將端點連接至服務附件，
   並將 <var translate="no">SERVICE_ATTACHMENT_URI</var> 替換為您的
   `serviceAttachment` URI。

   ```bash
   gcloud compute forwarding-rules create vector-search-forwarding-rule \
     --region=us-central1 \
     --network=vertex-networking-vpc \
     --address=vector-search-forwarding-rule \
     --target-service-attachment=SERVICE_ATTACHMENT_URI
   ```

   以下是此指令的使用範例：

   ```bash
   gcloud compute forwarding-rules create vector-search-forwarding-rule \
     --region=us-central1 \
     --network=vertex-networking-vpc \
     --address=vector-search-forwarding-rule \
     --target-service-attachment=projects/je84d1de50cd8bddb-tp/regions/us-central1/serviceAttachments/sa-gkedpm-527af280e65971fd786aaf6163e798
   ```
4. 在 Google Cloud 控制台中，前往
   **Private Service Connect** 頁面中的**已連接的端點**分頁。

   [前往已連接的端點](https://console.cloud.google.com/net-services/psc/list/consumers?pageTab=CURRENT_PROJECT_NETWORKS)
5. 確認 `vector-search-forwarding-rule` 的狀態為 `Accepted`。

6. 記下 Private Service Connect
   轉送規則的 IP 位址。稍後您會使用這個端點與已部署的 Vector Search 索引建立
   通訊。

## 查詢已部署的索引

現在您已建立連接至 Vector Search 索引端點的 Private Service Connect 轉送
規則，可以從
`on-prem-client` VM 執行個體傳送查詢至轉送規則，查詢已部署的索引。

若要讓 Identity-Aware Proxy (IAP) 連接至您的
VM 執行個體，請建立防火牆規則，該規則：

- 適用於您想透過 IAP 存取的所有 VM 執行個體。
- 允許來自 IP 範圍 `35.235.240.0/20` 的 TCP 流量通過通訊埠 22。此範圍包含 IAP 用於 [TCP 轉送](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding.md.txt#gcloud)的所有 IP 位址。

建立防火牆後，請安裝 gRPC 用戶端。稍後
您會使用 gRPC 用戶端從
`on-prem-client` VM 執行個體傳送查詢。

### 建立防火牆規則並安裝 gRPC

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 建立名為 `ssh-iap-vpc` 的 IAP 防火牆規則：

   ```bash
   gcloud compute firewall-rules create ssh-iap-vpc \
     --network onprem-vpc \
     --allow tcp:22 \
     --source-ranges=35.235.240.0/20
   ```
3. 登入 `on-prem-client` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-client \
     --project=$projectid \
     --zone=us-central1-a \
     --tunnel-through-iap
   ```
4. 在 `on-prem-client` VM 執行個體中，安裝
   [`gRPC`](https://docs.cloud.google.com/endpoints/docs/grpc/about-grpc.md.txt) 用戶端：

   ```bash
   sudo apt-get install git -y
   git clone https://github.com/grpc/grpc.git
   sudo apt-get install build-essential autoconf libtool pkg-config -y
   sudo apt-get install cmake -y
   cd grpc/
   git submodule update --init
   mkdir -p cmake/build
   cd cmake/build
   cmake -DgRPC_BUILD_TESTS=ON ../..
   make grpc_cli
   ```

   安裝大約需要 30 分鐘。

### 取得現有索引項目的 ID

1. 在 Google Cloud 控制台中，前往 **Agent Platform Workbench** 頁面中的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在 Agent Platform Workbench 執行個體名稱旁，
   按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體會開啟 JupyterLab。
3. 選取**檔案 \> 新增 \> 終端機**。

4. 在 JupyterLab 終端機（不是 Cloud Shell）中，查看索引中的
   最後一筆項目：

   ```bash
   tail -1 product-embs.json
   ```
5. 尋找項目中的第一個鍵值對，其中包含
   項目的 ID 編號，如下列範例所示：

       "id":"27452"

   請記下這個 ID 編號。下一節執行查詢時會需要它。

### 執行 Vector Search 查詢

在 `on-prem-client` VM 執行個體中，查詢已部署的索引：

```bash
./grpc_cli call  FORWARDING_RULE_IP:10000  google.cloud.aiplatform.container.v1.MatchService.Match "deployed_index_id:'"vector_one"',embedding_id: '"ITEM_ID"'"
```

替換下列值：

- <var translate="no">FORWARDING_RULE_IP</var>：您在上一節建立的 Private Service Connect 轉送規則的 IP 位址
- <var translate="no">ITEM_ID</var>：您在上一節儲存的項目 ID 編號

輸出類似下列內容：

       user@on-prem-client:~/grpc/cmake/build$ ./grpc_cli call  172.16.30.2:10000  google.cloud.aiplatform.container.v1.MatchService.Match "deployed_index_id:'"vector_one"',embedding_id: '"20020916"'"
       connecting to 172.16.30.2:10000
       neighbor {
         id: "16136217"
         distance: 0.99999558925628662
       }
       neighbor {
         id: "2196405"
         distance: 0.82817935943603516
       }
       neighbor {
         id: "3796353"
         distance: 0.82687419652938843
       }
       neighbor {
         id: "815154"
         distance: 0.8179466724395752
       }
       neighbor {
         id: "16262338"
         distance: 0.816785454750061
       }
       neighbor {
         id: "4012943"
         distance: 0.80958610773086548
       }
       neighbor {
         id: "39738359"
         distance: 0.8020891547203064
       }
       neighbor {
         id: "7691697"
         distance: 0.80035769939422607
       }
       neighbor {
         id: "6398888"
         distance: 0.79880392551422119
       }
       Rpc succeeded with OK status

## 清理


為避免因本教學課程使用的資源而向您的 Google Cloud 帳戶收費，請刪除包含這些資源的專案，或保留專案並
刪除個別資源。

為避免因本教學課程使用的資源而向您的 Google Cloud 帳戶收費，請[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
（其中包含這些資源），或保留專案並刪除個別
資源。

您可以按照下列方式，在 Google Cloud 控制台中刪除專案中的個別資源：

1. 按照下列方式取消部署並刪除 Vector Search 索引：

   1. 在 Google Cloud 控制台中，前往
      **Vector Search** 頁面中的**索引**分頁。

      [前往索引](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
   2. 找到名稱開頭為 `"vs-quickstart-index-"` 且
      包含正確時間戳記的索引。

   3. 按一下索引名稱。

   4. 在**索引資訊**頁面中，於
      **已部署的索引**清單中的索引名稱旁，
      按一下
      **動作**，然後按一下**取消部署**。

      取消部署索引需要幾分鐘時間。如果索引名稱旁出現旋轉的藍色圓圈，
      或索引狀態顯示為 `Undeploying`，表示索引仍在取消部署中。
      您可能需要重新整理 Google Cloud 控制台
      瀏覽器分頁，才能看到索引已不再部署。
   5. 按一下返回箭頭，
      返回**索引**分頁。

   6. 在索引清單中，於您的索引名稱旁，按一下
      **動作**，然後按一下
      **刪除**以刪除索引。

2. 按照下列方式刪除索引端點：

   1. 在 Google Cloud 控制台中，前往
      **Vector Search** 頁面中的**索引端點**分頁。

      [前往索引端點](https://console.cloud.google.com/agent-platform/matching-engine/index-endpoints)
   2. 在索引端點清單中，於您的端點名稱旁，按一下
      **動作**，然後按一下
      **刪除**以刪除索引端點。

3. 按照下列方式刪除 Agent Platform Workbench 執行個體：

   1. 在 Google Cloud 控制台中，於 **Gemini Enterprise Agent Platform** 區段中，前往
      **Workbench** 頁面中的**執行個體**分頁。

      [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
   2. 選取 `workbench-tutorial`
      Agent Platform Workbench 執行個體
      並按一下**刪除**。

4. 按照下列方式刪除 Compute Engine VM 執行個體：

   1. 在 Google Cloud 控制台中，前往 **Compute Engine** 頁面。

      [前往 Compute Engine](https://console.cloud.google.com/compute/instances)
   2. 選取 `on-prem-client` VM 執行個體，然後按一下
      **刪除**。

5. 按照下列方式刪除 VPN 通道：

   1. 在 Google Cloud 控制台中，前往 **VPN** 頁面。

      [前往 VPN](https://console.cloud.google.com/hybrid/vpn/list)
   2. 在 **VPN** 頁面中，按一下 **Cloud VPN 通道**分頁。

   3. 在 VPN 通道清單中，選取您在本教學課程中建立的四個 VPN 通道，
      然後按一下
      **刪除**。

6. 按照下列方式刪除 HA VPN 閘道：

   1. 在 **VPN** 頁面中，按一下 **Cloud VPN 閘道**分頁。

      [前往 Cloud VPN 閘道](https://console.cloud.google.com/hybrid/vpn?tab=gateways)
   2. 在 VPN 閘道清單中，按一下 `onprem-vpn-gw1`。

   3. 在 **Cloud VPN 閘道詳細資料**頁面中，按一下
      **刪除 VPN 閘道**。

   4. 視需要按一下返回箭頭，
      返回 VPN 閘道清單，然後按一下
      `vertex-networking-vpn-gw1`。

   5. 在 **Cloud VPN 閘道詳細資料**頁面中，按一下
      **刪除 VPN 閘道**。

7. 按照下列方式刪除 Cloud Router：

   1. 前往 **Cloud Router** 頁面。

      [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
   2. 在 Cloud Router 清單中，選取您在本教學課程中建立的四個路由器。

   3. 若要刪除路由器，請按一下
      **刪除**。

      這也會刪除連接至
      Cloud Router 的兩個 Cloud NAT 閘道。
8. 按照下列方式刪除 `vertex-networking-vpc` VPC 網路的
   `vector-search-forwarding-rule` 轉送規則：

   1. 前往**負載平衡**頁面的**前端**分頁。

      [前往前端](https://console.cloud.google.com/net-services/loadbalancing/list/frontends)
   2. 在轉送規則清單中，按一下 `vector-search-forwarding-rule`。

   3. 在**轉送規則詳細資料**頁面中，按一下
      **刪除**。

9. 按照下列方式刪除 VPC 網路：

   1. 前往 **VPC 網路**頁面。

      [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list)
   2. 在 VPC 網路清單中，按一下 `onprem-vpc`。

   3. 在 **VPC 網路詳細資料**頁面中，按一下
      **刪除 VPC 網路**。

      刪除每個網路也會刪除其子網路、路由和防火牆
      規則。
   4. 返回 VPC 網路清單，然後按一下
      `vertex-networking-vpc`。

   5. 在 **VPC 網路詳細資料**頁面中，按一下
      **刪除 VPC 網路**。

10. 按照下列方式刪除儲存空間值區：

    1. 在 Google Cloud 控制台中，前往 **Cloud Storage** 頁面。

       [前往 Cloud Storage](https://console.cloud.google.com/storage)
    2. 選取您的儲存空間值區，然後按一下
       **刪除**。

11. 按照下列方式刪除 `workbench-sa` 服務帳戶：

    1. 前往**服務帳戶**頁面。

       [前往服務帳戶](https://console.cloud.google.com/iam-admin/serviceaccounts)
    2. 選取 `workbench-sa` 服務帳戶，然後
       按一下**刪除**。

## 後續步驟

- 瞭解[用於存取 Gemini Enterprise Agent Platform 端點和服務的企業網路選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt)
- 瞭解 [Private Service Connect 的運作方式](https://docs.cloud.google.com/vpc/docs/private-service-connect-architecture.md.txt)以及它為何能提供顯著的效能優勢。
- 瞭解如何[使用 VPC Service Controls 建立安全的周邊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以允許或拒絕透過公開網際網路存取 Vector Search 索引端點上的 Gemini Enterprise Agent Platform 和其他 Google API。
- 探索有關 Google Cloud 的參考架構、圖表和最佳做法。請查看我們的 [Cloud Architecture Center](https://docs.cloud.google.com/architecture)。
