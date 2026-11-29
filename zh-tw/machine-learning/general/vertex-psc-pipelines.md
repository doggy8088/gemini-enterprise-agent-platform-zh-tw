---
title: "使用 Private Service Connect 存取訓練管道"
original_title: "Vertex PSC Pipelines"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-pipelines"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform Pipelines 是一項代管服務，可協助您在 Google Cloud 平台上
建立、部署和管理端對端機器學習 (ML) 工作流程。
它提供無伺服器環境來執行您的管道，讓您不必
擔心管理基礎架構。

在本教學課程中，您將在混合式網路環境中使用 Agent Platform Pipelines 執行自訂訓練工作，
並將訓練好的模型部署至 Gemini Enterprise Agent Platform。

整個流程需要兩到三個小時才能完成，其中管道執行大約需要 50
分鐘。

本教學課程的對象是熟悉 Gemini Enterprise Agent Platform、
Virtual Private Cloud (VPC)、Google Cloud 控制台和
[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 的企業網路管理員、資料
科學家和研究人員。熟悉
[Vertex AI Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt)
會有幫助，但不是必要條件。

![使用 Private Service Connect 存取訓練管道的架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-psc-pipelines.png)

## 目標

- 建立兩個 Virtual Private Cloud (VPC) 網路：
  - 其中一個（`vertex-networking-vpc`）用於使用 Agent Platform Pipelines API 建立並代管管道範本，以訓練機器學習模型並將其部署至端點。
  - 另一個（`onprem-dataservice-vpc`）代表地端網路。
- 按照下列方式連接兩個 VPC 網路：
  - 部署 HA VPN 閘道、Cloud VPN 通道和 Cloud Router，以連接 `vertex-networking-vpc` 和 `onprem-dataservice-vpc`。
  - 建立 Private Service Connect (PSC) 端點，將私人請求轉送至 Agent Platform Pipelines REST API。
  - 在 `vertex-networking-vpc` 中設定 Cloud Router 自訂路由通告，向 `onprem-dataservice-vpc` 宣告 Private Service Connect 端點的路由。
- 在 `onprem-dataservice-vpc` VPC 網路中建立 Filestore 執行個體，並將訓練資料新增至其中的 NFS 共用。
- 為訓練工作建立 Python 套件應用程式。
- 建立 Agent Platform Pipelines 工作範本，以執行下列操作：
  - 使用 NFS 共用中的資料建立並執行訓練工作。
  - 匯入訓練好的模型並上傳至 Gemini Enterprise Agent Platform Model Registry。
  - 建立 Gemini Enterprise Agent Platform 端點以進行線上預測。
  - 將模型部署至端點。
- 將管道範本上傳至 Artifact Registry 存放區。
- 使用 Agent Platform Pipelines REST API，從地端資料服務主機（`on-prem-dataservice-host`）觸發管道執行。

## 費用


在本文件中，您會使用下列 Google Cloud 的計費元件：


- [Cloud NAT](https://docs.cloud.google.com/nat/pricing)
- [Cloud Storage](https://docs.cloud.google.com/storage/pricing)
- [Cloud VPN](https://docs.cloud.google.com/network-connectivity/pricing#vpn-pricing)
- [Compute Engine](https://cloud.google.com/compute/all-pricing)
- [Filestore](https://docs.cloud.google.com/filestore/pricing)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)
- [Virtual Private Cloud](https://docs.cloud.google.com/vpc/pricing)


若要根據預計用量產生費用估算，
請使用[定價計算機](https://docs.cloud.google.com/products/calculator)。
新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)資格。

<br />

完成本文件所述的工作後，您可以刪除所建立的資源，
以避免持續計費。如需更多資訊，請參閱
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vertex-psc-pipelines.md.txt#clean-up)。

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
6. 如果您不是專案擁有者，請要求專案擁有者授予您 [Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj.md.txt#resourcemanager.projectIamAdmin) 角色。您必須擁有此角色，才能在下一個步驟中授予 IAM 角色。
7.
   將角色授予您的使用者帳戶。請針對下列每一個
   IAM 角色各執行一次下列指令：
   `
   roles/artifactregistry.admin,
   roles/artifactregistry.repoAdmin,
   roles/compute.instanceAdmin.v1,
   roles/compute.networkAdmin,
   roles/compute.securityAdmin,
   roles/dns.admin,
   roles/file.editor,
   roles/logging.viewer,
   roles/logging.admin,
   roles/notebooks.admin,
   roles/iam.serviceAccountAdmin,
   roles/iam.serviceAccountUser,
   roles/servicedirectory.editor,
   roles/servicemanagement.quotaAdmin,
   roles/serviceusage.serviceUsageAdmin,
   roles/storage.admin,
   roles/storage.objectAdmin,
   roles/aiplatform.admin,
   roles/aiplatform.user,
   roles/aiplatform.viewer,
   roles/iap.admin,
   roles/iap.tunnelResourceAccessor,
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
   Cloud Logging、
   Network Connectivity、
   Notebooks、
   Cloud Filestore、
   Service Networking、
   Service Usage、
   和 Agent Platform API（若尚未啟用）：


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
   建立了該專案，透過 Owner 角色（`roles/owner`）您可能已經擁有這項權限。否則，您可以透過
   Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable dns.googleapis.com artifactregistry.googleapis.com iam.googleapis.com compute.googleapis.com logging.googleapis.com networkconnectivity.googleapis.com notebooks.googleapis.com file.googleapis.com servicenetworking.googleapis.com serviceusage.googleapis.com aiplatform.googleapis.com
   ```

## 建立 VPC 網路

在本節中，您將建立兩個 VPC 網路：一個用於存取
Agent Platform Pipelines 的 Google API，另一個用於模擬地端
網路。在兩個 VPC
網路中，您各建立一個 Cloud Router 和 Cloud NAT 閘道。
Cloud NAT 閘道可為沒有外部 IP 位址的 Compute Engine
虛擬機器 (VM) 執行個體提供對外連線。

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 建立 `vertex-networking-vpc` VPC 網路：

   ```bash
   gcloud compute networks create vertex-networking-vpc \
       --subnet-mode custom
   ```
3. 在 `vertex-networking-vpc` 網路中，建立名為
   `pipeline-networking-subnet1` 的子網路，主要 IPv4 範圍為 `10.0.0.0/24`：

   ```bash
   gcloud compute networks subnets create pipeline-networking-subnet1 \
       --range=10.0.0.0/24 \
       --network=vertex-networking-vpc \
       --region=us-central1 \
       --enable-private-ip-google-access
   ```
4. 建立用於模擬地端網路的 VPC 網路
   （`onprem-dataservice-vpc`）：

   ```bash
   gcloud compute networks create onprem-dataservice-vpc \
       --subnet-mode custom
   ```
5. 在 `onprem-dataservice-vpc` 網路中，建立名為 `onprem-dataservice-vpc-subnet1` 的子網路，
   主要 IPv4 範圍為 `172.16.10.0/24`：

   ```bash
   gcloud compute networks subnets create onprem-dataservice-vpc-subnet1 \
       --network onprem-dataservice-vpc \
       --range 172.16.10.0/24 \
       --region us-central1 \
       --enable-private-ip-google-access
   ```

### 確認 VPC 網路設定正確

1. 在 Google Cloud 控制台中，前往
   **VPC 網路**頁面上的**目前專案中的網路**分頁。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list?pageTab=CURRENT_PROJECT_NETWORKS)
2. 在 VPC 網路清單中，確認兩個
   網路已建立：`vertex-networking-vpc` 和 `onprem-dataservice-vpc`。

3. 按一下**目前專案中的子網路**分頁。

4. 在 VPC 子網路清單中，確認
   `pipeline-networking-subnet1` 和 `onprem-dataservice-vpc-subnet1` 子網路已建立。

## 設定混合式連線

在本節中，您將建立兩個互相連接的 HA VPN
閘道。其中一個位於
`vertex-networking-vpc` VPC 網路。另一個位於
`onprem-dataservice-vpc` VPC 網路。每個閘道都包含一個
Cloud Router 和一對 VPN 通道。

### 建立 HA VPN 閘道

1. 在 Cloud Shell 中，建立
   `vertex-networking-vpc` VPC 網路的 HA VPN 閘道：

   ```bash
   gcloud compute vpn-gateways create vertex-networking-vpn-gw1 \
       --network vertex-networking-vpc \
       --region us-central1
   ```
2. 建立 `onprem-dataservice-vpc`
   VPC 網路的 HA VPN 閘道：

   ```bash
   gcloud compute vpn-gateways create onprem-vpn-gw1 \
       --network onprem-dataservice-vpc \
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
Cloud Router：一個搭配 Cloud NAT 使用，另一個用於管理
HA VPN 的 BGP 工作階段。

1. 在 Cloud Shell 中，為
   `vertex-networking-vpc` VPC 網路建立要用於
   VPN 的 Cloud Router：

   ```bash
   gcloud compute routers create vertex-networking-vpc-router1 \
       --region us-central1 \
       --network vertex-networking-vpc \
       --asn 65001
   ```
2. 為 `onprem-dataservice-vpc` VPC
   網路建立要用於 VPN 的 Cloud Router：

   ```bash
   gcloud compute routers create onprem-dataservice-vpc-router1 \
       --region us-central1 \
       --network onprem-dataservice-vpc \
       --asn 65002
   ```
3. 為
   `vertex-networking-vpc` VPC 網路建立要用於
   Cloud NAT 的 Cloud Router：

   ```bash
   gcloud compute routers create cloud-router-us-central1-vertex-nat \
       --network vertex-networking-vpc \
       --region us-central1
   ```
4. 在 Cloud Router 上設定 Cloud NAT 閘道：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1 \
       --router=cloud-router-us-central1-vertex-nat \
       --auto-allocate-nat-external-ips \
       --nat-all-subnet-ip-ranges \
       --region us-central1
   ```
5. 為 `onprem-dataservice-vpc` VPC
   網路建立要用於 Cloud NAT 的 Cloud Router：

   ```bash
   gcloud compute routers create cloud-router-us-central1-onprem-nat \
       --network onprem-dataservice-vpc \
       --region us-central1
   ```
6. 在 Cloud Router 上設定 Cloud NAT 閘道：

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
   - `onprem-dataservice-vpc-router1`
   - `vertex-networking-vpc-router1`

   您可能需要重新整理 Google Cloud 控制台瀏覽器分頁，才能看到新的值。
9. 在 Cloud Router 清單中，按一下 `cloud-router-us-central1-vertex-nat`。

10. 在**路由器詳細資料**頁面中，確認 `cloud-nat-us-central1`
    Cloud NAT 閘道已建立。

11. 按一下返回箭頭，
    返回 **Cloud Router** 頁面。

12. 在 Cloud Router 清單中，按一下 `cloud-router-us-central1-onprem-nat`。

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
3. 在 `onprem-dataservice-vpc` 網路中，建立名為
   `onprem-dataservice-vpc-tunnel0` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create onprem-dataservice-vpc-tunnel0 \
       --peer-gcp-gateway vertex-networking-vpn-gw1 \
       --region us-central1\
       --ike-version 2 \
       --shared-secret [ZzTLxKL8fmRykwNDfCvEFIjmlYLhMucH] \
       --router onprem-dataservice-vpc-router1 \
       --vpn-gateway onprem-vpn-gw1 \
       --interface 0
   ```
4. 在 `onprem-dataservice-vpc` 網路中，建立名為
   `onprem-dataservice-vpc-tunnel1` 的 VPN 通道：

   ```bash
   gcloud compute vpn-tunnels create onprem-dataservice-vpc-tunnel1 \
       --peer-gcp-gateway vertex-networking-vpn-gw1 \
       --region us-central1\
       --ike-version 2 \
       --shared-secret [bcyPaboPl8fSkXRmvONGJzWTrc6tRqY5] \
       --router onprem-dataservice-vpc-router1 \
       --vpn-gateway onprem-vpn-gw1 \
       --interface 1
   ```
5. 在 Google Cloud 控制台中，前往 **VPN** 頁面。

   [前往 VPN](https://console.cloud.google.com/hybrid/vpn)
6. 在 VPN 通道清單中，確認四個 VPN 通道已建立。

## 建立 BGP 工作階段

Cloud Router 使用邊界閘道通訊協定 (BGP) 在您的
VPC 網路（在本例中為 `vertex-networking-vpc`）
與地端網路（以 `onprem-dataservice-vpc` 代表）之間交換路由。在 Cloud Router 上，
您需要為地端路由器設定介面和 BGP 對等項目。
介面和 BGP 對等項目設定合起來構成 BGP 工作階段。
在本節中，您將為 `vertex-networking-vpc` 建立兩個 BGP 工作階段，
並為 `onprem-dataservice-vpc` 建立兩個 BGP 工作階段。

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

### 為 `onprem-dataservice-vpc` 建立 BGP 工作階段

1. 在 `onprem-dataservice-vpc` 網路中，為
   `onprem-dataservice-vpc-tunnel0` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface onprem-dataservice-vpc-router1 \
       --interface-name if-tunnel0-to-vertex-networking-vpc \
       --ip-address 169.254.0.2 \
       --mask-length 30 \
       --vpn-tunnel onprem-dataservice-vpc-tunnel0 \
       --region us-central1
   ```
2. 在 `onprem-dataservice-vpc` 網路中，為
   `bgp-vertex-networking-vpc-tunnel0` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer onprem-dataservice-vpc-router1 \
       --peer-name bgp-vertex-networking-vpc-tunnel0 \
       --interface if-tunnel0-to-vertex-networking-vpc \
       --peer-ip-address 169.254.0.1 \
       --peer-asn 65001 \
       --region us-central1
   ```
3. 在 `onprem-dataservice-vpc` 網路中，為
   `onprem-dataservice-vpc-tunnel1` 建立 BGP 介面：

   ```bash
   gcloud compute routers add-interface onprem-dataservice-vpc-router1  \
       --interface-name if-tunnel1-to-vertex-networking-vpc \
       --ip-address 169.254.1.2 \
       --mask-length 30 \
       --vpn-tunnel onprem-dataservice-vpc-tunnel1 \
       --region us-central1
   ```
4. 在 `onprem-dataservice-vpc` 網路中，為
   `bgp-vertex-networking-vpc-tunnel1` 建立 BGP 對等項目：

   ```bash
   gcloud compute routers add-bgp-peer onprem-dataservice-vpc-router1 \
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

### 驗證 `onprem-dataservice-vpc` 得知的路由

1. 在 Google Cloud 控制台中，前往 **VPC 網路**頁面。

   [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list)
2. 在 VPC 網路清單中，按一下 `onprem-dataservice-vpc`。

3. 按一下**路由**分頁。

4. 在**區域**清單中選取 **us-central1 (Iowa)**，然後按一下**檢視**。

5. 在**目的地 IP 範圍**欄位中，確認
   `pipeline-networking-subnet1` 子網路的 IP 範圍（`10.0.0.0/24`）出現兩次。

   您可能需要重新整理 Google Cloud 控制台瀏覽器分頁，才能看到這兩筆項目。

### 驗證 `vertex-networking-vpc` 得知的路由

1. 按一下返回箭頭，
   返回 **VPC 網路**頁面。

2. 在 VPC 網路清單中，按一下 `vertex-networking-vpc`。

3. 按一下**路由**分頁。

4. 在**區域**清單中選取 **us-central1 (Iowa)**，然後按一下**檢視**。

5. 在**目的地 IP 範圍**欄位中，確認 `onprem-dataservice-vpc-subnet1`
   子網路的 IP 範圍（`172.16.10.0/24`）出現兩次。

## 為 Google API 建立 Private Service Connect 端點

在本節中，您將為
Google API 建立 Private Service Connect 端點，用來從地端網路存取 Agent Platform Pipelines REST API。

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
      --network=vertex-networking-vpc \
      --address=psc-googleapi-ip \
      --target-google-apis-bundle=all-apis
   ```

## 為 `vertex-networking-vpc` 建立自訂路由通告

在本節中，您將為 `vertex-networking-vpc-router1`（`vertex-networking-vpc` 的 Cloud Router）
建立[自訂路由通告](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)，
向 `onprem-dataservice-vpc` VPC 網路通告 PSC 端點的 IP 位址。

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

### 驗證 `onprem-dataservice-vpc` 已得知通告的路由

1. 在 Google Cloud 控制台中，前往**路由**頁面。

   [前往路由](https://console.cloud.google.com/networking/routes/list)
2. 在**有效路由**分頁中，執行下列操作：

   1. 針對**網路**，選擇 `onprem-dataservice-vpc`。
   2. 針對**區域**，選擇 `us-central1 (Iowa)`。
   3. 按一下**檢視**。
   4. 在路由清單中，確認有兩筆名稱開頭為
      `onprem-dataservice-vpc-router1-bgp-vertex-networking-vpc-tunnel0` 的項目，和兩筆名稱開頭為
      `onprem-dataservice-vpc-router1-bgp-vertex-networking-vpc-tunnel1` 的項目。

      如果這些項目沒有立即出現，請等候幾分鐘，
      然後重新整理 Google Cloud 控制台瀏覽器分頁。
   5. 確認其中兩筆項目的**目的地 IP 範圍**為
      `192.168.0.1/32`，
      另外兩筆的**目的地 IP 範圍**為 `10.0.0.0/24`。

## 在 `onprem-dataservice-vpc` 中建立 VM 執行個體

在本節中，您將建立 VM 執行個體，模擬地端資料
服務主機。遵循 Compute Engine
和 IAM
[最佳做法](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts.md.txt#single-purpose)，
此 VM 使用使用者代管服務帳戶，而非 Compute Engine
[預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)。

### 為 VM 執行個體建立使用者代管服務帳戶

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 建立名為 `onprem-user-managed-sa` 的服務帳戶：

   ```bash
   gcloud iam service-accounts create onprem-user-managed-sa \
       --display-name="onprem-user-managed-sa"
   ```
3. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
4. 將
   [Agent Platform Viewer (`roles/aiplatform.viewer`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.viewer)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.viewer"
   ```
5. 將
   [Filestore Editor (`roles/file.editor`)](https://docs.cloud.google.com/iam/docs/roles-permissions/file.md.txt#file.editor)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/file.editor"
   ```
6. 將
   [Service Account Admin (`roles/iam.serviceAccountAdmin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountAdmin)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/iam.serviceAccountAdmin"
   ```
7. 將
   [Service Account User (`roles/iam.serviceAccountUser`)](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/iam.serviceAccountUser"
   ```
8. 將
   [Artifact Registry Reader (`roles/artifactregistry.reader`)](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.reader)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/artifactregistry.reader"
   ```
9. 將
   [Storage Object Admin (`roles/storage.objectAdmin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectAdmin)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/storage.objectAdmin"
   ```
10. 將
    [Logging Admin (`roles/logging.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.admin)
    角色指派給服務帳戶：

    ```bash
    gcloud projects add-iam-policy-binding $projectid \
        --member="serviceAccount:onprem-user-managed-sa@$projectid.iam.gserviceaccount.com" \
        --role="roles/logging.admin"
    ```

### 建立 `on-prem-dataservice-host` VM 執行個體

您建立的 VM 執行個體沒有外部 IP 位址，
也不允許直接透過網際網路存取。若要啟用對 VM 的管理存取，
您可以使用 Identity-Aware Proxy (IAP) TCP 轉送。

1. 在 Cloud Shell 中，建立 `on-prem-dataservice-host` VM 執行個體：

   ```bash
   gcloud compute instances create on-prem-dataservice-host \
       --zone=us-central1-a \
       --image-family=debian-11 \
       --image-project=debian-cloud \
       --subnet=onprem-dataservice-vpc-subnet1 \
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
       --network onprem-dataservice-vpc \
       --allow tcp:22 \
       --source-ranges=35.235.240.0/20
   ```

## 將 `/etc/hosts` 檔案更新為指向 PSC 端點

在本節中，您會在 `/etc/hosts` 檔案中新增一行，讓傳送至
公開服務端點（`us-central1-aiplatform.googleapis.com`）的請求
重新導向至 PSC 端點（`192.168.0.1`）。

1. 在 Cloud Shell 中，使用
   IAP 登入 `on-prem-dataservice-host` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
     --zone=us-central1-a \
     --tunnel-through-iap
   ```
2. 在 `on-prem-dataservice-host` VM 執行個體中，使用文字編輯器，例如
   [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf)
   或
   [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)
   開啟 `/etc/hosts` 檔案，例如：

   ```bash
   sudo vim /etc/hosts
   ```
3. 在檔案中新增下列行：

       192.168.0.1 us-central1-aiplatform.googleapis.com

   這一行會將 PSC 端點的 IP 位址（`192.168.0.1`）
   指派給 Gemini Enterprise Agent Platform Google API 的
   完整網域名稱（`us-central1-aiplatform.googleapis.com`）。

   編輯後的檔案應如下所示：

   ```text
   127.0.0.1       localhost
   ::1             localhost ip6-localhost ip6-loopback
   ff02::1         ip6-allnodes
   ff02::2         ip6-allrouters

   192.168.0.1 us-central1-aiplatform.googleapis.com  # Added by you
   172.16.10.6 on-prem-dataservice-host.us-central1-a.c.PROJECT_ID.internal on-prem-dataservice-host  # Added by Google
   169.254.169.254 metadata.google.internal  # Added by Google
   ```
4. 儲存檔案的方式如下：

   - 如果您使用 `vim`，請按 `Esc` 鍵，然後輸入 `:wq` 以儲存檔案並結束。
   - 如果您使用 `nano`，請輸入 `Control+O` 並按 `Enter` 以儲存檔案，然後輸入 `Control+X` 以結束。
5. 如下所示 Ping Agent Platform API 端點：

   ```bash
   ping us-central1-aiplatform.googleapis.com
   ```

   `ping` 指令應傳回下列輸出。`192.168.0.1` 是
   PSC 端點 IP 位址：

   ```bash
   PING us-central1-aiplatform.googleapis.com (192.168.0.1) 56(84) bytes of data.
   ```
6. 輸入 `Control+C` 以結束 `ping`。

7. 輸入 `exit` 以結束 `on-prem-dataservice-host` VM 執行個體，並返回
   Cloud Shell 提示。

## 為 Filestore 執行個體設定網路

在本節中，您將為 VPC
網路啟用私人服務存取，為建立 Filestore 執行個體並
將其掛載為網路檔案系統 (NFS) 共用做好準備。若要瞭解本節和下一節的操作內容，請參閱
[掛載 NFS 共用以進行自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share.md.txt)
和
[設定 VPC 網路對等連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#gcloud)。

### 在 VPC 網路上啟用私人服務存取

在本節中，您將建立 Service Networking 連線，並用它
透過 VPC 網路對等連線，為 `onprem-dataservice-vpc` VPC
網路啟用私人服務存取。

1. 在 Cloud Shell 中，使用
   [`gcloud compute addresses create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create.md.txt) 設定保留的 IP 位址範圍：

   ```bash
   gcloud compute addresses create filestore-subnet \
      --global \
      --purpose=VPC_PEERING \
      --addresses=10.243.208.0 \
      --prefix-length=24 \
      --description="filestore subnet" \
      --network=onprem-dataservice-vpc
   ```
2. 使用
   [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect)，在 `onprem-dataservice-vpc`
   VPC 網路與 Google 的 Service Networking 之間建立對等連線：

   ```bash
   gcloud services vpc-peerings connect \
       --service=servicenetworking.googleapis.com \
       --ranges=filestore-subnet \
       --network=onprem-dataservice-vpc
   ```
3. 更新 VPC 網路對等連線，以啟用自訂已學習路由的匯入和匯出：

   ```bash
   gcloud compute networks peerings update servicenetworking-googleapis-com \
       --network=onprem-dataservice-vpc \
       --import-custom-routes \
       --export-custom-routes
   ```
4. 在 Google Cloud 控制台中，前往 **VPC 網路對等連線**頁面。

   [前往 VPC 網路對等連線](https://console.cloud.google.com/networking/vpc-connectivity/peering)
5. 在 VPC 對等連線清單中，確認有
   `servicenetworking.googleapis.com` 與
   `onprem-dataservice-vpc` VPC 網路之間的對等連線項目。

### 為 `filestore-subnet` 建立自訂路由通告

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 頁面。

   [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
2. 在 Cloud Router 清單中，按一下 `onprem-dataservice-vpc-router1`。

3. 在**路由器詳細資料**頁面中，按一下
   **編輯**。

4. 在**通告路由**區段中，針對**路由**，選取
   **建立自訂路由**。

5. 勾選**通告 Cloud Router 可見的所有子網路**核取方塊，
   繼續通告 Cloud Router 可用的子網路。
   啟用此選項可模擬預設通告模式下 Cloud Router 的行為。

6. 按一下**新增自訂路由**。

7. 針對**來源**，選取**自訂 IP 範圍**。

8. 針對 **IP 位址範圍**，輸入下列 IP 位址範圍：

       10.243.208.0/24

9. 針對**說明**，輸入下列文字：

       Filestore reserved IP address range

10. 按一下**完成**，然後按一下**儲存**。

## 在 `onprem-dataservice-vpc` 網路中建立 Filestore 執行個體

為 VPC
網路啟用私人服務存取後，您可以
[建立 Filestore 執行個體](https://docs.cloud.google.com/filestore/docs/creating-instances.md.txt#google-cloud-console)，
並將該執行個體掛載為自訂訓練工作的
[NFS 共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share.md.txt)。
這可讓訓練工作像存取本機檔案一樣存取遠端檔案，實現高輸送量和低延遲。

### 建立 Filestore 執行個體

1. 在 Google Cloud 控制台中，前往 **Filestore 執行個體**頁面。

   [前往 Filestore 執行個體](https://console.cloud.google.com/filestore/instances)
2. 按一下**建立執行個體**，並按照下列方式設定執行個體：

   - 將**執行個體 ID** 設為下列值：

         image-data-instance

   - 將**執行個體類型**設為**基本**。

   - 將**儲存空間類型**設為 **HDD**。

   - 將**配置容量**設為 1 `TiB`。

   - 將**區域**設為 **us-central1**，將**可用區**設為 **us-central1-c**。

   - 將 **VPC 網路**設為 `onprem-dataservice-vpc`。

   - 將**已配置的 IP 範圍**設為**使用現有的已配置 IP 範圍**，
     並選擇 `filestore-subnet`。

   - 將**檔案共用名稱**設為下列值：

         vol1

   - 將**存取控制**設為**授予 VPC 網路上的所有用戶端存取權**。

3. 按一下**建立**。

4. 記下新 Filestore
   執行個體的 IP 位址。您可能需要重新整理 Google Cloud 控制台瀏覽器分頁，
   才能看到新執行個體。

### 掛載 Filestore 檔案共用

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 登入 `on-prem-dataservice-host` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
       --zone=us-central1-a \
       --tunnel-through-iap
   ```
3. 在 VM 執行個體上安裝 NFS 套件：

   ```bash
   sudo apt-get update -y
   sudo apt-get -y install nfs-common
   ```
4. 為 Filestore 檔案共用建立掛載目錄：

   ```bash
   sudo mkdir -p /mnt/nfs
   ```

   > [!NOTE]
   > **注意：**請確認 `/mnt/` 內的掛載點資料夾名稱為 `nfs`。這是因為 NFS 檔案共用會掛載在自訂訓練工作內的 `/mnt/nfs/` 下。

5. 掛載檔案共用，並將 <var translate="no">FILESTORE_INSTANCE_IP</var> 替換為
   您的 Filestore 執行個體的 IP 位址：

   ```bash
   sudo mount FILESTORE_INSTANCE_IP:/vol1 /mnt/nfs
   ```

   如果連線逾時，請確認您提供的是正確的
   Filestore 執行個體 IP 位址。
6. 執行下列指令，確認 NFS 掛載成功：

   ```bash
   df -h
   ```

   確認結果中出現 `/mnt/nfs` 檔案共用：

   ```bash
   Filesystem           Size  Used Avail Use% Mounted on
   udev                 1.8G     0  1.8G   0% /dev
   tmpfs                368M  396K  368M   1% /run
   /dev/sda1            9.7G  1.9G  7.3G  21% /
   tmpfs                1.8G     0  1.8G   0% /dev/shm
   tmpfs                5.0M     0  5.0M   0% /run/lock
   /dev/sda15           124M   11M  114M   9% /boot/efi
   tmpfs                368M     0  368M   0% /run/user
   10.243.208.2:/vol1  1007G     0  956G   0% /mnt/nfs
   ```
7. 變更權限，讓檔案共用可供存取：

   ```bash
   sudo chmod go+rw /mnt/nfs
   ```

   > [!NOTE]
   > **注意：**在正式環境中，建議您設定更精細的權限。如需更多資訊，請參閱[在檔案共用上設定存取權](https://docs.cloud.google.com/filestore/docs/access-control.md.txt#file-share-access)。

### 將資料集下載至檔案共用

1. 在 `on-prem-dataservice-host` VM 執行個體中，將資料集下載至
   檔案共用：

   ```bash
   gcloud storage cp gs://cloud-samples-data/vertex-ai/dataset-management/datasets/fungi_dataset /mnt/nfs/ --recursive
   ```

   下載需要幾分鐘時間。
2. 執行下列指令，確認資料集已成功複製：

   ```bash
   sudo du -sh /mnt/nfs
   ```

   預期的輸出為：

   ```text
   104M    /mnt/nfs
   ```
3. 輸入 `exit` 以結束 `on-prem-dataservice-host` VM 執行個體，並返回
   Cloud Shell 提示。

## 為管道建立暫存值區

Agent Platform Pipelines 會使用 Cloud Storage 儲存管道執行的成品。執行管道之前，您需要建立 Cloud Storage 值區，以暫存管道執行。

在 Cloud Shell 中，建立 Cloud Storage 值區：

```bash
gcloud storage buckets create gs://pipelines-staging-bucket-$projectid --location=us-central1
```

## 為 Vertex AI Workbench 建立使用者代管服務帳戶

1. 在 Cloud Shell 中，建立服務帳戶：

   ```bash
   gcloud iam service-accounts create workbench-sa \
       --display-name="workbench-sa"
   ```
2. 將
   [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
3. 將
   [Artifact Registry Administrator (`artifactregistry.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.admin)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/artifactregistry.admin"
   ```
4. 將
   [Storage Admin (`storage.admin`)](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)
   角色指派給服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/storage.admin"
   ```

## 建立 Python 訓練應用程式

在本節中，您將建立 Vertex AI Workbench 執行個體，並用它來
建立 Python 自訂訓練應用程式套件。

### 建立 Vertex AI Workbench 執行個體

1. 在 Google Cloud 控制台中，前往 **Vertex AI Workbench** 頁面中的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下**建立新的**，然後
   按一下**進階選項**。

   **新執行個體**頁面隨即開啟。
3. 在**新執行個體**頁面中，
   於**詳細資料**區段中，提供新
   執行個體的下列資訊，然後按一下**繼續**：

   - **名稱**：輸入下列值，
     並將 <var translate="no">PROJECT_ID</var> 替換為專案 ID：

     ```python
     pipeline-tutorial-PROJECT_ID
     ```
   - **區域**：選取 **us-central1**。

   - **可用區**：選取 **us-central1-a**。

   - 清除**啟用 Dataproc Serverless 互動式工作階段**
     核取方塊。

4. 在**環境**區段中，按一下**繼續**。

5. 在**機器類型**區段中，提供下列資訊，然後按一下**繼續**：

   - **機器類型**：選擇 **N1**，然後從**機器類型**選單中選取 `n1-standard-4`。
   - **Shielded VM**：選取下列核取方塊：

     - **Secure Boot**
     - **Virtual Trusted Platform Module (vTPM)**
     - **完整性監控**
6. 在**磁碟**區段中，確認已選取 **Google 代管加密金鑰**，
   然後按一下**繼續**：

7. 在**網路**區段中，提供下列資訊，然後按一下**繼續**：

   - **網路**：選取**此專案中的網路**，並完成
     下列步驟：

     1. 在**網路**欄位中，選取 **vertex-networking-vpc**。

     2. 在**子網路**欄位中，選取 **pipeline-networking-subnet1**。

     3. 清除**指派外部 IP 位址**核取方塊。不指派
        外部 IP 位址可防止
        執行個體接收來自網際網路或其他 VPC 網路的未經請求的通訊。

     4. 選取**允許 Proxy 存取**核取方塊。

8. 在 **IAM 和安全性**區段中，提供下列資訊，然後按一下
   **繼續**：

   - **IAM 和安全性**：若要授予單一使用者存取執行個體的
     JupyterLab 介面，請完成下列步驟：

     1. 選取**服務帳戶**。
     2. 清除**使用 Compute Engine 預設服務帳戶**核取方塊。這一步很重要，因為 Compute Engine 預設服務帳戶（以及您剛指定的單一使用者）可能在您的專案上擁有 Editor 角色（`roles/editor`）。
     3. 在**服務帳戶電子郵件**欄位中，輸入下列值，
        並將 <var translate="no">PROJECT_ID</var> 替換為專案 ID：

        ```text
        workbench-sa@PROJECT_ID.iam.gserviceaccount.com
        ```

        （這是您稍早建立的自訂服務
        帳戶電子郵件地址。）此服務
        帳戶的權限有限。

        若要進一步瞭解授予存取權的做法，請參閱
        [管理 Agent Platform Workbench 執行個體的 JupyterLab 介面存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.md.txt)。
   - **安全性選項**：清除下列核取方塊：

     - **執行個體的根存取權**

     選取下列核取方塊：
     - **nbconvert**：[`nbconvert`](https://nbconvert.readthedocs.io/en/latest/) 可讓使用者將筆記本檔案匯出並下載為其他檔案類型，例如 HTML、PDF 或 LaTeX。部分 [Google Cloud Generative AI](https://github.com/GoogleCloudPlatform/generative-ai/) GitHub 存放區中的筆記本需要這項設定。

     清除下列核取方塊：
     - **下載檔案**

     選取下列核取方塊，除非您處於正式環境：
     - **終端機存取**：這可讓您從 JupyterLab 使用者介面內存取執行個體的終端機。
9. 在**系統健康狀態**區段中，清除**環境自動升級**，
   並提供下列資訊：

   - 在**回報**中，選取下列核取方塊：

     - **回報系統健康狀態**
     - **向 Cloud Monitoring 回報自訂指標**
     - **安裝 Cloud Monitoring**
     - **回報必要 Google 網域的 DNS 狀態**
10. 按一下**建立**，等待幾分鐘讓 Agent Platform Workbench
    執行個體建立完成。

### 在 Agent Platform Workbench 執行個體中執行訓練應用程式

1. 在 Google Cloud 控制台中，前往 **Gemini Enterprise Agent Platform Workbench** 頁面上的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在 Agent Platform Workbench 執行個體名稱
   （`pipeline-tutorial-PROJECT_ID`）旁，
   其中 <var translate="no">PROJECT_ID</var> 為專案 ID，按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體會在 JupyterLab 中開啟。
3. 選取**檔案 \> 新增 \> 終端機**。

4. 在 JupyterLab 終端機（不是 Cloud Shell）中，
   為您的專案定義環境變數。將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   ```
5. 為訓練應用程式建立父目錄（仍在
   JupyterLab 終端機中）：

   ```bash
   mkdir fungi_training_package
   mkdir fungi_training_package/trainer
   ```
6. 在**檔案瀏覽器**中，
   按兩下 `fungi_training_package` 資料夾，然後按兩下 `trainer` 資料夾。

7. 在**檔案瀏覽器**中，
   在檔案清單的空白處（**名稱**標題下方）按一下滑鼠右鍵，然後選取
   **新增檔案**。

8. 在新檔案上按一下滑鼠右鍵，然後選取**重新命名檔案**。

9. 將檔案從 `untitled.txt` 重新命名為 `task.py`。

10. 按兩下 `task.py` 檔案以開啟。

11. 將下列程式碼複製到 `task.py` 中：

    ```bash
    # Import the libraries
    import tensorflow as tf
    from tensorflow.python.client import device_lib
    import argparse
    import os
    import sys
    # add parser arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', dest='dataset_dir', type=str,
                     help='Dir to access dataset.')
    parser.add_argument('--model-dir', dest='model_dir', default=os.getenv("AIP_MODEL_DIR"), type=str,
                     help='Dir to save the model.')
    parser.add_argument('--epochs', dest='epochs', default=10, type=int,
                     help='Number of epochs.')
    parser.add_argument('--batch-size', dest='batch_size', default=32, type=int,
                     help='Number of images per batch.')
    parser.add_argument('--distribute', dest='distribute', default='single', type=str,
                     help='distributed training strategy.')
    args = parser.parse_args()
    # print the tf version and config
    print('Python Version = {}'.format(sys.version))
    print('TensorFlow Version = {}'.format(tf.__version__))
    print('TF_CONFIG = {}'.format(os.environ.get('TF_CONFIG', 'Not found')))
    print('DEVICES', device_lib.list_local_devices())

    # Single Machine, single compute device
    if args.distribute == 'single':
        if tf.test.is_gpu_available():
            strategy = tf.distribute.OneDeviceStrategy(device="/gpu:0")
        else:
            strategy = tf.distribute.OneDeviceStrategy(device="/cpu:0")
    # Single Machine, multiple compute device
    elif args.distribute == 'mirror':
        strategy = tf.distribute.MirroredStrategy()
    # Multiple Machine, multiple compute device
    elif args.distribute == 'multi':
        strategy = tf.distribute.experimental.MultiWorkerMirroredStrategy()

    # Multi-worker configuration
    print('num_replicas_in_sync = {}'.format(strategy.num_replicas_in_sync))

    # Preparing dataset
    BUFFER_SIZE = 1000
    IMG_HEIGHT = 224
    IMG_WIDTH = 224

    def make_datasets_batched(dataset_path, global_batch_size):
        # Configure the training data generator
        train_data_dir = os.path.join(dataset_path,"train/")
        train_ds = tf.keras.utils.image_dataset_from_directory(
                             train_data_dir,
                             seed=36,
                             image_size=(IMG_HEIGHT, IMG_WIDTH),
                             batch_size=global_batch_size
                   )
        # Configure the validation data generator
        val_data_dir = os.path.join(dataset_path,"valid/")
        val_ds = tf.keras.utils.image_dataset_from_directory(
                           val_data_dir,
                           seed=36,
                           image_size=(IMG_HEIGHT, IMG_WIDTH),
                           batch_size=global_batch_size
                 )
        # get the number of classes in the data
        num_classes = len(train_ds.class_names)

        # Configure the dataset for performance
        AUTOTUNE = tf.data.AUTOTUNE
        train_ds = train_ds.cache().shuffle(BUFFER_SIZE).prefetch(buffer_size=AUTOTUNE)
        val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)
        return train_ds, val_ds, num_classes

    # Build the Keras model
    def build_and_compile_cnn_model(num_classes):
        # build a CNN model
        model = tf.keras.models.Sequential([
          tf.keras.layers.Rescaling(1./255, input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
          tf.keras.layers.Conv2D(16, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Conv2D(32, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Conv2D(64, 3, padding='same', activation='relu'),
          tf.keras.layers.MaxPooling2D(),
          tf.keras.layers.Flatten(),
          tf.keras.layers.Dense(128, activation='relu'),
          tf.keras.layers.Dense(num_classes)
        ])
        # compile the CNN model
        model.compile(optimizer='adam',
                   loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
                   metrics=['accuracy'])
        return model

    # Get the strategy data
    NUM_WORKERS = strategy.num_replicas_in_sync
    # Here the batch size scales up by number of workers
    GLOBAL_BATCH_SIZE = args.batch_size * NUM_WORKERS

    # Create dataset generator objects
    train_ds, val_ds, num_classes = make_datasets_batched(args.dataset_dir, GLOBAL_BATCH_SIZE)
    # Compile the model
    with strategy.scope():
        # Creation of dataset, and model building/compiling need to be within
        # `strategy.scope()`.
        model = build_and_compile_cnn_model(num_classes)
    # fit the model on the data
    history = model.fit(train_ds, validation_data=val_ds, epochs=args.epochs)
    # save the model to the output dir
    model.save(args.model_dir)
    ```
12. 選取**檔案 \> 儲存 Python 檔案**。

13. 在 JupyterLab 終端機中，建立
    [`__init__.py`](https://docs.python.org/3/reference/import.html#regular-packages)
    檔案於每個子目錄中，使其成為套件：

    ```bash
    touch fungi_training_package/__init__.py
    touch fungi_training_package/trainer/__init__.py
    ```
14. 在**檔案瀏覽器**中，
    按兩下 `fungi_training_package` 資料夾。

15. 選取**檔案 \> 新增 \> Python 檔案**。

16. 在新檔案上按一下滑鼠右鍵，然後選取**重新命名檔案**。

17. 將檔案從 `untitled.py` 重新命名為 `setup.py`。

18. 按兩下 `setup.py` 檔案以開啟。

19. 將下列程式碼複製到 `setup.py` 中：

    ```python
    from setuptools import find_packages
    from setuptools import setup
    setup(
       name='trainer',
       version='0.1',
       packages=find_packages(),
       include_package_data=True,
       description='Training application package for fungi-classification.'
    )
    ```
20. 選取**檔案 \> 儲存 Python 檔案**。

21. 在終端機中，前往 `fungi_training_package` 目錄：

    ```bash
    cd fungi_training_package
    ```
22. 使用 [`sdist`](https://docs.python.org/3.10/distutils/sourcedist.html)
    指令建立訓練應用程式的原始碼發行版本：

    ```bash
    python setup.py sdist --formats=gztar
    ```
23. 前往父目錄：

    ```bash
    cd ..
    ```
24. 確認您所在的目錄正確：

    ```bash
    pwd
    ```

    輸出如下所示：

    ```text
    /home/jupyter
    ```
25. 將 Python 套件複製到暫存值區：

    ```bash
    gcloud storage cp fungi_training_package/dist/trainer-0.1.tar.gz gs://pipelines-staging-bucket-$projectid/training_package/
    ```
26. 確認暫存值區包含該套件：

    ```bash
    gcloud storage ls gs://pipelines-staging-bucket-$projectid/training_package
    ```

    輸出為：

    ```bash
    gs://pipelines-staging-bucket-PROJECT_ID/training_package/trainer-0.1.tar.gz
    ```

## 為 Agent Platform Pipelines 建立 Service Networking 連線

在本節中，您將建立 Service Networking 連線，
用於建立透過 VPC 網路對等連線連接至
`vertex-networking-vpc` VPC 網路的生產者服務。如需更多資訊，請參閱
[VPC 網路對等連線](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt)。

1. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 使用
   [`gcloud compute addresses create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create.md.txt) 設定保留的 IP 位址範圍：

   ```bash
   gcloud compute addresses create vertex-pipeline-subnet \
       --global \
       --purpose=VPC_PEERING \
       --addresses=192.168.10.0 \
       --prefix-length=24 \
       --description="pipeline subnet" \
       --network=vertex-networking-vpc
   ```
3. 使用
   [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect)，在 `vertex-networking-vpc`
   VPC 網路與 Google 的 Service Networking 之間建立對等連線：

   ```bash
   gcloud services vpc-peerings connect \
       --service=servicenetworking.googleapis.com \
       --ranges=vertex-pipeline-subnet \
       --network=vertex-networking-vpc
   ```
4. 更新 VPC 對等連線，以啟用自訂已學習路由的匯入和匯出：

   ```bash
   gcloud compute networks peerings update servicenetworking-googleapis-com \
       --network=vertex-networking-vpc \
       --import-custom-routes \
       --export-custom-routes
   ```

## 從 `pipeline-networking` Cloud Router 通告管道子網路

1. 在 Google Cloud 控制台中，前往 **Cloud Router** 頁面。

   [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
2. 在 Cloud Router 清單中，按一下 `vertex-networking-vpc-router1`。

3. 在**路由器詳細資料**頁面中，按一下
   **編輯**。

4. 按一下**新增自訂路由**。

5. 針對**來源**，選取**自訂 IP 範圍**。

6. 針對 **IP 位址範圍**，輸入下列 IP 位址範圍：

   ```bash
   192.168.10.0/24
   ```
7. 針對**說明**，輸入下列文字：

   ```bash
   Agent Platform Pipelines reserved subnet
   ```
8. 按一下**完成**，然後按一下**儲存**。

## 建立管道範本並上傳至 Artifact Registry

在本節中，您將建立並上傳 Kubeflow Pipelines (KFP)
[管道範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template.md.txt)。
此範本包含可由單一使用者或多位使用者重複使用多次的工作流程定義。

### 定義並編譯管道

1. 在 JupyterLab 中，於
   **檔案瀏覽器**中，
   按兩下頂層資料夾。

2. 選取**檔案 \> 新增 \> 筆記本**。

3. 從**選取核心**選單中，選取 `Python 3 (ipykernel)`，然後按一下
   **選取**。

4. 在新的筆記本儲存格中，執行下列指令，確認您擁有
   最新版本的 `pip`：

   ```python
   !python -m pip install --upgrade pip
   ```
5. 執行下列指令，從 Python Package Index (PyPI) 安裝 Google Cloud Pipeline Components
   SDK：

   ```python
   !pip install --upgrade google-cloud-pipeline-components
   ```
6. 安裝完成後，選取**核心 \> 重新啟動核心**，
   重新啟動核心並確認程式庫可供匯入。

7. 在新的筆記本儲存格中執行下列程式碼，以定義管道：

   ```python
   from kfp import dsl
   # define the train-deploy pipeline
   @dsl.pipeline(name="custom-image-classification-pipeline")
   def custom_image_classification_pipeline(
    project: str,
    training_job_display_name: str,
    worker_pool_specs: list,
    base_output_dir: str,
    model_artifact_uri: str,
    prediction_container_uri: str,
    model_display_name: str,
    endpoint_display_name: str,
    network: str = '',
    location: str="us-central1",
    serving_machine_type: str="n1-standard-4",
    serving_min_replica_count: int=1,
    serving_max_replica_count: int=1
    ):
    from google_cloud_pipeline_components.types import artifact_types
    from google_cloud_pipeline_components.v1.custom_job import CustomTrainingJobOp
    from google_cloud_pipeline_components.v1.model import ModelUploadOp
    from google_cloud_pipeline_components.v1.endpoint import (EndpointCreateOp,
                                                              ModelDeployOp)
    from kfp.dsl import importer

    # Train the model task
    custom_job_task = CustomTrainingJobOp(
         project=project,
         display_name=training_job_display_name,
         worker_pool_specs=worker_pool_specs,
         base_output_directory=base_output_dir,
         location=location,
         network=network
         )

    # Import the model task
    import_unmanaged_model_task = importer(
         artifact_uri=model_artifact_uri,
         artifact_class=artifact_types.UnmanagedContainerModel,
         metadata={
            "containerSpec": {
               "imageUri": prediction_container_uri,
               },
            },
            ).after(custom_job_task)
    # Model upload task
    model_upload_op = ModelUploadOp(
         project=project,
         display_name=model_display_name,
         unmanaged_container_model=import_unmanaged_model_task.outputs["artifact"],
         )
    model_upload_op.after(import_unmanaged_model_task)
    # Create Endpoint task
    endpoint_create_op = EndpointCreateOp(
         project=project,
         display_name=endpoint_display_name,
         )
    # Deploy the model to the endpoint
    ModelDeployOp(
         endpoint=endpoint_create_op.outputs["endpoint"],
         model=model_upload_op.outputs["model"],
         dedicated_resources_machine_type=serving_machine_type,
         dedicated_resources_min_replica_count=serving_min_replica_count,
         dedicated_resources_max_replica_count=serving_max_replica_count,
         )
   ```
8. 在新的筆記本儲存格中執行下列程式碼，以編譯管道
   定義：

   ```python
   from kfp import compiler
   PIPELINE_FILE = "pipeline_config.yaml"
   compiler.Compiler().compile(
       pipeline_func=custom_image_classification_pipeline,
       package_path=PIPELINE_FILE,
   )
   ```

   在**檔案瀏覽器**中，
   檔案清單中會出現名為 `pipeline_config.yaml` 的檔案。

### 建立 Artifact Registry 存放區

1. 在新的筆記本儲存格中執行下列程式碼，以建立 KFP 類型的成品
   存放區：

   ```bash
   REPO_NAME="fungi-repo"
   REGION="us-central1"
   !gcloud artifacts repositories create $REPO_NAME --location=$REGION --repository-format=KFP
   ```

### 將管道範本上傳至 Artifact Registry

在本節中，您將設定 Kubeflow Pipelines SDK 登錄用戶端，
並從 JupyterLab 筆記本將編譯好的管道範本上傳至 Artifact Registry。

1. 在您的 JupyterLab 筆記本中，執行下列程式碼以上傳管道
   範本，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```python
   PROJECT_ID = "PROJECT_ID"
   from kfp.registry import RegistryClient
   host = f"https://{REGION}-kfp.pkg.dev/{PROJECT_ID}/{REPO_NAME}"
   client = RegistryClient(host=host)
   TEMPLATE_NAME, VERSION_NAME = client.upload_pipeline(
      file_name=PIPELINE_FILE,
      tags=["v1", "latest"],
      extra_headers={"description":"This is an example pipeline template."})
   ```
2. 在 Google Cloud 控制台中，若要確認範本已上傳，請前往
   **Agent Platform Pipelines 範本**。

   [前往管道](https://console.cloud.google.com/agent-platform/pipelines/templates)
3. 若要開啟**選取存放區**窗格，請按一下**選取存放區**。

4. 在存放區清單中，按一下您建立的存放區（`fungi-repo`），然後
   按一下**選取**。

5. 確認您的管道（`custom-image-classification-pipeline`）出現在
   清單中。

## 從地端觸發管道執行

在本節中，管道範本和訓練套件都已就緒，
您將使用 cURL 從地端應用程式觸發管道執行。

### 提供管道參數

1. 在您的 JupyterLab 筆記本中，執行
   下列指令以確認管道範本名稱：

   ```bash
   print (TEMPLATE_NAME)
   ```

   傳回的範本名稱為：

   ```text
   custom-image-classification-pipeline
   ```
2. 執行下列指令以取得管道範本版本：

   ```bash
   print (VERSION_NAME)
   ```

   傳回的管道範本版本名稱如下所示：

   ```text
   sha256:41eea21e0d890460b6e6333c8070d7d23d314afd9c7314c165efd41cddff86c7
   ```

   請記下整個版本名稱字串。
3. 在 Cloud Shell 中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
4. 登入 `on-prem-dataservice-host` VM 執行個體：

   ```bash
   gcloud compute ssh on-prem-dataservice-host \
       --zone=us-central1-a \
       --tunnel-through-iap
   ```
5. 在 `on-prem-dataservice-host` VM 執行個體中，使用文字編輯器，例如
   [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf)
   或
   [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)
   建立 `request_body.json` 檔案，例如：

   ```bash
   sudo vim request_body.json
   ```
6. 將下列文字新增至 `request_body.json` 檔案：

   ```json
   {
   "displayName": "fungi-image-pipeline-job",
   "serviceAccount": "onprem-user-managed-sa@PROJECT_ID.iam.gserviceaccount.com",
   "runtimeConfig":{
   "gcsOutputDirectory":"gs://pipelines-staging-bucket-PROJECT_ID/pipeline_root/",
   "parameterValues": {
      "project": "PROJECT_ID",
      "training_job_display_name": "fungi-image-training-job",
      "worker_pool_specs": [{
         "machine_spec": {
            "machine_type": "n1-standard-4"
         },
         "replica_count": 1,
         "python_package_spec":{
            "executor_image_uri":"us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest",
            "package_uris": ["gs://pipelines-staging-bucket-PROJECT_ID/training_package/trainer-0.1.tar.gz"],
            "python_module": "trainer.task",
            "args": ["--data-dir","/mnt/nfs/fungi_dataset/", "--epochs", "10"],
            "env": [{"name": "AIP_MODEL_DIR", "value": "gs://pipelines-staging-bucket-PROJECT_ID/model/"}]
         },
         "nfs_mounts": [{
            "server": "FILESTORE_INSTANCE_IP",
            "path": "/vol1",
            "mount_point": "/mnt/nfs/"
         }]
      }],
      "base_output_dir":"gs://pipelines-staging-bucket-PROJECT_ID",
      "model_artifact_uri":"gs://pipelines-staging-bucket-PROJECT_ID/model/",
      "prediction_container_uri":"us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest",
      "model_display_name":"fungi-image-model",
      "endpoint_display_name":"fungi-image-endpoint",
      "location": "us-central1",
      "serving_machine_type":"n1-standard-4",
      "network":"projects/PROJECT_NUMBER/global/networks/vertex-networking-vpc"
        }
   },
   "templateUri": "https://us-central1-kfp.pkg.dev/PROJECT_ID/fungi-repo/custom-image-classification-pipeline/latest",
   "templateMetadata": {
      "version":"VERSION_NAME"
   }
   }
   ```

   替換下列值：
   - <var translate="no">PROJECT_ID</var>：您的專案 ID
   - <var translate="no">PROJECT_NUMBER</var>：專案編號。這與專案 ID 不同。您可以在 Google Cloud 控制台的專案 [專案設定](https://console.cloud.google.com/iam-admin/settings)頁面中找到專案編號。
   - <var translate="no">FILESTORE_INSTANCE_IP</var>：Filestore 執行個體 IP 位址，例如 `10.243.208.2`。您可以在執行個體的 Filestore Instances 頁面中找到。
   - <var translate="no">VERSION_NAME</var>：您在步驟 2 中記下的管道範本版本名稱（`sha256:...`）。
7. 儲存檔案的方式如下：

   - 如果您使用 `vim`，請按 `Esc` 鍵，然後輸入 `:wq` 以儲存檔案並結束。
   - 如果您使用 `nano`，請輸入 `Control+O` 並按 `Enter` 以儲存檔案，然後輸入 `Control+X` 以結束。

### 從範本提交管道執行

1. 在 `on-prem-dataservice-host` VM 執行個體中，執行下列
   指令，並將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   curl -v -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json; charset=utf-8" \
   -d @request_body.json \
   https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs
   ```

   您看到的輸出很長，但主要需要尋找的是
   下列行，表示服務正在準備執行管道：

   ```text
   "state": "PIPELINE_STATE_PENDING"
   ```

   整個管道執行大約需要 45 到 50 分鐘。
2. 在 Google Cloud 控制台中，於 **Gemini Enterprise Agent Platform** 區段中，前往
   **管道**頁面中的**執行**分頁。

   [前往執行](https://console.cloud.google.com/agent-platform/pipelines/runs)
3. 按一下您的管道執行的執行名稱
   （`custom-image-classification-pipeline`）。

   管道執行頁面隨即出現，並顯示管道的執行階段圖表。
   管道的摘要會顯示在**管道執行分析**窗格中。

   如需瞭解執行階段圖表中顯示的資訊，包括如何查看記錄和使用
   [Vertex ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)
   進一步瞭解管道成品，請參閱
   [視覺化並分析管道結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt)。


## 清理

為避免因本教學課程使用的資源而向您的 Google Cloud 帳戶收費，請
[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
（其中包含這些資源），或保留專案並刪除個別
資源。

您可以按照下列方式刪除專案中的個別資源：

1. 按照下列方式刪除所有管道執行：

   1. 在 Google Cloud 控制台中，於 **Gemini Enterprise Agent Platform** 區段中，前往
      **管道**頁面中的**執行**分頁。

      [前往執行](https://console.cloud.google.com/agent-platform/pipelines/runs)
   2. 選取要刪除的管道執行，然後按一下
      **刪除**。

2. 按照下列方式刪除管道範本：

   1. 在 **Gemini Enterprise Agent Platform** 區段中，前往
      **管道**頁面中的**您的範本**分頁。

      [前往管道](https://console.cloud.google.com/agent-platform/pipelines/templates)
   2. 在 `custom-image-classification-pipeline` 管道範本旁，
      按一下**動作**，然後
      選取**刪除**。

3. 按照下列方式從 Artifact Registry 刪除存放區：

   1. 在 **Artifact Registry** 頁面中，前往**存放區**分頁。

      [前往存放區](https://console.cloud.google.com/artifacts)
   2. 選取 `fungi-repo` 存放區，然後按一下
      **刪除**。

4. 按照下列方式從端點取消部署模型：

   1. 在 **Gemini Enterprise Agent Platform** 區段中，前往
      **線上預測**頁面中的**端點**分頁。

      [前往端點](https://console.cloud.google.com/agent-platform/endpoints)
   2. 按一下 `fungi-image-endpoint` 以前往端點詳細資料頁面。

   3. 在您的模型 `fungi-image-model` 所在的列上，按一下

      **動作**，然後選取**從端點取消部署模型**。

   4. 在**從端點取消部署模型**對話方塊中，按一下**取消部署**。

5. 按照下列方式刪除端點：

   1. 在 **Gemini Enterprise Agent Platform** 區段中，前往
      **線上預測**頁面中的**端點**分頁。

      [前往端點](https://console.cloud.google.com/agent-platform/endpoints)
   2. 選取 `fungi-image-endpoint`，然後按一下**刪除**。

6. 按照下列方式刪除模型：

   1. 前往**模型登錄檔**頁面。

      [前往模型](https://console.cloud.google.com/agent-platform/models)
   2. 在您的模型 `fungi-image-model` 所在的列上，按一下

      **動作**，然後選取**刪除模型**。

7. 按照下列方式刪除暫存值區：

   1. 前往 **Cloud Storage** 頁面。

      [前往 Cloud Storage](https://console.cloud.google.com/storage)
   2. 選取 `pipelines-staging-bucket-PROJECT_ID`，
      其中 <var translate="no">PROJECT_ID</var> 為專案 ID，然後按一下
      **刪除**。

8. 按照下列方式刪除 Agent Platform Workbench 執行個體：

   1. 在 **Gemini Enterprise Agent Platform** 區段中，前往 **Workbench** 頁面中的**執行個體**分頁。

      [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
   2. 選取 `pipeline-tutorial-PROJECT_ID`
      Agent Platform Workbench 執行個體，
      其中 <var translate="no">PROJECT_ID</var> 為專案 ID，
      然後按一下**刪除**。

9. 按照下列方式刪除 Compute Engine VM 執行個體：

   1. 前往 **Compute Engine** 頁面。

      [前往 Compute Engine](https://console.cloud.google.com/compute/instances)
   2. 選取 `on-prem-dataservice-host` VM 執行個體，然後
      按一下**刪除**。

10. 按照下列方式刪除 VPN 通道：

    1. 前往 **VPN** 頁面。

       [前往 VPN](https://console.cloud.google.com/hybrid/vpn/list)
    2. 在 **VPN** 頁面中，按一下 **Cloud VPN 通道**分頁。

    3. 在 VPN 通道清單中，選取您在本教學課程中建立的四個 VPN 通道，
       然後按一下
       **刪除**。

11. 按照下列方式刪除 HA VPN 閘道：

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

12. 按照下列方式刪除 Cloud Router：

    1. 前往 **Cloud Router** 頁面。

       [前往 Cloud Router](https://console.cloud.google.com/hybrid/routers/list)
    2. 在 Cloud Router 清單中，選取您在本教學課程中建立的四個路由器。

    3. 若要刪除路由器，請按一下
       **刪除**。

       這也會刪除連接至
       Cloud Router 的兩個 Cloud NAT 閘道。
13. 按照下列方式刪除與
    `vertex-networking-vpc` 和 `onprem-dataservice-vpc` VPC 網路的 Service Networking 連線：

    1. 前往 **VPC 網路對等連線**頁面。

       [前往 VPC 網路對等連線](https://console.cloud.google.com/networking/peering)
    2. 選取 `servicenetworking-googleapis-com`。

    3. 若要刪除連線，請按一下
       **刪除**。

14. 按照下列方式刪除 `vertex-networking-vpc` VPC 網路的
    `pscvertex` 轉送規則：

    1. 前往**負載平衡**頁面的**前端**分頁。

       [前往前端](https://console.cloud.google.com/net-services/loadbalancing/list/frontends)
    2. 在轉送規則清單中，按一下 `pscvertex`。

    3. 在**全域轉送規則詳細資料**頁面中，按一下
       **刪除**。

15. 按照下列方式刪除 Filestore 執行個體：

    1. 前往 **Filestore** 頁面。

       [前往 Filestore](https://console.cloud.google.com/filestore/instances)
    2. 選取 `image-data-instance` 執行個體。

    3. 若要刪除執行個體，請按一下
       **動作**，然後按一下**刪除執行個體**。

16. 按照下列方式刪除 VPC 網路：

    1. 前往 **VPC 網路**頁面。

       [前往 VPC 網路](https://console.cloud.google.com/networking/networks/list)
    2. 在 VPC 網路清單中，按一下 `onprem-dataservice-vpc`。

    3. 在 **VPC 網路詳細資料**頁面中，按一下
       **刪除 VPC 網路**。

       刪除每個網路也會刪除其子網路、路由和防火牆
       規則。
    4. 在 VPC 網路清單中，按一下
       `vertex-networking-vpc`。

    5. 在 **VPC 網路詳細資料**頁面中，按一下
       **刪除 VPC 網路**。

17. 按照下列方式刪除 `workbench-sa` 和 `onprem-user-managed-sa` 服務帳戶：

    1. 前往**服務帳戶**頁面。

       [前往服務帳戶](https://console.cloud.google.com/iam-admin/serviceaccounts)
    2. 選取 `onprem-user-managed-sa` 和 `workbench-sa` 服務帳戶，
       然後按一下**刪除**。

## 後續步驟

- 瞭解如何使用
  [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 協調
  建立和部署機器學習模型的流程。

- 瞭解
  [deFungi 資料集](https://www.kaggle.com/datasets/anshtanwar/microscopic-fungi-images/data)。
