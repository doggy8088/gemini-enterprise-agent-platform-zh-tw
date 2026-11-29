---
title: "VPC 對等連線"
original_title: "VPC Peering"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering"
lastmod: "2026-11-20T00:24:58+00:00"
---

您可以設定 Gemini Enterprise Agent Platform 與
[Virtual Private Cloud (VPC)](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt) 對等連線，以直接連接
Agent Platform 中的特定資源，包括：

- [自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt)
- [自訂訓練的 NFS 共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share.md.txt)
- [私人推論端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt)
- [Agent Platform 上的 Ray](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)
- [向量比對線上查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt)
- [管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components.md.txt#set_up)

本指南說明如何設定 [VPC 網路對等連線](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt)，讓
您的網路與 Agent Platform 資源對等連線。本指南建議由已熟悉 Google Cloud
網路概念的網路管理員閱讀。

## 總覽

本指南涵蓋下列工作：

- 為 VPC 設定[私人服務存取](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt)。這會在您的 VPC 與 Google 的共用 VPC 網路之間建立對等連線。
- 考量您需要為 Agent Platform 保留的 IP 範圍。
- 如適用，匯出自訂路由，讓 Agent Platform 可以匯入這些路由。

## 開始之前

- 選取要與 Agent Platform 資源對等連線的 VPC。Agent Platform 在每個區域一次只能與一個網路對等連線。
- 選取或建立要用於 Agent Platform 的 Google Cloud 專案。
-
  [確認已為您的 Google Cloud 專案啟用計費功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

-


  啟用 Compute Engine API、Agent Platform API 和 Service Networking API（若尚未啟用）。


  **啟用 API 所需的角色**


  若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
  建立了該專案，透過 Owner 角色（`roles/owner`）您可能已經擁有這項權限。否則，您可以透過
  Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
  [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

  [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=compute.googleapis.com,aiplatform.googleapis.com,servicenetworking.googleapis.com)
- 您也可以選擇使用[共用 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt)。如果使用共用 VPC，您通常會在與 VPC 宿主專案不同的 Google Cloud 專案中使用 Agent Platform。請在兩個專案中啟用 Compute Engine API 和 Service Networking API。瞭解如何[佈建共用 VPC](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc.md.txt)。
- 如果您想執行本指南中的 `gcloud` 範例，請安裝 [gcloud CLI](https://docs.cloud.google.com/sdk/docs.md.txt)。

### 所需角色

如果您不是專案擁有者或編輯者，請確認您擁有
[Compute Network Admin 角色](https://docs.cloud.google.com/compute/docs/access/iam.md.txt#compute.networkAdmin)
（`roles/compute.networkAdmin`），其中
包含管理網路資源所需的角色。

### 與地端網路對等連線

若要與地端網路進行 VPC 網路對等連線，還有其他步驟：

1. 將您的地端網路連接到 VPC。您可以使用 [VPN 通道](https://docs.cloud.google.com/network-connectivity/docs/vpn/how-to/adding-a-tunnel.md.txt)或 [Interconnect](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview.md.txt)。
2. 設定從 VPC 到地端網路的[自訂路由](https://docs.cloud.google.com/vpc/docs/routes.md.txt#custom-routes)。
3. 匯出自訂路由，讓 Agent Platform 可以匯入這些路由。

## 為您的 VPC 設定私人服務存取

設定私人服務存取時，您會在您的網路與 Google 或第三方服務（*服務提供者*）擁有的網路之間建立私人連線。
在本例中，Agent Platform 就是服務提供者。若要設定
[私人服務存取](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt)，請
為服務提供者[保留 IP 範圍](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#reserving-ip-ranges)，
然後建立與 Agent Platform 的對等連線。

如果您的 VPC 已設定[私人服務存取](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt)，
請直接前往[匯出自訂路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#export-custom-routes)。

1. 為您的專案 ID、保留範圍的名稱和網路名稱設定環境變數。如果使用共用 VPC，請使用 VPC 宿主專案的專案 ID。否則，請使用要用於 Agent Platform 的 Google Cloud 專案的專案 ID。
2. [啟用所需的 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#before_you_begin)。如果使用共用 VPC，請參閱[搭配 Agent Platform 使用共用 VPC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering#shared-vpc)。
3. 使用 [`gcloud compute addresses create`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create.md.txt) 設定保留範圍。
4. 使用
   [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect)，在您的
   VPC 宿主專案與 Google 的 Service Networking 之間建立對等連線。

   對於[私人推論端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt)，建議
   為模型代管的子網路至少保留 `/21` 區塊。保留較小的區塊可能因
   IP 位址不足而導致部署錯誤。

   `172.16.0.0/16` 子網路已保留給 Vertex AI Training。您
   必須指定不與此 CIDR 範圍重疊的子網路。

   ```bash
   PROJECT_ID=YOUR_PROJECT_ID
   gcloud config set project $PROJECT_ID

   # This is for display only; you can name the range anything.
   PEERING_RANGE_NAME=google-reserved-range

   NETWORK=YOUR_NETWORK_NAME

   # NOTE: `prefix-length=16` means a CIDR block with mask /16 will be
   # reserved for use by Google services, such as Agent Platform.
   gcloud compute addresses create $PEERING_RANGE_NAME \
     --global \
     --prefix-length=16 \
     --description="peering range for Google service" \
     --network=$NETWORK \
     --purpose=VPC_PEERING

   # Create the VPC connection.
   gcloud services vpc-peerings connect \
     --service=servicenetworking.googleapis.com \
     --network=$NETWORK \
     --ranges=$PEERING_RANGE_NAME \
     --project=$PROJECT_ID
   ```

進一步瞭解
[私人服務存取](https://docs.cloud.google.com/vpc/docs/private-services-access.md.txt)。

> [!IMPORTANT]
> **重要：**預設不會匯入私人使用的公開 IPv4 子網路路由。如果您想使用私人 IP 範圍，請[建立對等連線設定](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#creating_a_peering_configuration)並匯入私人使用的公開 IPv4 子網路路由。

Agent Platform 使用與 [Cloud SQL](https://docs.cloud.google.com/sql/docs/sqlserver/configure-private-services-access.md.txt) 相同的私人服務存取。如果您
在同一個 VPC 網路中同時設定這兩項服務，請確認已為這兩項服務配置足夠的 IP
位址。或者，您可以傳遞
[`reserved_ip_ranges`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/request-gcp-machine-resources.md.txt) 參數，指定訓練工作要使用的
保留範圍子集。

### 搭配 Agent Platform 使用共用 VPC

如果您的專案使用共用 VPC，請參閱如何
[佈建共用 VPC](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc.md.txt)
並確認完成下列步驟：

1. 在宿主專案和服務專案中啟用 Compute Engine API 和 Service Networking API。服務專案必須啟用
   Agent Platform API。

2. 在宿主專案內建立您的
   VPC 與 Google 服務之間的 VPC 網路對等連線。

3. 建立 Agent Platform 時，您必須指定要讓
   Agent Platform 存取共用 VPC 的網路名稱。

4. 確認所使用的服務帳戶或使用者帳戶具有
   [Compute Network User 角色](https://docs.cloud.google.com/compute/docs/access/iam.md.txt#compute.networkUser)
   （`roles/compute.networkUser`）。

### 為 Agent Platform 保留 IP 範圍

為服務提供者保留 IP 範圍時，該範圍可由
Agent Platform 和其他服務使用。如果您使用同一個範圍連接多個服務
提供者，請配置較大的範圍以容納這些服務，
以免 IP 位址耗盡。

請參閱[子網路建議](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access.md.txt#subnet-recommendations)表格，確認私人服務存取的 IP 保留範圍夠寬，足以容納您的工作負載。

如果工作是以 [`--network`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt) 參數啟動，該工作會在與您的 VPC 對等連線的 Google 代管
網路中啟動：

`--network = "projects/${host_project}/global/networks/${network}"`

任何不需要存取您的網路的工作都可以在不使用此
宣告的情況下啟動，藉此保留您的 IP 配置。

如果您無法保留夠寬的 IP 範圍，請考慮從[搭配私人服務存取的 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#troubleshooting)遷移至[搭配 Private Service Connect 的 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)

## 匯出自訂路由

如果您使用自訂路由，必須匯出這些路由，讓 Agent Platform
可以匯入。如果您不使用自訂路由，請略過本節。

若要匯出自訂路由，請
[更新對等連線](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#update-peer-connection)。
匯出自訂路由會傳送 VPC 網路中所有
[符合資格的靜態和動態路由](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt#considerations)，
例如通往地端網路的路由，到服務提供者的網路（在本例中為 Agent Platform）。
這會建立必要的連線，讓訓練
工作可以將流量傳回您的地端網路。

請確認您的地端網路有路由*返回*配置給 Agent Platform 的 IP 位址範圍，
讓回應能正確地路由回
Agent Platform。例如，使用包含 Agent Platform IP 位址範圍的 Cloud Router 自訂路由
通告。

進一步瞭解
[與地端網路的私人連線](https://docs.cloud.google.com/vpc/docs/private-services-access.md.txt#on-premises-connectivity)。

### 控制台

1. 前往 Google Cloud 控制台中的「VPC 網路對等連線」頁面。
   [前往「VPC 網路對等連線」](https://console.cloud.google.com/networking/vpc-connectivity/peering)
2. 選取要更新的對等連線。
3. 按一下**編輯**。
4. 選取**匯出自訂路由**。

### gcloud

1. 找出要更新的對等連線名稱。如果您有多個
   對等連線，請省略 `--format` 旗標。

   ```
   gcloud services vpc-peerings list \
     --network=$NETWORK \
     --service=servicenetworking.googleapis.com \
     --project=$PROJECT_ID \
     --format "value(peering)"
   ```
2. 更新對等連線以匯出自訂路由。

   ```
   gcloud compute networks peerings update PEERING-NAME \
       --network=$NETWORK \
       --export-custom-routes \
       --project=$PROJECT_ID
   ```

## 查看對等連線的狀態

若要確認對等連線處於啟用狀態，您可以使用
下列指令列出對等連線：

```bash
gcloud compute networks peerings list --network $NETWORK
```

您應該會看到剛建立的對等連線狀態為 `ACTIVE`。
進一步瞭解[啟用狀態的對等連線](https://docs.cloud.google.com/vpc/docs/peer-two-networks.md.txt#peering-becomes-active)。

## 疑難排解

本節列出設定 Agent Platform 的 VPC 網路對等連線時的一些常見問題。

- 將 Agent Platform 設定為使用共用 VPC 網路時，請以下列方式指定
  網路 URI。

  "projects/<var translate="no">YOUR_SHARED_VPC_HOST_PROJECT</var>/global/networks/<var translate="no">YOUR_SHARED_VPC_NETWORK</var>"
- 如果您指定[共用 VPC 網路](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc.md.txt#setting_up)
  供 Agent Platform 使用，請確認服務專案中 Agent Platform 的任何使用者或服務帳戶參與者
  已在宿主專案中獲授 `compute.networkUser` 角色。

- 請確認已為您的網路連接的所有服務
  提供者（包括 Agent Platform）配置足夠的 IP 範圍。

- 如果您遇到錯誤訊息 `IP_SPACE_EXHAUSTED`、
  `RANGES_EXHAUSTED` 或 `PEERING_RANGE_EXHAUSTED`，您必須
  增加網路中 `servicenetworking` 保留範圍的可用 IP
  位址數量。您可以[新增
  範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access#modifying-connection)
  到現有的 VPC 網路對等連線設定
  ，或刪除部分 Agent Platform
  資源以釋放已配置的 IP 位址。

- 連線逾時：匯出自訂路由後，來自 Agent Platform 的連線會
  經由您的網路路由，以連接其他網路中的端點。但這些
  端點可能不會經由您的網路路由，將回應傳*回* Agent Platform。
  請確認您也在這些網路中新增靜態或動態路由，作為
  通往 Agent Platform 已配置 IP 範圍的返回路徑。

- 連線逾時／無法連接主機錯誤：由於[不支援遞移對等連線](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt#transit-network)，來自 Agent Platform 的連線
  無法連接與您的網路直接對等連線的其他網路中的端點，即使已啟用「匯出自訂路由」也一樣。請與網路管理員合作，
  確認不會嘗試直接從一個直接對等連線的網路經由您的網路路由到另一個網路。
  如有需要，您可以將其中一個對等連線躍點替換為支援靜態或動態路由的解決方案。

- 無法連接主機 DNS 錯誤：如果您的 Gemini Enterprise Agent Platform 工作需要在
  您的 VPC 中解析主機名稱，請確認您已完成
  [與服務提供者共用私人 DNS 區域](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#dns-peering)的設定。

- 如果您的管道工作建立失敗，且 Logs Explorer 中顯示「internal error」，
  請確認除了私人服務存取子網路之外，您還部署了 VPC 網路。

- 您可以查看哪些服務正在使用哪些 IP 位址，例如，
  查看哪些服務正在使用大型 IP 位址區塊，
  以避免 IP 位址耗盡。

- 如果您遇到錯誤 `Unable to create an instance within a Shared VPC network`，請參閱
  [疑難排解 Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench.md.txt?component=any#create-shared-vpc-instances)。

- 如果您遇到錯誤訊息
  `For the peered network $network_name, couldn't find a free blocks in allocated IP ranges. This is needed to create the cluster.`，
  您必須增加服務的可用已配置範圍數量。您可以透過下列方式達成：

  - [為您的網路新增已配置範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#procedure)，並[將其新增至您的
    `servicenetworking-googleapis-com` 私人連線](https://docs.cloud.google.com/vpc/docs/configure-private-services-access#modifying-connection)。請注意，所需的最小已配置範圍大小為 `/18`。
  - 刪除現有未使用的 Agent Platform 資源以釋放已配置的 IP 位址。
  - 使用 [Network Analyzer](https://docs.cloud.google.com/network-intelligence-center/docs/network-analyzer/overview.md.txt) 識別子網路使用率和潛在問題。

如需其他疑難排解資訊，請參閱 [VPC 網路對等連線疑難排解指南](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#troubleshooting)。

## 後續步驟

- 瞭解[如何為自訂訓練使用私人 IP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt)。
- 瞭解[如何為推論使用私人端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt)。
- 進一步瞭解 [VPC 網路對等連線](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt)。
- 查看 VPC 設計的[參考架構和最佳做法](https://docs.cloud.google.com/solutions/best-practices-vpc-design#shared-service)。
