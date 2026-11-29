---
title: "訓練叢集總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview"
lastmod: "2026-11-20T00:24:58+00:00"
---

如果您有興趣使用 Gemini Enterprise Agent Platform 上的 Managed Training Clusters，請聯絡您的業務代表以取得存取權。

Gemini Enterprise Agent Platform 上的 Managed Training Clusters 是 Google Cloud 提供的服務，旨在簡化並加速規模最大、最複雜的 AI/ML 工作負載。它專為解決大規模訓練中的挑戰而設計，例如複雜的叢集設定、框架最佳化、處理硬體故障，以及整合各自獨立的工具組。

## 主要價值主張與功能

Managed Training Clusters 提供數項核心優點：

- **開放原始碼 Slurm 使用者體驗與叢集透明度**：
  Managed Training Clusters 提供熟悉且彈性的工具，可透過開放原始碼 Slurm 使用者體驗啟動及管理工作。Slurm 是業界標準，以最佳化的 GPU 排程、自動容錯，以及簡化的平行工作啟動而聞名。

- **自動化叢集設定與配置**：
  Managed Training Clusters 會自動設定與配置叢集，目標是讓您在數小時內從預訂轉換為正式訓練。使用者可以使用 Google Cloud 控制台（使用參考架構或逐步設定）或透過使用 JSON 檔案的 API 呼叫來建立叢集。

- **預先設定的資料科學配方與工作流程**：
  Managed Training Clusters 包含專為熱門使用案例（例如 Llama 與 Gemma 模型）打造的專用工具與最佳化訓練配方，可協助您快速開始訓練，涵蓋預先訓練、SFT（監督式微調）與強化學習 (RL)。這些配方已針對 Google Cloud 基礎架構上的高效能預先設定，展現出顯著的效能提升。

- **硬體彈性與高可用性**：
  Managed Training Clusters 在設計上具備硬體彈性，可提升叢集的正常運作時間。它會自動解決硬體問題，偵測並分類各種故障模式（例如正確性檢查、速度檢查、錯誤更正碼 (ECC) 錯誤、NVIDIA Data Center GPU Manager (DCGM) 檢查、磁碟空間容量），並觸發修復動作，例如重新啟動、重新建立映像檔或更換故障節點，以及從檢查點繼續執行。這有助於減輕大規模訓練中因工作中斷與硬體故障而導致的成本大幅增加與延遲。

