---
title: "使用 Private Service Connect 進行批次預測"
original_title: "Vertex PSC Batch Predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-batch-predictions"
lastmod: "2026-11-20T00:24:58+00:00"
---

批次推論是非同步請求，可直接向模型資源請求推論，
不需要將模型部署至端點。

在本教學課程中，您將使用高可用性 VPN (HA VPN)
以私人方式將批次推論請求傳送至已訓練的模型，
在兩個 Virtual Private Cloud 網路之間進行，這兩個網路可作為多雲和地端私人連線的基礎。

本教學課程的對象是熟悉 Gemini Enterprise Agent Platform、
Virtual Private Cloud (VPC)、Google Cloud 控制台和
[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 的企業網路管理員、資料
科學家和研究人員。熟悉
[Vertex AI Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt)
會有幫助，但不是必要條件。

![使用 Private Service Connect 存取批次推論的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-psc-batch-predictions.png)

## 目標

- 建立兩個 Virtual Private Cloud (VPC) 網路，如上圖所示：
  - 其中一個（`vertex-networking-vpc`）用於存取批次推論的 Google API。
  - 另一個（`onprem-vpc`）代表地端網路。
- 部署 HA VPN 閘道、Cloud VPN 通道和 Cloud Router，以連接 `vertex-networking-vpc` 和 `onprem-vpc`。
- 建立 Gemini Enterprise Agent Platform 批次推論模型，並上傳至 Cloud Storage 值區。
- 建立 Private Service Connect (PSC) 端點，將私人請求轉送至 Gemini Enterprise Agent Platform 批次推論 REST API。
- 在 `vertex-networking-vpc` 中設定 Cloud Router 自訂通告模式，向 `onprem-vpc` 宣告 Private Service Connect 端點的路由。
- 在 `onprem-vpc` 中建立 Compute Engine VM 執行個體，代表透過 HA VPN 以私人方式傳送批次推論請求的用戶端應用程式（`on-prem-client`）。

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
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-batch-predictions.md.txt#clean-up)。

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
   roles/compute.instanceAdmin.v1,
   roles/compute.networkAdmin,
   roles/compute.securityAdmin,
   roles/dns.admin,
   roles/iap.tunnelResourceAccessor,
   roles/notebooks.admin,
   roles/iam.serviceAccountAdmin,
   roles/iam.serviceAccountUser,
   roles/servicedirectory.editor,
   roles/serviceusage.serviceUsageAdmin,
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


   啟用 DNS、
   Artifact Registry、
   IAM、
   Compute Engine、
   Notebooks、
   和 Agent Platform API（若尚未啟用）：


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
   建立了該專案，透過 Owner 角色（`roles/owner`）您可能已經擁有這項權限。否則，您可以透過
   Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable dns.googleapis.com artifactregistry.googleapis.com iam.googleapis.com compute.googleapis.com notebooks.googleapis.com aiplatform.googleapis.com
   ```

## 建立 VPC 網路

在本節中，您將建立兩個 VPC 網路：一個用於存取
批次推論的 Google API，另一個用於模擬地端
網路。在兩個 VPC
網路中，您各建立一個 Cloud Router 和 Cloud NAT 閘道。
Cloud NAT 閘道可為沒有外部 IP 位址的 Compute Engine
虛擬機器 (VM) 執行個體提供對外連線。

1. 建立 `vertex-networking-vpc` VPC 網路：

   ```bash
   gcloud compute networks create vertex-networking-vpc \
     --subnet-mode custom
   ```
2. 在 `vertex-networking-vpc` 網路中，建立名為
   `workbench-subnet` 的子網路，主要 IPv4 範圍為 `10.0.1.0/28`：

   ```bash
   gcloud compute networks subnets create workbench-subnet \
     --range=10.0.1.0/28 \
     --network=vertex-networking-vpc \
     --region=us-central1 \
     --enable-private-ip-google-access
   ```
3. 建立用於模擬地端網路的 VPC 網路
   （`onprem-vpc`）：

   ```bash
   gcloud compute networks create onprem-vpc \
     --subnet-mode custom
   ```
4. 在 `onprem-vpc` 網路中，建立名為 `onprem-vpc-subnet1` 的子網路，
   主要 IPv4 範圍為 `172.16.10.0/29`：

   ```bash
   gcloud compute networks subnets create onprem-vpc-subnet1 \
     --network onprem-vpc \
     --range 172.16.10.0/29 \
     --region us-central1
   ```

### 確認 VPC 網路設定正確

1. 在 Google Cloud 控制台中，前往
   **VPC 網路**頁面上的**目前專案中的網路**分頁。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list?pageTab=CURRENT_PROJECT_NETWORKS)
2. 在 VPC 網路清單中，確認兩個
   網路已建立：`vertex-networking-vpc` 和 `onprem-vpc`。

3. 按一下**目前專案中的子網路**分頁。

4. 在 VPC 子網路清單中，確認
   `workbench-subnet` 和 `onprem-vpc-subnet1` 子網路已建立。

## 設定混合式連線

在本節中，您將建立兩個互相連接的 HA VPN
閘道。其中一個位於
`vertex-networking-vpc` VPC 網路。另一個位於
`onprem-vpc` VPC 網路。每個閘道都包含一個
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
   **VPN** 頁面上的 **Cloud VPN 閘道**分頁。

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
    返回 **Cloud Router** 頁面。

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

### 驗證 `onprem-vpc` 得知的路由

1. 按一下返回箭頭，
   返回 **VPC 網路**頁面。

2. 在 VPC 網路清單中，按一下 `onprem-vpc`。

3. 按一下**路由**分頁。

4. 在**區域**清單中選取 **us-central1 (Iowa)**，然後按一下**檢視**。

5. 在**目的地 IP 範圍**欄位中，確認 `workbench-subnet`
   子網路的 IP 範圍（`10.0.1.0/28`）出現兩次。

## 建立 Private Service Connect 使用者端點

1. 在 Cloud Shell 中，保留要用來存取 Google API 的使用者端點 IP 位址：

   ```bash
   gcloud compute addresses create psc-googleapi-ip \
     --global \
     --purpose=PRIVATE_SERVICE_CONNECT \
     --addresses=192.168.0.1 \
     --network=vertex-networking-vpc
   ```
2. 建立轉送規則，將端點連接至 Google API 和服務。

   ```bash
   gcloud compute forwarding-rules create pscvertex \
    --global \
    --network=vertex-networking-vpc\
    --address=psc-googleapi-ip \
    --target-google-apis-bundle=all-apis
   ```

## 為 `vertex-networking-vpc` 建立自訂通告路由

在本節中，您將設定 Cloud Router 自訂通告模式，
為 `vertex-networking-vpc-router1`（`vertex-networking-vpc` 的 Cloud Router）
[通告自訂 IP 範圍](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip)，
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
      **目的地 IP 範圍**皆為 `192.168.0.1`。

      如果這些項目沒有立即出現，請等候幾分鐘，
      然後重新整理 Google Cloud 控制台瀏覽器分頁。

## 在 `onprem-vpc` 中建立使用使用者代管服務帳戶的 VM

在本節中，您將建立 VM 執行個體，模擬傳送批次推論請求的地端用戶端應用程式。遵循 Compute Engine
和 IAM
[最佳做法](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts.md.txt#single-purpose)，
此 VM 使用使用者代管服務帳戶，而非 Compute Engine
[預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)。

### 建立使用者代管服務帳戶

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 建立名為 `onprem-user-managed-sa` 的服務帳戶：

   ```bash
   gcloud iam service-accounts create onprem-user-managed-sa \
     --display-name="onprem-user-managed-sa-onprem-client"
   ```
3. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/aiplatform.user"
   ```
4. 將 [Storage Object Viewer (`storage.objectViewer`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectViewer) 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/storage.objectViewer"
   ```

### 建立 `on-prem-client` VM 執行個體

您建立的 VM 執行個體沒有外部 IP 位址，
也不允許直接透過網際網路存取。若要啟用對 VM 的管理存取，
您可以使用 Identity-Aware Proxy (IAP) TCP 轉送。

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
     --service-account=onprem-user-managed-sa@$projectid.iam.gserviceaccount.com \
     --metadata startup-script="#! /bin/bash
       sudo apt-get update
       sudo apt-get install tcpdump dnsutils -y"

   ```
2. 建立防火牆規則，允許 IAP 連接至您的 VM
   執行個體：

   ```bash
   gcloud compute firewall-rules create ssh-iap-on-prem-vpc \
     --network onprem-vpc \
     --allow tcp:22 \
     --source-ranges=35.235.240.0/20
   ```

## 驗證對 Agent Platform API 的公開存取

在本節中，您將使用 `dig` 公用程式，從
`on-prem-client` VM 執行個體對 Agent Platform API
（`us-central1-aiplatform.googleapis.com`）執行 DNS 查詢。`dig` 輸出顯示
預設存取僅使用公開 VIP 存取 Agent Platform API。

在下一節中，您將設定對 Gemini Enterprise Agent Platform
API 的私人存取。

1. 在 Cloud Shell 中，使用
   IAP 登入 `on-prem-client` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-client \
     --zone=us-central1-a \
     --tunnel-through-iap
   ```
2. 在 `on-prem-client` VM 執行個體中，執行 `dig` 指令：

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

## 設定並驗證對 Agent Platform API 的私人存取

在本節中，您將設定對 Agent Platform API 的私人存取，
讓傳送批次推論請求時，請求會重新導向至您的
PSC 端點。PSC 端點接著會將這些私人請求
轉送至 Gemini Enterprise Agent Platform 批次推論 REST API。

### 將 `/etc/hosts` 檔案更新為指向 PSC 端點

在本步驟中，您會在 `/etc/hosts` 檔案中新增一行，讓傳送至
公開服務端點（`us-central1-aiplatform.googleapis.com`）的請求
重新導向至 PSC 端點（`192.168.0.1`）。

1. 在 `on-prem-client` VM 執行個體中，使用文字編輯器，例如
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
5. 輸入 `Control+C` 以結束 `ping`。

6. 輸入 `exit` 以結束 `on-prem-client` VM 執行個體。

## 在 `vertex-networking-vpc` 中為 Vertex AI Workbench 建立使用者代管服務帳戶

在本節中，若要
[控管對 Vertex AI Workbench 執行個體的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam.md.txt)，
您需要建立使用者代管服務帳戶，然後將 IAM
角色指派給該服務帳戶。建立執行個體時，請指定
服務帳戶。

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 建立名為 `workbench-sa` 的服務帳戶：

   ```bash
   gcloud iam service-accounts create workbench-sa \
     --display-name="workbench-sa"
   ```
3. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/aiplatform.user"
   ```
4. 將
   [BigQuery User (`roles/bigquery.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery.md.txt#bigquery.user)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/bigquery.user"
   ```
5. 將
   [Storage Admin (`roles/storage.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/storage.admin"
   ```
6. 將
   [Logs Viewer (`roles/logging.viewer`)](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewer)
   IAM 角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
     --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
     --role="roles/logging.viewer"
   ```

### 建立 Agent Platform Workbench 執行個體

1. 在 Cloud Shell 中，建立 Agent Platform Workbench 執行個體，
   並指定 `workbench-sa` 服務帳戶：

   ```bash
   gcloud workbench instances create workbench-tutorial \
     --vm-image-project=deeplearning-platform-release \
     --vm-image-family=common-cpu-notebooks \
     --machine-type=n1-standard-4 \
     --location=us-central1-a \
     --subnet-region=us-central1 \
     --shielded-secure-boot=True \
     --subnet=workbench-subnet \
     --disable-public-ip \
     --service-account-email=workbench-sa@$projectid.iam.gserviceaccount.com
   ```
2. 在 Google Cloud 控制台中，前往 **Gemini Enterprise Agent Platform Workbench** 頁面上的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
3. 在 Agent Platform Workbench 執行個體名稱
   （`workbench-tutorial`）旁，按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體會開啟 JupyterLab。
4. 選取**檔案 \> 新增 \> 筆記本**。

5. 從**選取核心**選單中，選取 **Python 3 (Local)**，然後按一下
   **選取**。

6. 新筆記本開啟時，會有一個預設程式碼儲存格，
   您可以在其中輸入程式碼。它看起來像 `[ ]:`，後面接著一個文字欄位。
   文字欄位就是您貼上程式碼的地方。

   若要安裝 Agent Platform SDK for Python，請將下列程式碼貼入儲存格，
   然後按一下**執行
   選取的儲存格並前進**：

   ```bash
   !pip3 install --upgrade google-cloud-bigquery scikit-learn==1.2
   ```
7. 在本步驟和後續每個步驟中，視需要按一下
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
8. 在您的 JupyterLab 筆記本中設定下列環境變數，
   並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。

   ```python
   # set project ID and location
   PROJECT_ID = "PROJECT_ID"
   REGION = "us-central1"
   ```
9. 為暫存訓練工作建立 Cloud Storage 值區：

   ```python
   BUCKET_NAME = f"{PROJECT_ID}-ml-staging"
   BUCKET_URI = f"gs://{BUCKET_NAME}"
   !gcloud storage buckets create {BUCKET_URI} --location={REGION} --project={PROJECT_ID}
   ```

## 準備訓練資料

在本節中，您將準備用來訓練推論模型的資料。

1. 在您的 JupyterLab 筆記本中，建立 BigQuery 用戶端：

   ```python
   from google.cloud import bigquery
   bq_client = bigquery.Client(project=PROJECT_ID)
   ```
2. 從 BigQuery `ml_datasets` 公開資料集擷取資料：

   ```python
   DATA_SOURCE = "bigquery-public-data.ml_datasets.census_adult_income"
   # Define the SQL query to fetch the dataset
   query = f"""
   SELECT * FROM `{DATA_SOURCE}` LIMIT 20000
   """
   # Download the dataset to a dataframe
   df = bq_client.query(query).to_dataframe()
   df.head()
   ```
3. 使用 [`sklearn`](https://scikit-learn.org/stable/) 程式庫分割
   資料以供訓練和測試：

   ```python
   from sklearn.model_selection import train_test_split
   # Split the dataset
   X_train, X_test = train_test_split(df, test_size=0.3, random_state=43)
   # Print the shapes of train and test sets
   print(X_train.shape, X_test.shape)
   ```
4. 將訓練和測試資料框匯出為暫存值區中的 CSV 檔案：

   ```python
   X_train.to_csv(f"{BUCKET_URI}/train.csv",index=False, quoting=1, quotechar='"')
   X_test[[i for i in X_test.columns if i != "income_bracket"]].iloc[:20].to_csv(f"{BUCKET_URI}/test.csv",index=False,quoting=1, quotechar='"')
   ```

## 準備訓練應用程式

在本節中，您將建立並建置 Python 訓練應用程式，
並將其儲存至暫存值區。

1. 在您的 JupyterLab 筆記本中，為訓練
   應用程式檔案建立新資料夾：

   ```bash
   !mkdir -p training_package/trainer
   ```

   您現在應該會在 JupyterLab
   導覽選單中看到名為 `training_package` 的資料夾。
2. 定義訓練的特徵、目標、標籤和步驟，並將模型匯出至檔案：

   ```python
   %%writefile training_package/trainer/task.py
   from sklearn.ensemble import RandomForestClassifier
   from sklearn.feature_selection import SelectKBest
   from sklearn.pipeline import FeatureUnion, Pipeline
   from sklearn.preprocessing import LabelBinarizer
   import pandas as pd
   import argparse
   import joblib
   import os

   TARGET = "income_bracket"
   # Define the feature columns that you use from the dataset
   COLUMNS = (
     "age",
     "workclass",
     "functional_weight",
     "education",
     "education_num",
     "marital_status",
     "occupation",
     "relationship",
     "race",
     "sex",
     "capital_gain",
     "capital_loss",
     "hours_per_week",
     "native_country",
   )

   # Categorical columns are columns that have string values and
   # need to be turned into a numerical value to be used for training
   CATEGORICAL_COLUMNS = (
     "workclass",
     "education",
     "marital_status",
     "occupation",
     "relationship",
     "race",
     "sex",
     "native_country",
   )

   # load the arguments
   parser = argparse.ArgumentParser()
   parser.add_argument('--training-dir', dest='training_dir', default=os.getenv('AIP_MODEL_DIR'), type=str,help='get the staging directory')
   args = parser.parse_args()

   # Load the training data
   X_train = pd.read_csv(os.path.join(args.training_dir,"train.csv"))
   # Remove the column we are trying to predict ('income-level') from our features list
   # Convert the Dataframe to a lists of lists
   train_features = X_train.drop(TARGET, axis=1).to_numpy().tolist()
   # Create our training labels list, convert the Dataframe to a lists of lists
   train_labels = X_train[TARGET].to_numpy().tolist()

   # Since the census data set has categorical features, we need to convert
   # them to numerical values. We'll use a list of pipelines to convert each
   # categorical column and then use FeatureUnion to combine them before calling
   # the RandomForestClassifier.
   categorical_pipelines = []

   # Each categorical column needs to be extracted individually and converted to a numerical value.
   # To do this, each categorical column will use a pipeline that extracts one feature column via
   # SelectKBest(k=1) and a LabelBinarizer() to convert the categorical value to a numerical one.
   # A scores array (created below) will select and extract the feature column. The scores array is
   # created by iterating over the COLUMNS and checking if it is a CATEGORICAL_COLUMN.
   for i, col in enumerate(COLUMNS):
      if col in CATEGORICAL_COLUMNS:
         # Create a scores array to get the individual categorical column.
         # Example:
         #  data = [39, 'State-gov', 77516, 'Bachelors', 13, 'Never-married', 'Adm-clerical',
         #         'Not-in-family', 'White', 'Male', 2174, 0, 40, 'United-States']
         #  scores = [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
         #
         # Returns: [['Sate-gov']]
         scores = []
         # Build the scores array
         for j in range(len(COLUMNS)):
            if i == j:  # This column is the categorical column we want to extract.
               scores.append(1)  # Set to 1 to select this column
            else:  # Every other column should be ignored.
               scores.append(0)
         skb = SelectKBest(k=1)
         skb.scores_ = scores
         # Convert the categorical column to a numerical value
         lbn = LabelBinarizer()
         r = skb.transform(train_features)
         lbn.fit(r)
         # Create the pipeline to extract the categorical feature
         categorical_pipelines.append(
            (
               "categorical-{}".format(i),
               Pipeline([("SKB-{}".format(i), skb), ("LBN-{}".format(i), lbn)]),
            )
         )

   # Create pipeline to extract the numerical features
   skb = SelectKBest(k=6)
   # From COLUMNS use the features that are numerical
   skb.scores_ = [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0]
   categorical_pipelines.append(("numerical", skb))

   # Combine all the features using FeatureUnion
   preprocess = FeatureUnion(categorical_pipelines)

   # Create the classifier
   classifier = RandomForestClassifier()

   # Transform the features and fit them to the classifier
   classifier.fit(preprocess.transform(train_features), train_labels)

   # Create the overall model as a single pipeline
   pipeline = Pipeline([("union", preprocess), ("classifier", classifier)])

   # Save the model pipeline
   joblib.dump(pipeline, os.path.join(args.training_dir,"model.joblib"))
   ```
3. 在每個子目錄中建立
   [`__init__.py`](https://docs.python.org/3/reference/import.html#regular-packages)
   檔案，使其成為套件：

   ```bash
   !touch training_package/__init__.py
   !touch training_package/trainer/__init__.py
   ```
4. 建立 Python 套件設定指令碼：

   ```python
   %%writefile training_package/setup.py
   from setuptools import find_packages
   from setuptools import setup

   setup(
      name='trainer',
      version='0.1',
      packages=find_packages(),
      include_package_data=True,
      description='Training application package for census income classification.'
   )
   ```
5. 使用 [`sdist`](https://docs.python.org/3.10/distutils/sourcedist.html)
   指令建立訓練應用程式的原始碼發行版本：

   ```bash
   !cd training_package && python setup.py sdist --formats=gztar
   ```
6. 將 Python 套件複製到暫存值區：

   ```bash
   !gcloud storage cp training_package/dist/trainer-0.1.tar.gz $BUCKET_URI/
   ```
7. 確認暫存值區包含三個檔案：

   ```bash
   !gcloud storage ls $BUCKET_URI
   ```

   輸出應為：

   ```console
   gs://$BUCKET_NAME/test.csv
   gs://$BUCKET_NAME/train.csv
   gs://$BUCKET_NAME/trainer-0.1.tar.gz
   ```

## 訓練模型

在本節中，您將透過建立並執行自訂訓練
工作來訓練模型。

1. 在您的 JupyterLab 筆記本中，執行下列指令以建立自訂
   訓練工作：

   ```bash
   !gcloud ai custom-jobs create --display-name=income-classification-training-job \
      --project=$PROJECT_ID \
      --worker-pool-spec=replica-count=1,machine-type='e2-highmem-2',executor-image-uri='us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest',python-module=trainer.task \
      --python-package-uris=$BUCKET_URI/trainer-0.1.tar.gz \
      --args="--training-dir","/gcs/$BUCKET_NAME" \
      --region=$REGION
   ```

   輸出應類似下列內容。每個自訂工作路徑中的第一個數字是專案編號（<var translate="no">PROJECT_NUMBER</var>）。第二個
   數字是自訂工作 ID（<var translate="no">CUSTOM_JOB_ID</var>）。請記下這些
   數字，以便在下一個步驟中使用。

   ```console
   Using endpoint [https://us-central1-aiplatform.googleapis.com/]
   CustomJob [projects/721032480027/locations/us-central1/customJobs/1100328496195960832] is submitted successfully.

   Your job is still active. You may view the status of your job with the command

   $ gcloud ai custom-jobs describe projects/721032480027/locations/us-central1/customJobs/1100328496195960832

   or continue streaming the logs with the command

   $ gcloud ai custom-jobs stream-logs projects/721032480027/locations/us-central1/customJobs/1100328496195960832
   ```
2. 執行自訂訓練工作，並在工作執行時串流記錄以顯示進度：

   ```bash
   !gcloud ai custom-jobs stream-logs projects/PROJECT_NUMBER/locations/us-central1/customJobs/CUSTOM_JOB_ID
   ```

   替換下列值：
   - <var translate="no">PROJECT_NUMBER</var>：上一個指令輸出中的專案編號
   - <var translate="no">CUSTOM_JOB_ID</var>：上一個指令輸出中的自訂工作 ID

   您的自訂訓練工作現在正在執行。大約需要 10 分鐘
   完成。

   工作完成後，您可以將模型從暫存值區
   匯入 Gemini Enterprise Agent Platform Model Registry。

## 匯入模型

您的自訂訓練工作會將訓練好的模型上傳至暫存值區。工作完成後，您可以將模型從值區匯入
Gemini Enterprise Agent Platform Model Registry。

1. 在您的 JupyterLab 筆記本中，執行下列
   指令匯入模型：

   ```bash
   !gcloud ai models upload --container-image-uri="us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-2:latest" \
      --display-name=income-classifier-model \
      --artifact-uri=$BUCKET_URI \
      --project=$PROJECT_ID \
      --region=$REGION
   ```
2. 如下所示列出專案中的 Gemini Enterprise Agent Platform 模型：

   ```bash
   !gcloud ai models list --region=us-central1
   ```

   輸出應類似下列內容。如果列出兩個以上的模型，
   清單中的第一個就是您最近匯入的模型。

   請記下 **MODEL_ID** 欄位中的值。建立
   批次推論請求時會需要它。

   ```console
   Using endpoint [https://us-central1-aiplatform.googleapis.com/]
   MODEL_ID             DISPLAY_NAME
   1871528219660779520  income-classifier-model
   ```

   或者，您也可以按照下列方式列出專案中的模型：

   在 Google Cloud 控制台中，於 Agent Platform 區段中，前往
   **Gemini Enterprise Agent Platform Model Registry** 頁面。

   [前往 Gemini Enterprise Agent Platform Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)

   若要查看模型的模型 ID 和其他詳細資料，請按一下模型名稱，
   然後按一下**版本詳細資料**分頁。

## 從模型取得批次推論

現在您可以向模型請求批次推論。批次
推論請求是從 `on-prem-client` VM 執行個體發出。

### 建立批次推論請求

在本步驟中，您將使用 `ssh` 登入 `on-prem-client` VM 執行個體。
在 VM 執行個體中，您將建立名為 `request.json` 的文字檔案，其中包含
傳送至模型以取得批次推論的範例 `curl` 請求的承載。

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 使用 `ssh` 登入 `on-prem-client` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-client \
     --project=$projectid \
     --zone=us-central1-a
   ```
3. 在 `on-prem-client` VM 執行個體中，使用 `vim` 或
   `nano` 等文字編輯器建立名為 `request.json` 的新檔案，其中包含下列
   文字：

   ```json
   {
     "displayName": "income-classification-batch-job",
     "model": "projects/PROJECT_ID/locations/us-central1/models/MODEL_ID",
     "inputConfig": {
       "instancesFormat": "csv",
       "gcsSource": {
         "uris": ["BUCKET_URI/test.csv"]
       }
     },
     "outputConfig": {
       "predictionsFormat": "jsonl",
       "gcsDestination": {
         "outputUriPrefix": "BUCKET_URI"
       }
     },
     "dedicatedResources": {
       "machineSpec": {
         "machineType": "n1-standard-4",
         "acceleratorCount": "0"
       },
       "startingReplicaCount": 1,
       "maxReplicaCount": 2
     }
   }
   ```

   替換下列值：
   - <var translate="no">PROJECT_ID</var>：您的專案 ID
   - <var translate="no">MODEL_ID</var>：您的模型 ID
   - <var translate="no">BUCKET_URI</var>：您暫存模型的儲存空間值區的 URI
4. 執行下列指令以傳送批次推論請求：

   ```bash
   curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @request.json \
      "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/batchPredictionJobs"
   ```

   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。

   您應該會在回應中看到下列行：

   ```console
   "state": "JOB_STATE_PENDING"
   ```

   您的批次推論工作現在正在以非同步方式執行。大約需要
   20 分鐘執行。
5. 在 Google Cloud 控制台中，於 Agent Platform 區段中，前往
   **批次預測**頁面。

   [前往批次預測頁面](https://console.cloud.google.com/agent-platform/batch-predictions)

   批次推論工作執行期間，狀態為 `Running`。完成後，
   狀態會變更為 `Finished`。
6. 按一下您的批次推論工作名稱
   （`income-classification-batch-job`），然後按一下詳細資料頁面中的**匯出位置**
   連結，在 Cloud Storage 中查看批次工作的輸出檔案。

   或者，您可以按一下
   **在 Cloud Storage 上查看預測輸出**
   圖示（位於**上次更新**欄位和
   **動作**選單之間）。
7. 按一下 `prediction.results-00000-of-00002` 或
   `prediction.results-00001-of-00002` 檔案連結，然後按一下
   **已驗證的網址**連結以開啟檔案。

   您的批次推論工作輸出應類似下列範例：

   ```console
   {"instance": ["27", " Private", "391468", " 11th", "7", " Divorced", " Craft-repair", " Own-child", " White", " Male", "0", "0", "40", " United-States"], "prediction": " <=50K"}
   {"instance": ["47", " Self-emp-not-inc", "192755", " HS-grad", "9", " Married-civ-spouse", " Machine-op-inspct", " Wife", " White", " Female", "0", "0", "20", " United-States"], "prediction": " <=50K"}
   {"instance": ["32", " Self-emp-not-inc", "84119", " HS-grad", "9", " Married-civ-spouse", " Craft-repair", " Husband", " White", " Male", "0", "0", "45", " United-States"], "prediction": " <=50K"}
   {"instance": ["32", " Private", "236543", " 12th", "8", " Divorced", " Protective-serv", " Own-child", " White", " Male", "0", "0", "54", " Mexico"], "prediction": " <=50K"}
   {"instance": ["60", " Private", "160625", " HS-grad", "9", " Married-civ-spouse", " Prof-specialty", " Husband", " White", " Male", "5013", "0", "40", " United-States"], "prediction": " <=50K"}
   {"instance": ["34", " Local-gov", "22641", " HS-grad", "9", " Never-married", " Protective-serv", " Not-in-family", " Amer-Indian-Eskimo", " Male", "0", "0", "40", " United-States"], "prediction": " <=50K"}
   {"instance": ["32", " Private", "178623", " HS-grad", "9", " Never-married", " Other-service", " Not-in-family", " Black", " Female", "0", "0", "40", " ?"], "prediction": " <=50K"}
   {"instance": ["28", " Private", "54243", " HS-grad", "9", " Divorced", " Transport-moving", " Not-in-family", " White", " Male", "0", "0", "60", " United-States"], "prediction": " <=50K"}
   {"instance": ["29", " Local-gov", "214385", " 11th", "7", " Divorced", " Other-service", " Unmarried", " Black", " Female", "0", "0", "20", " United-States"], "prediction": " <=50K"}
   {"instance": ["49", " Self-emp-inc", "213140", " HS-grad", "9", " Married-civ-spouse", " Exec-managerial", " Husband", " White", " Male", "0", "1902", "60", " United-States"], "prediction": " >50K"}
   ```

## 清理

為避免因本教學課程使用的資源而向您的 Google Cloud 帳戶收費，請[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
（其中包含這些資源），或保留專案並刪除個別
資源。

您可以按照下列方式，在 Google Cloud 控制台中刪除專案中的個別資源：

1. 按照下列方式刪除批次推論工作：

   1. 在 Google Cloud 控制台中，於 Agent Platform 區段中，前往
      **批次預測**頁面。

      [前往批次預測頁面](https://console.cloud.google.com/agent-platform/batch-predictions)
   2. 在您的批次推論工作名稱
      （`income-classification-batch-job`）旁，按一下
      **動作**選單，然後
      選擇**刪除批次預測工作**。

2. 按照下列方式刪除模型：

   1. 在 Google Cloud 控制台中，於 Agent Platform 區段中，前往
      **模型登錄檔**頁面。

      [前往模型登錄檔頁面](https://console.cloud.google.com/agent-platform/models)
   2. 在您的模型名稱
      （`income-classifier-model`）旁，按一下
      **動作**選單，然後
      選擇**刪除模型**。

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
   2. 選取 `on-prem-client` VM 執行個體，然後
      按一下**刪除**。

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
   `pscvertex` 轉送規則：

   1. 前往**負載平衡**頁面的**前端**分頁。

      [前往前端](https://console.cloud.google.com/net-services/loadbalancing/list/frontends)
   2. 在轉送規則清單中，按一下 `pscvertex`。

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
   4. 在 VPC 網路清單中，按一下
      `vertex-networking-vpc`。

   5. 在 **VPC 網路詳細資料**頁面中，按一下
      **刪除 VPC 網路**。

10. 按照下列方式刪除儲存空間值區：

    1. 在 Google Cloud 控制台中，前往 **Cloud Storage** 頁面。

       [前往 Cloud Storage](https://console.cloud.google.com/storage)
    2. 選取您的儲存空間值區，然後按一下
       **刪除**。

11. 按照下列方式刪除 `workbench-sa` 和 `onprem-user-managed-sa` 服務帳戶：

    1. 前往**服務帳戶**頁面。

       [前往服務帳戶](https://console.cloud.google.com/iam-admin/serviceaccounts)
    2. 選取 `onprem-user-managed-sa` 和 `workbench-sa` 服務帳戶，
       然後按一下**刪除**。

## 後續步驟

- 瞭解[用於存取 Gemini Enterprise Agent Platform 端點和服務的企業網路選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt)
- 瞭解 [Private Service Connect 的運作方式](https://docs.cloud.google.com/vpc/docs/private-service-connect-architecture.md.txt)以及它為何能提供顯著的效能優勢。
- 瞭解如何[使用 VPC Service Controls 建立安全的周邊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以允許或拒絕存取 Gemini Enterprise Agent Platform 和其他 Google API。
- 瞭解如何以及為何在大規模和[正式環境](https://codelabs.developers.google.com/codelabs/vertex-psc-googleapis#17)中使用 [DNS 轉送區域](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt#forwarding_zones)，而非更新 `/etc/hosts` 檔案。
