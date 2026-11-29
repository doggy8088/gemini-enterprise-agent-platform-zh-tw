---
title: "建立叢集"
original_title: "Create Cluster"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看在 Ray on 上開始使用 Gemma 的範例，請在下列任一環境中執行 "Get started with Gemma on Ray on " 筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)

本文件提供在 Gemini Enterprise Agent Platform 上設定 Ray 叢集的指示，以滿足各種需求。例如，如要建置映像檔，請參閱[自訂映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#custom-image)。有些企業可以使用私人網路。本文件涵蓋 [Ray on Gemini Enterprise Agent Platform 的 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)。另一個使用案例是像存取本機檔案一樣存取遠端檔案（請參閱 [Ray on Agent Platform 網路檔案系統](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#rov-on-nfs)）。

## 總覽

本文件涵蓋的主題包括：

- [在 Gemini Enterprise Agent Platform 上建立 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#create-ray-cluster)
- [管理 Ray 叢集的生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#lifecycle-management)
- [建立自訂映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#custom-image)
- [設定私人與公開連線 (VPC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#private-and-public-connectivity)
- [為 Ray on Agent Platform 使用 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)
- [設定 Ray on Agent Platform Network File System (NFS)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#rov-on-nfs)
- [使用 VPC-SC + VPC 對等互連設定 Ray 儀表板與互動式殼層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#workaround)

## 建立 Ray 叢集

您可以使用 Google Cloud 控制台或 Ray on Agent Platform SDK 來建立 Ray 叢集。叢集最多可有 2,000 個節點。單一工作站集區內的上限為 1,000 個節點。工作站集區的數量沒有限制，但大量的工作站集區（例如 1,000 個各有一個節點的工作站集區）可能會對叢集效能造成負面影響。

開始之前，請閱讀 [Ray on Gemini Enterprise Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray) 並[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt)所有需要的前置工具。

在 Gemini Enterprise Agent Platform 上建立 Ray 叢集後，可能需要 10 到 20 分鐘才能啟動。

### Console

根據 [OSS Ray 最佳做法](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建議，為避免在頭節點上執行任何工作負載，系統會強制將 Ray 頭節點的邏輯 CPU 數量設為 0。

1. 在 Google Cloud 控制台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray on Agent Platform 頁面](https://console.cloud.google.com/vertex-ai/ray)
2. 按一下 **Create Cluster**，開啟 **Create Cluster** 面板。

3. 針對 **Create Cluster** 面板中的每個步驟，檢查或取代預設叢集資訊。按一下 **Continue** 以完成每個步驟：

   1. 在 **Name and region** 步驟中，指定叢集的 **Name** 並選擇 **Location**。

   2. 在 **Compute settings** 步驟中，指定 Gemini Enterprise Agent Platform 上 Ray 叢集頭節點的設定，包括機器類型、加速器類型與數量、磁碟類型與大小，以及複本數量。您可以選擇性地加入自訂映像檔 URI，以指定自訂容器映像檔，加入預設容器映像檔未提供的 Python 相依元件。請參閱[自訂映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#custom-image)。

      在 **Advanced options** 下方，您可以：
      - 指定自己的加密金鑰。
      - 指定[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。
      - 如果您不需要在訓練期間監控工作負載的資源統計資料，可以停用指標收集。
   3. （選用）如要為叢集部署私人端點，建議使用 Private Service Connect 方法。詳情請參閱 [Ray on Agent Platform 的 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)。

4. 按一下 **Create**。

### Ray on Agent Platform SDK

根據 [OSS Ray 最佳做法](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建議，為避免在頭節點上執行任何工作負載，系統會強制將 Ray 頭節點的邏輯 CPU 數量設為 0。

> [!NOTE]
> **注意：**不建議將頭節點設定為 GPU 節點，並用它來執行實際的訓練工作負載。請改為將頭節點建立為 CPU 節點，並使用建議的機器類型 n1-standard-16（或更大），同時將工作站節點做為 GPU 節點，用於訓練及執行程式碼。

在互動式 Python 環境中，使用下列程式碼在 Gemini Enterprise Agent Platform 上建立 Ray 叢集：

```python
import ray
import vertex_ray
from google.cloud import aiplatform
from vertex_ray import Resources
from vertex_ray.util.resources import NfsMount

# Define a default CPU cluster, machine_type is n1-standard-16, 1 head node and 1 worker node
head_node_type = Resources()
worker_node_types = [Resources()]

# Or define a GPU cluster.
head_node_type = Resources(
  machine_type="n1-standard-16",
  node_count=1,
  custom_image="us-docker.pkg.dev/my-project/ray-custom.2-9.py310:latest",  # Optional. When not specified, a prebuilt image is used.
)

worker_node_types = [Resources(
  machine_type="n1-standard-16",
  node_count=2,  # Must be >= 1
  accelerator_type="NVIDIA_TESLA_T4",
  accelerator_count=1,
  custom_image="us-docker.pkg.dev/my-project/ray-custom.2-9.py310:latest",  # When not specified, a prebuilt image is used.
)]
# Optional. Create cluster with Network File System (NFS) setup.
nfs_mount = NfsMount(
    server="10.10.10.10",
    path="nfs_path",
    mount_point="nfs_mount_point",
)
aiplatform.init()
# Initialize Agent Platform to retrieve projects for downstream operations.
# Create the Ray cluster on Agent Platform
CLUSTER_RESOURCE_NAME = vertex_ray.create_ray_cluster(
  head_node_type=head_node_type,
  network=NETWORK, #Optional
  worker_node_types=worker_node_types,
  python_version="3.10",  # Optional
  ray_version="2.47",  # Optional
  cluster_name=CLUSTER_NAME, # Optional
  service_account=SERVICE_ACCOUNT,  # Optional
  enable_metrics_collection=True,  # Optional. Enable metrics collection for monitoring.
  labels=LABELS,  # Optional.
  nfs_mounts=[nfs_mount],  # Optional.

)
```

其中：

- <var translate="no">CLUSTER_NAME</var>: 在 Gemini Enterprise Agent Platform 上為 Ray 叢集取的名稱，在您的專案中必須是唯一的。

- <var translate="no">NETWORK</var>: （選用）您的 VPC 網路完整名稱，格式為 `projects/PROJECT_ID/global/networks/VPC_NAME`。如要為叢集設定私人端點而非公開端點，請指定要搭配 Ray on Agent Platform 使用的 VPC 網路。詳情請參閱[私人與公開連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#private-and-public-connectivity)。

- **<var translate="no">VPC_NAME</var>**: 選用：VM 運作所在的 VPC。

- **<var translate="no">PROJECT_ID</var>** : 您的 Google Cloud 專案 ID。您可以在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面中找到專案 ID。

- **<var translate="no">SERVICE_ACCOUNT</var>** : 選用：要在叢集上執行 Ray 應用程式的服務帳戶。請授予[必要角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt#required_roles)。

- **<var translate="no">LABELS</var>** : （選用）用於整理 Ray 叢集的使用者自訂中繼資料標籤。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。

> [!NOTE]
> **注意：**與使用開放原始碼 Ray 不同，您不需要使用 `ray start` 或 `ray up` 來在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。Gemini Enterprise Agent Platform 會管理機器與 Ray 叢集的佈建作業。

在狀態變更為 `RUNNING` 之前，您應該會看到下列輸出：

`none
[Ray on Agent Platform]: Cluster State = State.PROVISIONING
Waiting for cluster provisioning; attempt 1; sleeping for 0:02:30 seconds
...
[Ray on Agent Platform]: Cluster State = State.RUNNING`

請注意下列事項：

- 第一個節點是頭節點。

- 不支援 TPU 機器類型。

## 生命週期管理

在 Gemini Enterprise Agent Platform 上的 Ray 叢集生命週期中，每個動作都會對應至一個狀態。下表摘要列出每個狀態的計費狀態與管理選項。[參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources.md.txt#state)提供每個狀態的定義。

| 動作 | 狀態 | 是否計費？ | 是否可執行刪除動作？ | 是否可執行取消動作？ |
|---|---|---|---|---|
| 使用者建立叢集 | PROVISIONING | 否 | 否 | 否 |
| 使用者手動擴大或縮小規模 | UPDATING | 是，依即時大小計費 | 是 | 否 |
| 叢集執行中 | RUNNING | 是 | 是 | 不適用 - 您可以刪除 |
| 叢集自動擴大或縮小規模 | UPDATING | 是，依即時大小計費 | 是 | 否 |
| 使用者刪除叢集 | STOPPING | 否 | 否 | 不適用 - 已在停止 |
| 叢集進入錯誤狀態 | ERROR | 否 | 是 | 不適用 - 您可以刪除 |
| 不適用 | STATE_UNSPECIFIED | 否 | 是 | 不適用 |

## 自訂映像檔（選用）

[預建映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#ray)符合大多數使用案例。如果您想建置自己的映像檔，請使用 Ray on Gemini Enterprise Agent Platform 預建映像檔做為基底映像檔。請參閱 [Docker 文件](https://docs.cloud.google.com/build/docs/building/build-containers.md.txt)，瞭解如何從基底映像檔建置映像檔。

> [!NOTE]
> **注意：**如需 Ray on Agent Platform 預建容器映像檔的詳細資訊，請參閱 [Ray on Agent Platform 支援的版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#ray)。

這些基底映像檔包含 Python、Ubuntu 和 Ray 的安裝項目。此外還包含下列相依元件：

- python-json-logger
- google-cloud-resource-manager
- ca-certificates-java
- libatlas-base-dev
- liblapack-dev
- g++, libio-all-perl
- libyaml-0-2.

> [!NOTE]
> **注意：**如果您使用與使用 Gemini Enterprise Agent Platform 時相同的 Google Cloud 專案中的 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 映像檔，則無須進一步設定權限。您可以立即建立使用容器映像檔的 Gemini Enterprise Agent Platform Ray 叢集。

## 私人與公開連線

預設情況下，Ray on Agent Platform 會為互動式開發建立公開的安全端點，供 Gemini Enterprise Agent Platform 上的 Ray 叢集使用。公開連線適用於開發或短暫使用案例。此公開端點可透過網際網路存取。只有至少擁有 Ray 叢集使用者專案的 [Agent Platform 使用者角色權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user) 的授權使用者，才能存取叢集。

如果您需要與叢集建立私人連線，或使用 VPC Service Controls，Gemini Enterprise Agent Platform 上的 Ray 叢集支援 VPC 對等互連。具備私人端點的叢集只能從與 Gemini Enterprise Agent Platform 對等互連的 VPC 網路內的用戶端存取。

如要為 Ray on Agent Platform 設定使用 VPC 對等互連的私人連線，請在建立叢集時選取 VPC 網路。VPC 網路需要在您的 VPC 網路與 Gemini Enterprise Agent Platform 之間建立[私人服務連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#set-up-psa)。如果您在控制台中使用 Ray on Agent Platform，可以在[建立叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#create-ray-cluster)時設定私人服務存取連線。

如果您想搭配 Ray 叢集使用 VPC Service Controls 和 VPC 對等互連，則需要額外設定，才能使用 Ray 儀表板與互動式殼層。請按照 [使用 VPC-SC + VPC 對等互連的 Ray 儀表板與互動式殼層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#workaround) 中的指示，設定使用者專案中搭配 VPC-SC 與 VPC 對等互連的互動式殼層。

在 Gemini Enterprise Agent Platform 上建立 Ray 叢集後，您可以使用 Ray 用戶端連線至頭節點。連線環境（例如 Compute Engine VM 或 Vertex AI Workbench 執行個體）必須位於與 Gemini Enterprise Agent Platform 對等互連的 VPC 網路中。請注意，私人服務連線的 IP 位址數量有限，可能導致 IP 位址耗盡。因此，建議將私人連線用於長時間執行的叢集。

## Ray on Gemini Enterprise Agent Platform 的 Private Service Connect 介面

Ray 叢集支援 Private Service Connect 介面輸出與 Private Service Connect 介面輸入。

如要使用 Private Service Connect 介面輸出，請按照下列章節中的指示操作。如果未啟用 VPC Service Controls，具備 Private Service Connect 介面輸出的叢集會使用安全的公開端點進行輸入（搭配 Ray 用戶端）。

如果已啟用 VPC Service Controls，具備 Private Service Connect 介面輸出的叢集預設會使用 Private Service Connect 介面輸入。如要使用 Ray 用戶端連線，或從筆記本為具備 Private Service Connect 介面輸入的叢集提交工作，請確保筆記本位於使用者專案的 VPC 與子網路內。如需設定 VPC Service Controls 的詳細資訊，請參閱 [Gemini Enterprise Agent Platform 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。

![啟用 Private Service Connect 介面的圖表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/psc-i-egress.png)

### 啟用 Private Service Connect 介面

請按照[設定資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)指南，設定您的 Private Service Connect 介面。設定資源後，您就可以在 Gemini Enterprise Agent Platform 上的 Ray 叢集上啟用 Private Service Connect 介面。

### Console

1. 建立叢集時，在指定 **Name and region** 和 **Compute settings** 後，隨即會顯示 **Networking** 選項。

   ![控制台指定網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/networking-optional.png)
2. 執行下列其中一項操作來設定網路連結：

   - 使用您在為 Private Service Connect 設定資源時指定的 <var translate="no">NETWORK_ATTACHMENT_NAME</var> 名稱。
   - 按一下下拉式選單中顯示的 **Create network attachment** 按鈕，建立新的網路連結。

   ![控制台建立新網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/networking-optional-2.png)
3. 按一下 **Create network attachment**。

4. 在顯示的子工作中，指定新網路連結的名稱、網路和子網路。

   ![網路連結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/network-attachment-new.png)
5. 按一下 **Create**。

### Ray on Agent Platform SDK

Ray on Agent Platform SDK 是 Agent Platform SDK for Python 的一部分。如需瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。詳情請參閱 [Agent Platform SDK for Python API 參考資料](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)文件。

```python
from google.cloud import aiplatform
import vertex_ray

# Initialization
aiplatform.init()

# Create a default cluster with network attachment configuration

psc_config = vertex_ray.PscIConfig(network_attachment=NETWORK_ATTACHMENT_NAME)
cluster_resource_name = vertex_ray.create_ray_cluster(
   psc_interface_config=psc_config,
)
```

其中：

- <var translate="no">NETWORK_ATTACHMENT_NAME</var>: 您在使用者專案上為 Private Service Connect 設定資源時指定的名稱。

## Ray on Agent Platform Network File System (NFS)

如要讓叢集可以使用遠端檔案，請掛接 Network File System (NFS) 共用區。您的工作接著就能像存取本機檔案一樣存取遠端檔案，藉此實現高輸送量與低延遲。

### VPC 設定

設定 VPC 有兩種選項：

1. [建立 Private Service Connect 介面網路連結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。（建議）
2. [設定 VPC 網路對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)。

### 設定 NFS 執行個體

> [!NOTE]
> **注意：**如果您使用[第三方 NFS 解決方案](https://docs.cloud.google.com/architecture/filers-on-compute-engine#filer_solutions_in_marketplace)，可以略過這個步驟。

如需建立 Filestore 執行個體的詳細資訊，請參閱[建立執行個體](https://docs.cloud.google.com/filestore/docs/creating-instances.md.txt#gcloud)。如果您使用 Private Service Connect 介面方法，建立 Filestore 時不需要選取私人服務存取模式。

### 使用 Network File System (NFS)

如要使用 Network File System，請指定 **network** 或 **network attachment**（建議）。

### Console

1. 在建立頁面的 Networking 步驟中，指定 **network** 或 **network attachment**。如要這麼做，請在 Network File System (NFS) 區段下方按一下 **Add NFS mount**，並指定 NFS 掛接（伺服器、路徑和掛接點）。

   | 欄位 | 說明 |
   |---|---|
   | `server` | NFS 伺服器的 IP 位址。必須是您 VPC 中的私人位址。 |
   | `path` | NFS 共用區路徑。必須是以 `/` 開頭的絕對路徑。 |
   | `mountPoint` | 本機掛接點。必須是有效的 UNIX 目錄名稱。例如，如果本機掛接點是 `sourceData`，請從訓練 VM 執行個體指定路徑 `/mnt/nfs/ sourceData`。 |

   詳情請參閱[指定運算資源的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)。
2. 指定伺服器、路徑和掛接點。
   ![NFS 檔案系統](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/images/network-file-system-mount.png)

   > [!NOTE]
   > **注意：**您可以掛接多個 NFS 共用區。按一下 **Add NFS mount** 即可指定另一個 NFS 共用區。

3. 按一下 **Create**。此操作會建立 Ray 叢集。

## 使用 VPC-SC + VPC 對等互連的 Ray 儀表板與互動式殼層

1.
   設定 `peered-dns-domains`。

   ```bash
   {
     VPC_NAME=NETWORK_NAME
     REGION=LOCATION
     gcloud services peered-dns-domains create training-cloud \
     --network=$VPC_NAME \
     --dns-suffix=$REGION.aiplatform-training.cloud.google.com.

     # Verify
     gcloud beta services peered-dns-domains list --network $VPC_NAME;
   }
       
   ```
   -
     <var translate="no">NETWORK_NAME</var>: 變更為對等互連網路。

   -
     <var translate="no">LOCATION</var>: 想要的位置（例如 `us-central1`）。

2.
   設定 `DNS managed zone`。

   ```bash
   {
     PROJECT_ID=PROJECT_ID
     ZONE_NAME=$PROJECT_ID-aiplatform-training-cloud-google-com
     DNS_NAME=aiplatform-training.cloud.google.com
     DESCRIPTION=aiplatform-training.cloud.google.com

     gcloud dns managed-zones create $ZONE_NAME  \
     --visibility=private  \
     --networks=https://www.googleapis.com/compute/v1/projects/$PROJECT_ID/global/networks/$VPC_NAME  \
     --dns-name=$DNS_NAME  \
     --description="Training $DESCRIPTION"
   }
       
   ```
   -
     <var translate="no">PROJECT_ID</var>: 您的專案 ID。您可以在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面中找到這些 ID。

3.
   記錄 DNS 交易。

   ```bash
   {
     gcloud dns record-sets transaction start --zone=$ZONE_NAME

     gcloud dns record-sets transaction add \
     --name=$DNS_NAME. \
     --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction add \
     --name=*.$DNS_NAME. \
     --type=CNAME $DNS_NAME. \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction execute --zone=$ZONE_NAME
   }
       
   ```
4.
   提交已啟用互動式殼層 + VPC-SC + VPC 對等互連的訓練工作。

## 共同責任

保護 Gemini Enterprise Agent Platform 上的工作負載安全是共同責任。Gemini Enterprise Agent Platform 會定期升級基礎架構設定以解決安全性弱點，但為了避免搶先執行中的工作負載，Gemini Enterprise Agent Platform 不會自動將您現有的 Gemini Enterprise Agent Platform Ray 叢集與持續性資源升級。因此，您須負責下列工作：

1. 定期刪除並重新建立 Gemini Enterprise Agent Platform Ray 叢集與持續性資源，以使用最新的基礎架構版本。Gemini Enterprise Agent Platform 建議至少每 30 天重新建立一次叢集與持續性資源。
2. 正確設定您使用的任何自訂映像檔。

詳情請參閱[共同責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility.md.txt)。

## 後續步驟

- [在 Gemini Enterprise Agent Platform 上開發 Ray 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt)