- **架構與元件** ：
  Managed Training Clusters 執行於支援 GPU 與 CPU 的 [Compute Engine 基礎架構](https://docs.cloud.google.com/kubernetes-engine/distributed-cloud/bare-metal/docs/try/admin-user-gce-vms)上。它利用代管 Slurm 協調器來部署及管理運算節點，包括登入節點與工作節點。此服務會與其他 Google Cloud 服務整合，例如網路與儲存空間。

- **MLOps 與可觀測性**：與 Agent Platform MLOps 工具整合，例如 Gemini Enterprise Agent Platform Model Registry，可自動註冊、追蹤及管理受訓工作流程的版本，以及 Gemini Enterprise Agent Platform Inference，可透過自動調整規模與自動化指標進行部署。Managed Training Clusters 也具備與 Vertex AI TensorBoard 的自動可觀測性整合功能，可將訓練流程視覺化、追蹤指標，並及早發現問題。

訓練叢集可以使用 Gemini Enterprise Agent Platform 訓練叢集 API 來建立、擷取、列出、更新及刪除。您也可以在 Google Cloud 控制台中[查看您的叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt)，控制台會為叢集新增 Cloud Monitoring 資訊主頁。建立叢集後，使用者可以登入節點、執行基本 Slurm 指令（例如 `sinfo`、`sbatch`），以及執行 GPU 相關工作負載（例如 `nvidia-smi`）來驗證其功能。[Slurm Job API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-clusters-slurm.md.txt) 可讓您直接透過 Agent Platform API 管理 Slurm 工作。

Managed Training Clusters 提供 API，可使用針對 Llama 與 Gemma 等模型的最佳化配方啟動**預先建置的 LLM 工作**，支援預先訓練以及從檢查點繼續進行預先訓練。您可以登入登入節點並檢查輸出檔案與 Slurm 指令（例如 `squeue`）來監控工作。

## 術語

本節提供瞭解並有效運用 Managed Training Clusters 所需的關鍵術語與概念定義。這些術語涵蓋核心服務元件、架構考量、整合的儲存技術，以及支撐訓練環境的基本機器學習 (ML) 與 MLOps 概念。

### 核心服務概念


##### **node**

- 叢集內的單一虛擬機器 (Compute Engine 執行個體)。在代管訓練保留叢集的脈絡中，節點是指做為叢集內單一運算單元的個別虛擬機器 (VM)。您可以將其想像成專用工作機器之一，負責執行整體訓練工作的一部分。每個節點都配備了特定的資源，例如 CPU、記憶體與加速器（例如 A3 或 A4 GPU），而且它們會以協調的方式共同運作，以處理大規模分散式訓練工作。

##### **login node**

- 登入節點是使用者存取叢集、提交工作及管理檔案的主要進入點。詳情請參閱[什麼是高效能運算？](https://cloud.google.com/discover/what-is-high-performance-computing)。

##### **partition**

- 在 Slurm 中，節點的邏輯分組，通常用於區隔具有不同硬體設定的節點。

##### **recipe**

- 在代管訓練的脈絡中，配方是一個全面且可重複使用的套件，內含執行特定大規模訓練工作負載所需的一切。

##### **Slurm cluster**

- 由 Slurm 管理的 Compute Engine 執行個體集合，包含一個登入節點與多個設定為執行訓練工作的工作節點。詳情請參閱 [Slurm 工作負載管理員](https://slurm.schedmd.com/overview.html)。

##### **worker node**

- 工作節點是指叢集內負責執行工作或執行運算的個別機器或運算執行個體。在 Kubernetes 或 Ray 叢集等系統中，節點是基本的運算單元。詳情請參閱[什麼是高效能運算 (HPC)？](https://cloud.google.com/discover/what-is-high-performance-computing)。

<br />

### 架構與網路


##### **consumer VPC network**

- 消費者 VPC 網路是指可私下存取另一個 VPC（稱為生產者 VPC）中代管服務的 Google Cloud Virtual Private Cloud (VPC)。詳情請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect#producers-and-consumers)。

##### **Maximum transmission unit (MTU)**

- 網路連線裝置可傳輸的資料封包最大大小。較大的 MTU 大小（巨型訊框）可改善特定工作負載的網路效能。詳情請參閱[最大傳輸單元](https://cloud.google.com/vpc/docs/mtu)。

##### **private services access**

- 私人服務存取是指您的 Virtual Private Cloud (VPC) 網路與 Google 或第三方服務供應商擁有的網路之間的私人連線。它可讓您 VPC 網路中的虛擬機器 (VM) 執行個體使用內部 IP 位址與這些服務通訊，避免暴露於公開網際網路。詳情請參閱[私人服務存取](https://cloud.google.com/vpc/docs/private-services-access)。

##### **VPC Network Peering**

- 可讓兩個 VPC 網路私下通訊的網路連線。在代管訓練保留叢集的脈絡中，VPC Network Peering 是整合必要服務的關鍵元件。例如，這是將叢集的 VPC 連線至 Filestore 執行個體的必要方法，而 Filestore 執行個體可為叢集中的所有節點提供必要的共用 `/home` 目錄。

##### **zone**

- Google Cloud 區域內的特定部署區域。在代管訓練保留叢集的脈絡中，為獲得最佳效能，服務的所有元件（叢集、Filestore 與 Managed Lustre 執行個體）都應建立在同一個區域中。

<br />

### 整合儲存技術


##### **Cloud Storage Fuse**

- 開放原始碼 FUSE 轉接器，可讓您將 Cloud Storage 值區掛接為 Linux 或 macOS 系統上的檔案系統。詳情請參閱 [Cloud Storage Fuse](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview)。

##### **Filestore**

- Google Cloud 提供的全代管高效能檔案儲存服務，常用於需要共用檔案系統的應用程式。詳情請參閱 [Filestore 總覽](https://cloud.google.com/filestore/docs/overview)。

##### **Managed Lustre**

- 專為高效能運算設計的平行分散式檔案系統。Google Cloud 的 Managed Lustre 為要求嚴苛的工作負載提供高輸送量檔案系統。詳情請參閱 [Managed Lustre 總覽](https://cloud.google.com/managed-lustre/docs/overview)。

##### **performance tier**

- Managed Lustre 執行個體的設定，可定義其輸送量速度（以每 TiB 的 MBps 為單位），並影響其最小與最大容量。

<br />

### 主要 ML 與 MLOps 概念


##### **checkpoint**

- 擷取模型參數在訓練期間或訓練完成後狀態的資料。例如，在訓練期間，您可以：1. 停止訓練，可能是刻意停止，也可能是因為發生特定錯誤。2. 擷取檢查點。3. 稍後重新載入檢查點，可能是在不同的硬體上。4. 重新開始訓練。在 Gemini 中，檢查點是指根據特定資料集訓練的特定版本 Gemini 模型。

##### **Supervised fine-tuning (SFT)**

- 一種機器學習技術，會在較小且已標示的資料集上進一步訓練預先訓練的模型，使其適應特定工作。

##### **Vertex AI Inference**

- Vertex AI 服務，可讓您使用經過訓練的機器學習 (ML) 模型，根據新的未見資料進行推論。Vertex AI 提供部署模型以進行推論的服務。詳情請參閱[從自訂訓練模型取得推論](https://cloud.google.com/vertex-ai/docs/predictions/get-predictions)。

##### **Vertex AI Model Registry**

- Vertex AI Model Registry 是集中存放庫，可讓您管理 ML 模型的生命週期。透過 Vertex AI Model Registry，您可以總覽模型，以便更妥善地整理、追蹤及訓練新版本。當您有想要部署的模型版本時，可以直接從登錄檔將其指派給端點，或使用別名將模型部署至端點。詳情請參閱 [Vertex AI Model Registry 簡介](https://cloud.google.com/vertex-ai/docs/model-registry/introduction)。

##### **Vertex AI TensorBoard**

- Vertex AI TensorBoard 是 Google Cloud 上代管且可擴充的服務，可讓資料科學家與 ML 工程師使用熟悉的開放原始碼 TensorBoard 介面，將機器學習實驗視覺化、對模型訓練進行除錯，以及追蹤效能指標。它可與 Vertex AI Training 及其他服務無縫整合，為實驗資料提供持久性儲存空間，並支援協同分析模型開發。詳情請參閱 [Vertex AI TensorBoard 簡介](https://cloud.google.com/vertex-ai/docs/experiments/tensorboard-introduction)。

<br />
