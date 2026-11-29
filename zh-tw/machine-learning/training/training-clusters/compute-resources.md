---
title: "運算資源"
original_title: "Compute Resources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/compute-resources"
lastmod: "2026-11-20T00:25:16+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

Gemini Enterprise Agent Platform 訓練叢集支援多種機器類型，以因應不同的工作負載。您可以在設定叢集節點集區時，從下列選項中選擇。

## 加速器最佳化機器類型

| 機器類型 | GPU | 每個節點的 GPU 數量 |
|---|---|---|
| `a4x-highgpu-4g` | NVIDIA GB200 | 4 |
| `a4-highgpu-8g` | NVIDIA B200 | 8 |
| `a3-ultragpu-8g` | NVIDIA H200 | 8 |
| `a3-megagpu-8g` | NVIDIA H100 | 8 |
| `a3-highgpu-8g` | NVIDIA H100 | 8 |
| `g4-standard-48` | NVIDIA RTX PRO 6000 Blackwell | 1 |
| `g4-standard-96` | NVIDIA RTX PRO 6000 Blackwell | 2 |
| `g4-standard-192` | NVIDIA RTX PRO 6000 Blackwell | 4 |
| `g4-standard-384` | NVIDIA RTX PRO 6000 Blackwell | 8 |

> [!NOTE]
> **注意：**`a3-highgpu-8g` 機器類型除了需要授予 Gemini Enterprise Agent Platform 訓練叢集存取權的允許清單之外，還需要另外申請加入允許清單。若要申請存取 A3 High，請聯絡您的業務代表。

## CPU 與 HPC 機器類型

| 機器類型 | 說明 |
|---|---|
| N2 系列：`n2-standard-*`、`n2-highmem-*`、`n2-highcpu-*` | 適用於資料預先處理、工作協調及其他不需要加速器的工作的通用節點。N2 也支援做為 Slurm 登入節點。 |
| N4 系列：`n4-standard-*`、`n4-highmem-*`、`n4-highcpu-*` | 適用於與 N2 相同工作負載的通用節點。您也可以將 N4 用於 Slurm 登入節點。N4 僅支援 Hyperdisk Balanced（`hyperdisk-balanced`）開機磁碟。若您未設定 `boot_disk.boot_disk_type`，系統會使用 `hyperdisk-balanced`。 |
| N4D 系列：`n4d-standard-*`、`n4d-highmem-*`、`n4d-highcpu-*` | 適用於與 N2 相同工作負載的通用 AMD EPYC 節點。N4D 也支援做為 Slurm 登入節點。N4D 僅支援 Google Cloud Hyperdisk Balanced（`hyperdisk-balanced`）開機磁碟；若未設定 `boot_disk.boot_disk_type`，這是預設值。 |
| C4 系列：`c4-standard-*`、`c4-highmem-*`、`c4-highcpu-*` | 適用於運算密集型預先處理、協調與 CPU 工作負載的通用節點。C4 也支援做為 Slurm 登入節點。C4 僅支援 Google Cloud Hyperdisk Balanced（`hyperdisk-balanced`）開機磁碟；若未設定 `boot_disk.boot_disk_type`，這是預設值。不支援 `-lssd` 與 `-metal` 變體。 |
| C4D 系列：`c4d-standard-*`、`c4d-highmem-*`、`c4d-highcpu-*` | 適用於運算密集型預先處理、協調與 CPU 工作負載的通用 AMD EPYC 節點。C4D 僅支援 Google Cloud Hyperdisk Balanced（`hyperdisk-balanced`）開機磁碟；若未設定 `boot_disk.boot_disk_type`，這是預設值。不支援 `-lssd` 與 `-metal` 變體。 |
| C4A 系列：`c4a-standard-*`、`c4a-highmem-*`、`c4a-highcpu-*` | Arm 架構（Axion）節點，僅支援做為 Slurm 登入節點，且僅適用於運算節點集區同樣為 Arm 架構的叢集。不支援 `-lssd` 與 `-metal` 變體。 |
| H4D 系列：`h4d-standard-*`、`h4d-highmem-*` | 具備 RDMA 網路功能的 HPC 最佳化節點，適用於緊密耦合的模擬與預先處理工作負載。 |

### C4A 登入節點

