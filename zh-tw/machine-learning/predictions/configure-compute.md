---
title: "設定運算資源"
original_title: "Configure compute"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute"
lastmod: "2026-12-04T00:47:42+00:00"
---

Agent Platform 會分配 *節點* 來處理線上與批次推論。當您[將自訂訓練模型或 AutoML 模型部署至 `Endpoint` 資源以提供線上推論服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console)，或[請求批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)時，可以自訂推論服務為這些節點使用的虛擬機器類型。您也可以選擇性地將推論節點設定為使用 GPU。

*機器類型*在以下幾個方面有所不同：

- 每個節點的虛擬 CPU (vCPU) 數量
- 每個節點的記憶體容量
- [定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)

選取運算資源較多的機器類型，可以用較低的延遲提供推論服務，或同時處理更多推論請求。

## 管理成本與可用性

為協助管理成本或確保 VM 資源的可用性，Agent Platform 提供下列方式：

- 為協助確保您只為所需的運算資源付費，您可以使用 Vertex AI Inference 自動擴縮。詳情請參閱[為 Vertex AI Inference 擴縮推論節點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling.md.txt)。

- 為確保推論工作需要時能取得 VM 資源，您可以使用 Compute Engine 預留資源。預留資源能高度確保取得 Compute Engine 資源的容量。詳情請參閱[搭配推論使用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt)。

- 為降低執行推論工作的成本，您可以使用 Spot VM。Spot VM 是 Compute Engine 多餘容量的虛擬機器 (VM) 執行個體。Spot VM 有大幅折扣，但 Compute Engine 可能會隨時搶先停止或刪除 Spot VM 以回收容量。詳情請參閱[搭配推論使用 Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-spot-vms.md.txt)。

## 在何處指定運算資源

您可以在部署模型以進行線上推論時，或在建立批次推論工作時，設定機器類型與加速器設定。

### 線上推論

如果您想使用自訂訓練模型或 AutoML 表格模型來提供線上推論服務，必須在將 `Model` 資源以 `DeployedModel` 部署至 `Endpoint` 時指定機器類型。至於其他類型的 AutoML 模型，Agent Platform 會自動設定機器類型。

