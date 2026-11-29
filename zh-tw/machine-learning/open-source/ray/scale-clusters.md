---
title: "調整叢集規模"
original_title: "Scale clusters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/scale-clusters"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 Ray 叢集提供兩種調整規模的選項：自動調整規模與手動調整規模。自動調整規模可讓叢集依據 Ray 工作與 Actor 所需的資源，自動調整工作站節點的數量。如果您執行的工作負載較重，且不確定需要多少資源，建議使用自動調整規模。手動調整規模可讓使用者更精細地控制節點。

自動調整規模可以降低工作負載成本，但會增加節點啟動的額外負擔，而且設定起來可能比較棘手。如果您剛接觸 Ray，請先從不使用自動調整規模的叢集開始，再使用手動調整規模功能。

> [!NOTE]
> **注意：** 手動調整規模受 VPC 對等互連的限制。當您實作私人 VPC 網路時，Google 建議使用 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)。

## 自動調整規模

指定工作站集區的最小副本數（`min_replica_count`）與最大副本數（`max_replica_count`），即可啟用 Ray 叢集的自動調整規模功能。

請注意下列事項：

- 請設定所有工作站集區的自動調整規模規格。
- 不支援自訂擴增與縮減速度。預設值請參閱 Ray 文件中的[擴增與縮減速度](https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#upscaling-and-downscaling-speed)。

### 設定工作站集區自動調整規模規格

使用 Google Cloud 控制台或 Agent Platform Python SDK 啟用 Ray 叢集的自動調整規模功能。

### Ray on Agent Platform SDK

```python
from google.cloud import aiplatform
import vertex_ray
from vertex_ray import AutoscalingSpec

autoscaling_spec = AutoscalingSpec(
 min_replica_count=1,
 max_replica_count=3,
)

head_node_type = Resources(
 machine_type="n1-standard-16",
 node_count=1,
)

worker_node_types = [Resources(
 machine_type="n1-standard-16",
 accelerator_type="NVIDIA_TESLA_T4",
 accelerator_count=1,
 autoscaling_spec=autoscaling_spec,
)]

# Create the Ray cluster on Gemini Enterprise Agent Platform
CLUSTER_RESOURCE_NAME = vertex_ray.create_ray_cluster(
head_node_type=head_node_type,
worker_node_types=worker_node_types,
...
)
```

### 控制台

根據 [OSS Ray 最佳做法](https://docs.ray.io/en/latest/cluster/vms/user-guides/large-cluster-best-practices.html#configuring-the-head-node)建議，系統會強制將 Ray 頭節點的邏輯 CPU 數量設為 0，以避免在頭節點上執行任何工作負載。

1. 在 Google Cloud 控制台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray on Agent Platform 頁面](https://console.cloud.google.com/vertex-ai/ray)
2. 按一下**建立叢集**，開啟**建立叢集**面板。

3. 針對**建立叢集**面板中的每個步驟，檢查或取代預設的叢集資訊。按一下**繼續**完成每個步驟：

   1. 在**名稱與區域**中，指定**名稱**並為叢集選擇位置。
   2. 在**運算設定**中，指定 Ray 叢集在頭節點上的設定，包括機器類型、加速器類型與數量、磁碟類型與大小，以及副本數。您可以選擇新增自訂映像 URI，指定自訂容器映像，以新增預設容器映像未提供的 Python 相依套件。請參閱[自訂映像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#custom-image)。

      在**進階選項**下方，您可以：
      - 指定自己的加密金鑰。
      - 指定[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。
      - 如果您在訓練期間不需要監控工作負載的資源統計資料，請停用指標收集。
   3. 如要建立具有自動調整規模工作站集區的叢集，請為工作站集區的最大副本數提供一個值。
      ![自動調整規模的運算設定](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/rov-compute-settings.png)

4. 按一下**建立**。

## 手動調整規模

隨著 Ray 叢集上的工作負載激增或減少，請手動調整副本數以符合需求。例如，如果您有多餘的容量，請縮減工作站集區以節省成本。

### VPC 對等互連的限制

調整叢集規模時，您只能變更現有工作站集區中的副本數。例如，您無法在叢集中新增或移除工作站集區，也無法變更工作站集區的機器類型。此外，工作站集區的副本數不得低於 1。

如果您使用 VPC 對等互連來連線至叢集，節點數量上限會受到限制。節點數量上限取決於建立叢集時叢集擁有的節點數。詳情請參閱[節點數量上限計算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/scale-clusters.md.txt#calc)。這個上限不僅包含工作站集區，也包含頭節點。如果您使用預設網路設定，節點數不得超過[建立叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt)文件中所述的上限。

### 子網路配置最佳做法

在 Gemini Enterprise Agent Platform 上使用私人服務存取 (PSA) 部署 Ray 時，務必確保為 PSA 連線保留的 IP 位址範圍夠大且連續，以容納叢集可能擴充到的最大節點數。如果為 PSA 連線保留的 IP 範圍太小或零散，可能會發生 IP 耗盡的情況，導致部署失敗。

另一種做法是，建議您使用 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#use-psc-i-egress)部署 Ray on Agent Platform，這麼做可將 IP 耗用量降低至 /28 子網路。

#### 私人服務存取監控

最佳做法是使用 [Network Analyzer](https://docs.cloud.google.com/network-intelligence-center/docs/network-analyzer/overview.md.txt)，這是 Google Cloud Network Intelligence Center 中的診斷工具，可自動監控您的虛擬私人雲端 (VPC) 網路設定，偵測設定錯誤與次佳設定。Network Analyzer 會持續運作，主動執行測試並產生洞察，協助您在網路問題影響服務可用性之前加以識別、診斷與解決。

Network Analyzer 具備監控用於私人服務存取 (PSA) 的子網路，並提供與其相關的特定洞察。這是管理 Cloud SQL、Memorystore 與 Agent Platform 等使用 PSA 的服務時的重要功能。

Network Analyzer 監控 PSA 子網路的主要方式，是針對已配置的範圍提供 IP 位址使用率洞察。

- PSA 範圍使用率：Network Analyzer 會主動追蹤您為 PSA 配置的專用 CIDR 區塊內的 IP 位址配置百分比。這一點很重要，因為當您建立代管服務（例如 Agent Platform）時，Google 會建立服務供應商 VPC 及其中的子網路，並從您配置的區塊中取得 IP 範圍。

- 主動警示：如果 PSA 配置範圍的 IP 位址使用率超過特定閾值（例如 75%），Network Analyzer 會產生警告洞察。這會主動提醒您注意潛在的容量問題，讓您有時間在新服務資源的可用位址耗盡之前擴充已配置的 IP 範圍。

#### 私人服務存取子網路更新

對於 Ray on Agent Platform 部署，Google 建議為 PSA 連線配置 /16 或 /17 CIDR 區塊。這可提供夠大且連續的 IP 位址區塊，以支援大幅擴充，分別可容納多達 65,536 或 32,768 個不重複的 IP 位址。這有助於防止 IP 耗盡，即使是大型 Ray 叢集也不例外。

如果您用完已配置的 IP 位址空間，Google Cloud 會傳回下列錯誤：

**Failed to create subnetwork. Couldn't find free blocks in allocated IP ranges.**

建議您[擴充目前的子網路範圍，或配置可容納未來成長的範圍](https://docs.cloud.google.com/vpc/docs/configure-private-services-access.md.txt#modify-ip-range)。

#### 節點數量上限計算

如果您使用私人服務存取 (VPC 對等互連) 連線至節點，請使用下列公式檢查是否未超過節點數量上限 (`M`)，假設 `f(x) = min(29, (32 - ceiling(log2(x)))`：

- `f(2 * M) = f(2 * N)`
- `f(64 * M) = f(64 * N)`
- `f(max(32, 16 + M)) = f(max(32, 16 + N))`

Ray on Agent Platform 叢集中可擴充到的節點總數上限 (`M`)，取決於您最初設定的節點總數 (`N`)。建立 Ray on Agent Platform 叢集後，您可以將節點總數調整為 `P` 到 `M` 之間（含兩端）的任何數量，其中 `P` 是叢集中的集區數量。

叢集的初始節點總數與擴充目標數量必須位於相同的顏色區塊中。

![圖表顯示初始節點數與擴充後節點數之間的關係](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/number-of-nodes.png)

### 更新副本數

使用 Google Cloud 控制台或 Agent Platform Python SDK 更新工作站集區的副本數。如果您的叢集包含多個工作站集區，您可以在單一請求中個別變更每個集區的副本數。

### Ray on Agent Platform SDK

```python
import vertexai
import vertex_ray

vertexai.init()
cluster = vertex_ray.get_ray_cluster("CLUSTER_NAME")

# Get the resource name.
cluster_resource_name = cluster.cluster_resource_name

# Create the new worker pools
new_worker_node_types = []
for worker_node_type in cluster.worker_node_types:
 worker_node_type.node_count = REPLICA_COUNT # new worker pool size
 new_worker_node_types.append(worker_node_type)

# Make update call
updated_cluster_resource_name = vertex_ray.update_ray_cluster(
 cluster_resource_name=cluster_resource_name,
 worker_node_types=new_worker_node_types,
)
```

### 控制台

1. 在 Google Cloud 控制台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray on Agent Platform 頁面](https://console.cloud.google.com/vertex-ai/ray)
2. 從叢集清單中，按一下要修改的叢集。

3. 在**叢集詳細資料**頁面中，按一下**編輯叢集**。

4. 在**編輯叢集**窗格中，選取要更新的工作站集區，然後修改副本數。

5. 按一下**更新**。

   等待幾分鐘讓叢集更新。更新完成後，您可以在**叢集詳細資料**頁面中看到更新後的副本數。
6. 按一下**建立**。