C4A 登入節點為 Arm 架構，僅支援用於每個運算節點集區同樣為 Arm 架構的叢集，例如
[A4X](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/compute-resources.md.txt#a4x-machine-type)。將 C4A 登入節點與 x86 運算節點集區（例如 N2 或 A3）配對的叢集，會在建立時遭到拒絕。

由於登入節點與運算節點共用相同的架構，您在登入節點上建置的二進位檔與容器映像檔，可以在您提交工作的運算節點上執行。

C4A 僅支援 `hyperdisk-balanced` 開機磁碟，這是預設值。

## A4X 機器類型

Gemini Enterprise Agent Platform 訓練叢集支援
[A4X 加速器最佳化機器類型](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines.md.txt#a4x-machine-type)
（a4x-highgpu-4g），這是以
[NVIDIA GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/)
機架級架構為基礎的百萬兆級運算平台。

### 架構比較

下表概述 A4X 系列與其他加速器最佳化系列之間的基本硬體差異。

| 功能 | A4X（a4x-highgpu-4g） | A3 / A4H |
|---|---|---|
| **CPU 架構** | ARM | X86 |
| **GPU 數量** | 每個節點 4 個 GPU | 每個節點 8 個 GPU |
| **預留類型** | 全容量模式 | 受管模式 |
| **放置政策** | 嚴格（緊密） | 彈性 |

### A4X 特定指引

- 您的 A4X 節點集區 VM 數量必須是 18 的倍數（例如 18、36、54）。這是必要條件，因為 A4X 容量是以固定的 18 節點區塊（稱為 NVLink 網域）來佈建，無法共用。這些網域受嚴格的緊密放置政策約束，任何部分配置的區塊都無法供其他叢集使用。
- 由於 A4X 節點採用 ARM 架構，您必須對訓練工作負載做出兩項關鍵變更：
  - 使用 ARM 相容映像檔：所有訓練工作都必須使用針對 ARM 架構建置的容器映像檔。
  - 配合 4 個 GPU 進行調整：您的分散式訓練邏輯必須更新，才能正確辨識並使用每個 A4X 節點上可用的 4 個 GPU。
- 主機故障回報程序與停機時間：當您將主機回報為故障時，請注意以下復原程序：
  - 無備用容量：系統不會使用備用節點集區來即時更換節點。
  - 以修復為基礎的復原：節點會持續無法使用，直到底層實體主機修復完成。
  - 延長的停機時間：這項修復程序通常需要 3 到 14 天。

## 容量佈建

選擇合適的佈建模式，對於平衡成本、速度與資源可用性至關重要。請參閱下列佈建選項：

- `RESERVATION`：從您預先建立的特定 Compute Engine 預留中配置節點。這個模式可確保容量，是高需求資源的建議選擇。

- `FLEX_START`：使用動態工作負載排程器將工作排入佇列。只要請求的運算資源一有空缺，工作便會自動開始，讓您享有彈性的開始時間，無須預留。

- `SPOT`：使用 Spot VM 佈建節點集區。這是最具成本效益的選項，但僅適用於具備容錯能力、能夠處理中斷的工作負載，因為 VM 可能隨時遭到搶占。

- `ON_DEMAND`：這是僅使用 CPU 的節點集區的預設選項，最適合不稀缺的機器類型。它提供標準 VM 執行個體，採用可預測的隨用隨付定價。

請依下列指引做出選擇：

- 對於高需求 GPU 資源（例如 A3 與 A4）：強烈建議使用 `RESERVATION` 模式。這可確保您擁有執行關鍵訓練工作所需的專用容量。

- 對於突發性或彈性的工作負載：可考慮 `FLEX_START` 或 `SPOT`。`FLEX_START` 會將工作排入佇列，直到資源可用為止；而 `SPOT` 則可為能夠處理搶占的容錯工作大幅節省成本。

- 對於供應充足的機器類型：`ON_DEMAND` 模式是首選。請將它用於不稀缺的機器類型，且無須立即取得資源的情況。

## 使用共用預留（選用）

如果您想使用共用預留而非本機預留，在建立叢集之前，還有一些額外的步驟要完成。

在使用共用預留搭配 Gemini Enterprise Agent Platform 訓練叢集之前，請務必先手動建立一個使用該共用預留的 VM，確認共用預留可以正常運作。若 VM 建立成功，請繼續進行下一步。
在叢集建立設定中，請使用下列格式的預留名稱：
`projects/RESERVATION_HOST_PROJECT_ID/zones/RESERVATION_ZONE/reservations/RESERVATION_NAME`。

## 後續步驟

選定訓練叢集的運算與佈建選項後，您就可以建立叢集並在其上執行工作負載。

- 建立 Compute Engine 預留：`RESERVATION` 模式用於配置 GPU 等高需求資源。瞭解如何在 Compute Engine 中建立新的預留，以取得所需資源的專用存取權。
  - [瞭解如何建立預留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt)
- 建立您的訓練叢集：依照逐步指南，運用您學到的設定，使用 Agent Platform API 或 `gcloud` 建立您的第一個持續性訓練叢集。
  - [瞭解如何建立訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt)
- 將訓練工作提交至叢集：叢集啟用後，下一步就是執行工作負載。提交以持續性叢集為執行目標的 `CustomJob`。
  - [瞭解如何在訓練叢集上執行工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)
- 調整程式碼以進行分散式訓練：若要充分利用多節點叢集，請將您的訓練程式碼調整為分散式環境。
  - [瞭解 Gemini Enterprise Agent Platform 上的分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)