請在 [`DeployedModel` 的 `dedicatedResources.machineSpec` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#deployedmodel)中指定機器類型（以及選用的 GPU 設定）。

瞭解如何部署每種模型類型：

- [在 Google Cloud 控制台中部署 AutoML 表格模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)
- [在 Google Cloud 控制台中部署自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving.md.txt#create-endpoint)
- [使用用戶端程式庫部署自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)

### 批次推論

如果您想從自訂訓練模型或 AutoML 表格模型取得批次推論，必須在[建立 `BatchPredictionJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions)時指定機器類型。請在 [`BatchPredictionJob` 的 `dedicatedResources.machineSpec` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs)中指定機器類型（以及選用的 GPU 設定）。

## 機器類型

下表比較了可用於提供自訂訓練模型與 AutoML 表格模型推論服務的機器類型。

如要瞭解 TPU 加速器類型的相關資訊，請參閱[將模型部署至 Cloud TPU VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu.md.txt)。

### 機器類型：CPU

### E2 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `e2-standard-2` | 2 | 8 |
| `e2-standard-4` | 4 | 16 |
| `e2-standard-8` | 8 | 32 |
| `e2-standard-16` | 16 | 64 |
| `e2-standard-32` | 32 | 128 |
| `e2-highmem-2` | 2 | 16 |
| `e2-highmem-4` | 4 | 32 |
| `e2-highmem-8` | 8 | 64 |
| `e2-highmem-16` | 16 | 128 |
| `e2-highcpu-2` | 2 | 2 |
| `e2-highcpu-4` | 4 | 4 |
| `e2-highcpu-8` | 8 | 8 |
| `e2-highcpu-16` | 16 | 16 |
| `e2-highcpu-32` | 32 | 32 |

### N1 系列

> [!NOTE]
> **注意：**在 `me-west1` 區域中，N1 系列機器類型只有在搭配 NVIDIA Tesla T4 GPU 加速器時，才支援線上與自訂預測。在 `me-west1` 中使用僅有 CPU 的 N1 機器類型不受支援。

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `n1-standard-2` | 2 | 7.5 |
| `n1-standard-4` | 4 | 15 |
| `n1-standard-8` | 8 | 30 |
| `n1-standard-16` | 16 | 60 |
| `n1-standard-32` | 32 | 120 |
| `n1-highmem-2` | 2 | 13 |
| `n1-highmem-4` | 4 | 26 |
| `n1-highmem-8` | 8 | 52 |
| `n1-highmem-16` | 16 | 104 |
| `n1-highmem-32` | 32 | 208 |
| `n1-highcpu-4` | 4 | 3.6 |
| `n1-highcpu-8` | 8 | 7.2 |
| `n1-highcpu-16` | 16 | 14.4 |
| `n1-highcpu-32` | 32 | 28.8 |

### N2 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `n2-standard-2` | 2 | 8 |
| `n2-standard-4` | 4 | 16 |
| `n2-standard-8` | 8 | 32 |
| `n2-standard-16` | 16 | 64 |
| `n2-standard-32` | 32 | 128 |
| `n2-standard-48` | 48 | 192 |
| `n2-standard-64` | 64 | 256 |
| `n2-standard-80` | 80 | 320 |
| `n2-standard-96` | 96 | 384 |
| `n2-standard-128` | 128 | 512 |
| `n2-highmem-2` | 2 | 16 |
| `n2-highmem-4` | 4 | 32 |
| `n2-highmem-8` | 8 | 64 |
| `n2-highmem-16` | 16 | 128 |
| `n2-highmem-32` | 32 | 256 |
| `n2-highmem-48` | 48 | 384 |
| `n2-highmem-64` | 64 | 512 |
| `n2-highmem-80` | 80 | 640 |
| `n2-highmem-96` | 96 | 768 |
| `n2-highmem-128` | 128 | 864 |
| `n2-highcpu-2` | 2 | 2 |
| `n2-highcpu-4` | 4 | 4 |
| `n2-highcpu-8` | 8 | 8 |
| `n2-highcpu-16` | 16 | 16 |
| `n2-highcpu-32` | 32 | 32 |
| `n2-highcpu-48` | 48 | 48 |
| `n2-highcpu-64` | 64 | 64 |
| `n2-highcpu-80` | 80 | 80 |
| `n2-highcpu-96` | 96 | 96 |

### N2D 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `n2d-standard-2` | 2 | 8 |
| `n2d-standard-4` | 4 | 16 |
| `n2d-standard-8` | 8 | 32 |
| `n2d-standard-16` | 16 | 64 |
| `n2d-standard-32` | 32 | 128 |
| `n2d-standard-48` | 48 | 192 |
| `n2d-standard-64` | 64 | 256 |
| `n2d-standard-80` | 80 | 320 |
| `n2d-standard-96` | 96 | 384 |
| `n2d-standard-128` | 128 | 512 |
| `n2d-standard-224` | 224 | 896 |
| `n2d-highmem-2` | 2 | 16 |
| `n2d-highmem-4` | 4 | 32 |
| `n2d-highmem-8` | 8 | 64 |
| `n2d-highmem-16` | 16 | 128 |
| `n2d-highmem-32` | 32 | 256 |
| `n2d-highmem-48` | 48 | 384 |
| `n2d-highmem-64` | 64 | 512 |
| `n2d-highmem-80` | 80 | 640 |
| `n2d-highmem-96` | 96 | 768 |
| `n2d-highcpu-2` | 2 | 2 |
| `n2d-highcpu-4` | 4 | 4 |
| `n2d-highcpu-8` | 8 | 8 |
| `n2d-highcpu-16` | 16 | 16 |
| `n2d-highcpu-32` | 32 | 32 |
| `n2d-highcpu-48` | 48 | 48 |
| `n2d-highcpu-64` | 64 | 64 |
| `n2d-highcpu-80` | 80 | 80 |
| `n2d-highcpu-96` | 96 | 96 |
| `n2d-highcpu-128` | 128 | 128 |
| `n2d-highcpu-224` | 224 | 224 |

### N4 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `n4-standard-8` | 8 | 32 |
| `n4-standard-16` | 16 | 64 |
| `n4-standard-32` | 32 | 128 |
| `n4-standard-48` | 48 | 192 |
| `n4-standard-64` | 64 | 256 |
| `n4-standard-80` | 80 | 320 |
| `n4-highcpu-8` | 8 | 16 |
| `n4-highcpu-16` | 16 | 32 |
| `n4-highcpu-32` | 32 | 64 |
| `n4-highcpu-48` | 48 | 96 |
| `n4-highcpu-64` | 64 | 128 |
| `n4-highcpu-80` | 80 | 160 |
| `n4-highmem-8` | 8 | 64 |
| `n4-highmem-16` | 16 | 128 |
| `n4-highmem-32` | 32 | 256 |
| `n4-highmem-48` | 48 | 384 |
| `n4-highmem-64` | 64 | 512 |
| `n4-highmem-80` | 80 | 640 |

### C2 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `c2-standard-4` | 4 | 16 |
| `c2-standard-8` | 8 | 32 |
| `c2-standard-16` | 16 | 64 |
| `c2-standard-30` | 30 | 120 |
| `c2-standard-60` | 60 | 240 |

### C2D 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `c2d-standard-2` | 2 | 8 |
| `c2d-standard-4` | 4 | 16 |
| `c2d-standard-8` | 8 | 32 |
| `c2d-standard-16` | 16 | 64 |
| `c2d-standard-32` | 32 | 128 |
| `c2d-standard-56` | 56 | 224 |
| `c2d-standard-112` | 112 | 448 |
| `c2d-highcpu-2` | 2 | 4 |
| `c2d-highcpu-4` | 4 | 8 |
| `c2d-highcpu-8` | 8 | 16 |
| `c2d-highcpu-16` | 16 | 32 |
| `c2d-highcpu-32` | 32 | 64 |
| `c2d-highcpu-56` | 56 | 112 |
| `c2d-highcpu-112` | 112 | 224 |
| `c2d-highmem-2` | 2 | 16 |
| `c2d-highmem-4` | 4 | 32 |
| `c2d-highmem-8` | 8 | 64 |
| `c2d-highmem-16` | 16 | 128 |
| `c2d-highmem-32` | 32 | 256 |
| `c2d-highmem-56` | 56 | 448 |
| `c2d-highmem-112` | 112 | 896 |

### C3 系列

| 名稱 | vCPU | 記憶體 (GB) |
|---|---|---|
| `c3-highcpu-4` | 4 | 8 |
| `c3-highcpu-8` | 8 | 16 |
| `c3-highcpu-22` | 22 | 44 |
| `c3-highcpu-44` | 44 | 88 |
| `c3-highcpu-88` | 88 | 176 |
| `c3-highcpu-176` | 176 | 352 |

### 機器類型：GPU

### A2 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA A100](https://docs.cloud.google.com/compute/docs/gpus.md.txt#a100-gpus)) |
|---|---|---|---|
| `a2-highgpu-1g` | 12 | 85 | 1 (A100 40GB) |
| `a2-highgpu-2g` | 24 | 170 | 2 (A100 40GB) |
| `a2-highgpu-4g` | 48 | 340 | 4 (A100 40GB) |
| `a2-highgpu-8g` | 96 | 680 | 8 (A100 40GB) |
| `a2-megagpu-16g` | 96 | 1360 | 16 (A100 40GB) |
| `a2-ultragpu-1g` | 12 | 170 | 1 (A100 80GB) |
| `a2-ultragpu-2g` | 24 | 340 | 2 (A100 80GB) |
| `a2-ultragpu-4g` | 48 | 680 | 4 (A100 80GB) |
| `a2-ultragpu-8g` | 96 | 1360 | 8 (A100 80GB) |

### A3 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA H100 or H200](https://docs.cloud.google.com/compute/docs/gpus.md.txt#a3-series)) |
|---|---|---|---|
| `a3-highgpu-1g` | 26 | 234 | 1 (H100 80GB) |
| `a3-highgpu-2g` | 52 | 468 | 2 (H100 80GB) |
| `a3-highgpu-4g` | 104 | 936 | 4 (H100 80GB) |
| `a3-highgpu-8g` | 208 | 1872 | 8 (H100 80GB) |
| `a3-edgegpu-8g` | 208 | 1872 | 8 (H100 80GB) |
| `a3-ultragpu-8g` | 224 | 2952 | 8 (H200 141GB) |

### A4 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA B200](https://docs.cloud.google.com/compute/docs/gpus.md.txt#b200-gpus)) |
|---|---|---|---|
| `a4-highgpu-8g` | 224 | 3,968 | 8 |

### A4X 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA GB200](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gb200-gpus)) |
|---|---|---|---|
| `a4x-highgpu-4g` | 140 | 884 | 4 |

### G2 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA L4](https://docs.cloud.google.com/compute/docs/gpus.md.txt#l4-gpus)) |
|---|---|---|---|
| `g2-standard-4` | 4 | 16 | 1 |
| `g2-standard-8` | 8 | 32 | 1 |
| `g2-standard-12` | 12 | 48 | 1 |
| `g2-standard-16` | 16 | 64 | 1 |
| `g2-standard-24` | 24 | 96 | 2 |
| `g2-standard-32` | 32 | 128 | 1 |
| `g2-standard-48` | 48 | 192 | 4 |
| `g2-standard-96` | 96 | 384 | 8 |

### G4 系列

| 名稱 | vCPU | 記憶體 (GB) | GPUs ([NVIDIA RTX PRO 6000](https://docs.cloud.google.com/compute/docs/gpus.md.txt#rtx-6000-gpus)) |
|---|---|---|---|
| `g4-standard-48` | 48 | 180 | 1 |
| `g4-standard-96` | 96 | 360 | 2 |
| `g4-standard-192` | 192 | 720 | 4 |
| `g4-standard-384` | 384 | 1440 | 8 |

請參閱[每種機器類型的定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。如要進一步瞭解這些機器類型的詳細規格，請參閱 [Compute Engine 機器類型文件](https://docs.cloud.google.com/compute/docs/machine-resource)。

### 找出理想的機器類型

下列指引可協助您為線上或批次推論工作負載決定最適合的機器類型。

#### 線上推論

如要為您的使用案例找出理想的機器類型，建議您在多種機器類型上載入模型，並測量延遲、成本、並行處理量與輸送量等特性。

其中一種方法是，在多種機器類型上執行[用於找出理想機器類型的範例筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/find_ideal_machine_type/find_ideal_machine_type.ipynb)，並比較結果以找出最適合您的機器類型。

Gemini Enterprise Agent Platform 會在每個複本上保留約 1 個 vCPU 來執行系統處理程序。也就是說，在單核心機器類型上執行筆記本，相當於使用 2 核心機器類型來提供推論服務。

在考量推論成本時，請記住，雖然較大的機器成本較高，但由於提供相同工作負載服務所需的複本較少，整體成本反而可能較低。這一點在 GPU 上特別明顯：GPU 每小時的成本通常較高，但既能提供較低的延遲，整體成本也可能較低。

#### 批次推論

詳情請參閱[選擇機器類型與複本數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt#choose_machine_type_and_replica_count)。

## 選用 GPU 加速器

> [!CAUTION]
> **注意：**[Gemini Enterprise Agent Platform 服務水準協議 (SLA)](https://cloud.google.com/vertex-ai/sla?e=48754805)不適用於 A4X 機器系列。

部分設定（例如 [A2 系列](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines.md.txt#a2-vms)與 [G2 系列](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines.md.txt#g2-vms)）內建固定數量的 GPU。

[A4X（`a4x-highgpu-4g`）](https://docs.cloud.google.com/compute/docs/accelerator-optimized-machines.md.txt#a4x-vms)系列要求的複本數量下限為 18。這款機器以機架為單位購買，最少為 18 台 VM。

其他設定（例如 N1 系列）可讓您選擇性地為每個推論節點加入 GPU 以加速推論。不過，在 `me-west1` 區域中，N1 系列機器類型只有在搭配 NVIDIA Tesla T4 GPU 加速器時才受支援。在 `me-west1` 中使用僅有 CPU 的 N1 機器類型不受支援。

> [!NOTE]
> **注意：**不建議將 GPU 用於 AutoML 表格模型。對於這類模型，GPU 無法帶來值得一提的效能提升。在 Google Cloud 控制台中部署 AutoML 模型時，不支援指定 GPU。

如要加入選用 GPU 加速器，您必須考量以下幾項需求：

- 只有當 `Model` 資源是以 [TensorFlow SavedModel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts) 為基礎，或您[使用自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)且該容器經設計可善用 GPU 時，才能使用 GPU。您無法將 GPU 用於 scikit-learn 或 XGBoost 模型。
- 每種 GPU 類型的可用性會因您為模型使用的區域而異。請參閱[哪些區域提供哪些類型的 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#accelerators)。
- 您的 `DeployedModel` 資源或 `BatchPredictionJob` 只能使用一種 GPU 類型，而且可加入的 GPU 數量會因您使用的機器類型而有所限制。下表說明了這些限制。

下表列出可用於線上推論的選用 GPU，以及每種 Compute Engine 機器類型可搭配使用的各類型 GPU 數量：

| 各機器類型適用的 GPU 數量 ||||||
| 機器類型 | [NVIDIA Tesla P100](https://docs.cloud.google.com/compute/docs/gpus.md.txt#p100-gpus) | [NVIDIA Tesla V100](https://docs.cloud.google.com/compute/docs/gpus.md.txt#v100-gpus) | [NVIDIA Tesla P4](https://docs.cloud.google.com/compute/docs/gpus.md.txt#p4-gpus) | [NVIDIA Tesla T4](https://docs.cloud.google.com/compute/docs/gpus.md.txt#t4-gpus) |
|---|---|---|---|---|---|
| `n1-standard-2` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-4` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-8` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-16` | 1, 2, 4 | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-standard-32` | 2, 4 | 4, 8 | 2, 4 | 2, 4 |
| `n1-highmem-2` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-4` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-8` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-16` | 1, 2, 4 | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highmem-32` | 2, 4 | 4, 8 | 2, 4 | 2, 4 |
| `n1-highcpu-2` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-4` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-8` | 1, 2, 4 | 1, 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-16` | 1, 2, 4 | 2, 4, 8 | 1, 2, 4 | 1, 2, 4 |
| `n1-highcpu-32` | 2, 4 | 4, 8 | 2, 4 | 2, 4 |

選用 GPU 會產生[額外費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

## 在單一 VM 上共同排程多個複本

為最佳化部署成本，您可以在配備多個 GPU 硬體加速器的單一 VM（例如配備 8 個 NVIDIA H100 GPU 的 `a3-highgpu-8g` VM）上部署同一個模型的多個複本。每個模型複本可以指派給一或多個 GPU。

對於較小的工作負載，您也可以使用 [NVIDIA 多執行個體 GPU (MIG)](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi.md.txt)，將單一 GPU 分割為多個較小的執行個體。這樣就能以低於單一 GPU 的層級指派資源，最大化每個加速器的使用率。如要進一步瞭解多執行個體 GPU，請參閱 [NVIDIA 多執行個體 GPU 使用者指南](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/index.html)。

這兩項功能都旨在為您的服務工作負載提供更有效率的資源使用率與更高的成本效益。

### 限制

這項功能有下列限制：

- 所有共同排程的模型複本必須是相同的模型版本。
- 不支援使用[部署資源集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt)在多個部署之間共用資源。

### 支援的機器類型

下列機器類型均受支援。請注意，對於只有一個 GPU 的機器類型，不需要共同排程。

| 機器類型 | 共同排程 | 共同排程 + MIG |
|---|---|---|
| a2-highgpu-1g | N/A | Yes |
| a2-highgpu-2g | Yes | Yes |
| a2-highgpu-4g | Yes | Yes |
| a2-highgpu-8g | Yes | Yes |
| a2-highgpu-16g | Yes | Yes |
| a2-ultragpu-1g | N/A | Yes |
| a2-ultragpu-2g | Yes | Yes |
| a2-ultragpu-4g | Yes | Yes |
| a2-ultragpu-8g | Yes | Yes |
| a3-edgegpu-8g | Yes | Yes |
| a3-highgpu-1g | N/A | Yes |
| a3-highgpu-2g | Yes | Yes |
| a3-highgpu-4g | Yes | Yes |
| a3-highgpu-8g | Yes | Yes |
| a3-megagpu-8g | Yes | Yes |
| a3-ultragpu-8g | Yes | Yes |
| a4-highgpu-8g | Yes | Yes |
| a4x-highgpu-8g | Yes | Yes |
| g4-standard-48 | N/A | Yes |
| g4-standard-96 | Yes | Yes |
| g4-standard-192 | Yes | Yes |
| g4-standard-384 | Yes | Yes |

### 必要條件

使用這項功能之前，請先參閱[使用 gcloud CLI 或 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。

### 部署模型複本

下列範例示範如何部署共同排程的模型複本。

> [!NOTE]
> **注意：**在這個預覽版中，NVIDIA MIG 支援 Agent Platform API 與 REST API，但不支援 Google Cloud CLI。

> [!NOTE]
> **注意：**啟用 MIG 時，您無法使用 GPU 共用功能，因為每個複本只能在單一 GPU 執行個體中使用 MIG。因此，指定 `gpu_partition_size` 時，必須將 `accelerator_count` 設為 1。

### gcloud

請使用下列 `gcloud` 指令，在 VM 上部署共同排程的模型複本：

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --machine-type=MACHINE_TYPE \
  --accelerator=type=ACC_TYPE,count=ACC_COUNT \
  --traffic-split=0=100
```

替換下列內容：

- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">MODEL_ID</var>：要部署之模型的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以將 `Model` 的顯示名稱用作 `DeployedModel` 的名稱。
- <var translate="no">MIN_REPLICA_COUNT</var>：這項部署的節點數量下限。節點數量可視推論負載需求增加或減少，最多為節點數量上限，且絕不少於這個節點數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：這項部署的節點數量上限。節點數量可視推論負載需求增加或減少，最多為這個節點數量，且絕不少於節點數量下限。。每部署 2 個複本就需要 1 台 VM。
- <var translate="no">MACHINE_TYPE</var>：這項部署要使用的 VM 類型。必須來自加速器最佳化系列。
- <var translate="no">ACC_TYPE</var>：GPU 加速器類型。應與 <var translate="no">MACHINE_TYPE</var> 相符。對於 `a3-highgpu-8g`，請使用 `nvidia-h100-80gb`。
- <var translate="no">ACC_COUNT</var>：每個複本可使用的 GPU 數量。必須至少為 1，且不得超過機器中的 GPU 總數。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">PROJECT_NUMBER</var>：專案編號。
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">MODEL_ID</var>：要部署之模型的 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以將 `Model` 的顯示名稱用作 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。這項部署中每個節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">ACC_TYPE</var>：GPU 加速器類型。應與 \`GPU_PARTITION_SIZE\` 相符。
- <var translate="no">GPU_PARTITION_SIZE</var>：GPU 分割區大小。例如 "1g.10gb"。
- <var translate="no">ACC_COUNT</var>：每個複本可使用的 GPU 數量。必須至少為 1，且不得超過機器中的 GPU 總數。
- <var translate="no">MIN_REPLICA_COUNT</var>：這項部署的節點數量下限。節點數量可視推論負載需求增加或減少，最多為節點數量上限，且絕不少於這個節點數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：這項部署的節點數量上限。節點數量可視推論負載需求增加或減少，最多為這個節點數量，且絕不少於節點數量下限。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT_NUMBER/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACC_TYPE",
        "gpuPartitionSize": "GPU_PARTITION_SIZE",
        "acceleratorCount": "ACC_COUNT""
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "autoscalingMetricSpecs": [
        {
          "metricName": "aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle",
          "target": 70
        }
      ]
    }
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell（Windows）


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
$headers = @{  }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

請使用下列 Python 指令，在 VM 上部署共同排程的模型複本。

```python
endpoint.deploy(
    model=<var>MODEL</var>,
    machine_type=MACHINE_TYPE,
    min_replica_count=MIN_REPLICA_COUNT,
    max_replica_count=MAX_REPLICA_COUNT,
    accelerator_type=ACC_TYPE,
    gpu_partition_size=GPU_PARTITION_SIZE,
    accelerator_count=ACC_COUNT
)
```

替換下列內容：

- <var translate="no">MODEL</var>：下列 [API 呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#aiplatform_deploy_model_custom_trained_model_sample-python_vertex_ai_sdk)傳回的模型物件：

  ```python
  model = aiplatform.Model(model_name=model_name)
  ```
- <var translate="no">MACHINE_TYPE</var>：這項部署要使用的 VM 類型。必須來自加速器最佳化系列。在預覽版中，僅支援 `a3-highgpu-8g`。

-
  <var translate="no">MIN_REPLICA_COUNT</var>：這項部署的節點數量下限。節點數量可視推論負載需求增加或減少，最多為節點數量上限，且絕不少於這個節點數量。

-
  <var translate="no">MAX_REPLICA_COUNT</var>：這項部署的節點數量上限。節點數量可視推論負載需求增加或減少，最多為這個節點數量，且絕不少於節點數量下限。

- <var translate="no">ACC_TYPE</var>：GPU 加速器類型。應與 <var translate="no">GPU_PARTITION_SIZE</var> 相符。

- <var translate="no">GPU_PARTITION_SIZE</var>：GPU 分割區大小。例如 `"1g.10gb"`。如要查看每種 GPU 類型支援的分割區大小完整清單，請參閱[多執行個體 GPU 分割區](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi.md.txt#multi-instance_gpu_partitions)。

- <var translate="no">ACC_COUNT</var>：每個複本可使用的 GPU 數量。必須至少為 1，且不得超過機器中的 GPU 總數。對於 `a3-highgpu-8g`，請指定 1 到 8 之間的數字。

### 監控 VM 使用量

請使用下列指示，在 Metrics Explorer 中監控已部署複本的實際機器數量。

1. 在 Google Cloud 控制台中，前往「**Metrics Explorer**」頁面。

   [前往 Metrics Explorer](https://console.cloud.google.com/projectselector/monitoring/metrics-explorer?supportedpurview=project,folder,organizationId)
2. 選取您要查看指標的專案。

3. 從「**指標**」下拉式選單中，按一下「**選取指標**」。

4. 在「**依資源或指標名稱篩選**」搜尋列中，輸入 `Gemini Enterprise Agent Platform Endpoint`。

5. 選取「**Agent Platform Endpoint \> Prediction**」指標類別。在「**使用中的指標**」下方，選取「**機器數量**」。

6. 按一下「**套用**」。

### 計費

計費是依據使用的 VM 數量，而非 GPU 數量。您可以[使用 Metrics Explorer 監控 VM 使用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#monitor-usage)。

### 高可用性

由於多個複本會共同排程在同一台 VM 上，在複本數量超過單一 VM 節點之前，Vertex AI Inference 無法將您的部署分散至多台 VM，進而分散至多個可用區。為了高可用性，Google 建議至少部署在兩個節點（VM）上。

## 後續步驟

- [在 Google Cloud 控制台中部署 AutoML 表格模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)
- [在 Google Cloud 控制台中部署自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/serving.md.txt#create-endpoint)
- [使用用戶端程式庫部署自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)
- [取得批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)