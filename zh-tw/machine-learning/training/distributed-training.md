---
title: "分散式訓練"
original_title: "Distributed training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training"
lastmod: "2026-11-20T00:25:16+00:00"
---

[影片](https://www.youtube.com/watch?v=rAGauhXYgw4)

本頁說明如何在 Agent Platform 上執行分散式訓練工作。

## 程式碼需求

請使用支援分散式訓練的 ML 架構。在訓練程式碼中，您可以使用
[`CLUSTER_SPEC` 或 `TF_CONFIG` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt#cluster-variables)，參照訓練叢集的特定部分。

## 訓練叢集的結構

如果您使用 Agent Platform 執行分散式訓練工作，請在一個 中指定
多部機器（節點）。訓練服務會為您指定的機器類型配置資源。您在特定節點上執行的
工作稱為一個 *replica* 。一組組態相同的複本稱為一個 。

訓練叢集中的每個複本在分散式訓練中都會被指派單一角色或任務。例如：

- **主要複本**：恰好有一個複本會被指定為 *primary replica*。此任務會管理其他複本，並回報整個工作的狀態。

- **工作站**：一或多個複本可能被指定為 *workers*。這些複本會依照您在工作設定中的指定，完成各自的工作部分。

- **參數伺服器**：如果您的 ML 架構支援，一或多個複本可能被指定為 *parameter servers*。這些複本會儲存模型參數，並協調工作站之間共用的模型狀態。

- **評估器**：如果您的 ML 架構支援，一或多個複本可能被指定為 *evaluators*。這些複本可用來評估您的模型。如果您使用 TensorFlow，請注意 TensorFlow 通常預期您最多使用一個評估器。

## 設定分散式訓練工作

您可以將任何 Gemini Enterprise Agent Platform 無伺服器訓練工作設定為分散式訓練工作，方法是定義多個工作站集區。您也可以在訓練管線或超參數調校工作中執行分散式訓練。

如要設定分散式訓練工作，請定義您的工作站集區清單（[`workerPoolSpecs[]`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#FIELDS.worker_pool_specs)），為每種任務類型指定一個 `WorkerPoolSpec`：

| `workerPoolSpecs[]` 中的位置 | 在叢集中執行的任務 |
|---|---|
| 第一個（`workerPoolSpecs[0]`） | 主要、chief、排程器或「master」 |
| 第二個（`workerPoolSpecs[1]`） | 次要、複本、工作站 |
| 第三個（`workerPoolSpecs[2]`） | 參數伺服器、Reduction Server |
| 第四個（`workerPoolSpecs[3]`） | 評估器 |

您必須指定一個主要複本，由其協調所有其他複本完成的工作。請僅將第一個工作站集區規格用於主要複本，並將其
[`replicaCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#WorkerPoolSpec.FIELDS.replica_count) 設為 `1`：

    {
      "workerPoolSpecs": [
         // `WorkerPoolSpec` for worker pool 0, primary replica, required
         {
           "machineSpec": {...},
           "replicaCount": 1,
           "diskSpec": {...},
           ...
         },
         // `WorkerPoolSpec` for worker pool 1, optional
         {},
         // `WorkerPoolSpec` for worker pool 2, optional
         {},
         // `WorkerPoolSpec` for worker pool 3, optional
         {}
       ]
       ...
    }

### 指定其他工作站集區

視您的 ML 架構而定，您可以為其他用途指定其他工作站集區。例如，如果您使用 TensorFlow，可以指定工作站集區來設定工作站複本、參數伺服器複本與評估器複本。

您在 `workerPoolSpecs[]` 清單中指定工作站集區的順序，會決定[工作站集區的類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt#worker-pool-types)。請為不想使用的工作站集區設定空值，以便在 `workerPoolSpecs[]` 清單中跳過它們，藉此指定您想使用的工作站集區。例如：

如果您想指定一個只有主要複本與參數伺服器工作站集區的工作，必須為工作站集區 1 設定空值：

    {
      "workerPoolSpecs": [
         // `WorkerPoolSpec` for worker pool 0, required
         {
           "machineSpec": {...},
           "replicaCount": 1,
           "diskSpec": {...},
           ...
         },
         // `WorkerPoolSpec` for worker pool 1, optional
         {},
         // `WorkerPoolSpec` for worker pool 2, optional
         {
           "machineSpec": {...},
           "replicaCount": 1,
           "diskSpec": {...},
           ...
         },
         // `WorkerPoolSpec` for worker pool 3, optional
         {}
       ]
       ...
    }

### 使用 Reduction Server 縮短訓練時間

當您使用多個節點訓練大型 ML 模型時，節點之間傳輸梯度可能會造成顯著延遲。*Reduction Server* 是一種 all-reduce 演算法，可以提高分散式訓練的輸送量並降低延遲。Agent Platform 以 Docker 容器映像檔的形式提供 Reduction Server，您可以在分散式訓練期間將其用於其中一個工作站集區。

如要瞭解 Reduction Server 的運作方式，請參閱
[在 Agent Platform 上使用 Reduction Server 加快分散式 GPU 訓練](https://cloud.google.com/blog/products/ai-machine-learning/faster-distributed-training-with-google-clouds-reduction-server)。

#### 必要條件

符合下列要求時，您可以使用 Reduction Server：

- 您正在使用 GPU 工作站執行分散式訓練。

- 您的訓練程式碼使用 TensorFlow 或 PyTorch，並已設定為使用 [NCCL](https://developer.nvidia.com/nccl) all-reduce 進行多主機資料平行訓練（搭配 GPU）。（您或許也可以使用其他使用 NCCL 的 ML 架構。）

- 在主要節點（`workerPoolSpecs[0]`）與工作站（`workerPoolSpecs[1]`）上執行的容器支援 Reduction Server。具體來說，每個容器必須是下列其中一種：

  - [預先建置的 TensorFlow 訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers#tensorflow)，2.3 版或更新版本。

  - [預先建置的 Pytorch 訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers#pytorch)，1.4 版或更新版本。

  - [自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview.md.txt)，已安裝 NCCL 2.7 或更新版本以及 `google-reduction-server` 套件。您可以將下列這行加入 Dockerfile，在自訂容器映像檔上安裝此套件：

        RUN echo "deb https://packages.cloud.google.com/apt google-fast-socket main" | tee /etc/apt/sources.list.d/google-fast-socket.list && \
            curl -s -L https://packages.cloud.google.com/apt/doc/apt-key.gpg | apt-key add - && \
            apt update && apt install -y google-reduction-server

#### 使用 Reduction Server 進行訓練

如要使用 Reduction Server，請在建立無伺服器訓練資源時執行下列操作：

1. 在第三個工作站集區（`workerPoolSpecs[2]`）的 [`containerSpec.imageUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec#FIELDS.image_uri)中指定下列其中一個 URI：

   - `us-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`
   - `europe-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`
   - `asia-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest`

   選擇最接近您執行無伺服器訓練位置的多區域，可能可以降低延遲。
2. 為第三個工作站集區選擇[機器類型與節點數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)時，請確保第三個工作站集區的總網路頻寬等於或超過第一與第二個工作站集區的總網路頻寬。

   如要瞭解第二個工作站集區中每個節點的最大可用頻寬，請參閱[網路頻寬與 GPU](https://docs.cloud.google.com/compute/docs/gpus/gpu-network-bandwidth)。

   您不會在 Reduction Server 節點上使用 GPU。如要瞭解第三個工作站集區中每個節點的最大可用頻寬，請參閱[一般用途機器系列](https://docs.cloud.google.com/compute/docs/general-purpose-machines)中的「Maximum egress bandwidth (Gbps)」欄位。

   例如，如果您將第一與第二個工作站集區設定為使用 5 個 `n1-highmem-96` 節點，每個節點配備 8 個 `NVIDIA_TESLA_V100` GPU，則每個節點的最大可用頻寬為 100 Gbps，總頻寬為 500 Gbps。為了在第三個工作站集區中達到相同的頻寬，您可以使用 16 個 `n1-highcpu-16` 節點，每個節點的最大頻寬為 32 Gbps，總頻寬為 512 Gbps。

   建議您為 Reduction Server 節點使用 `n1-highcpu-16` 機器類型，因為此機器類型以其資源提供相對較高的頻寬。

以下指令提供一個建立使用 Reduction Server 的 `CustomJob` 資源的範例：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=n1-highmem-96,replica-count=1,accelerator-type=NVIDIA_TESLA_V100,accelerator-count=8,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=n1-highmem-96,replica-count=4,accelerator-type=NVIDIA_TESLA_V100,accelerator-count=8,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI \
  --worker-pool-spec=machine-type=n1-highcpu-16,replica-count=16,container-image-uri=us-docker.pkg.dev/vertex-ai-restricted/training/reductionserver:latest
```

如需更多背景資訊，請參閱
[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。

> [!NOTE]
> 如要查看使用 Reduction Server 在 PyTorch 中執行分散式訓練的範例，請在下列其中一個環境中執行「PyTorch distributed training with Reduction Server」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Freduction_server%2Fpytorch_distributed_training_reduction_server.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/reduction_server/pytorch_distributed_training_reduction_server.ipynb)

> [!NOTE]
> 如要查看使用 Dask 在 XGBoost 中執行平行訓練的範例，請在下列其中一個環境中執行「Distributed XGBoost training with Dask」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/xgboost_data_parallel_training_on_cpu_using_dask.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fxgboost_data_parallel_training_on_cpu_using_dask.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/training/xgboost_data_parallel_training_on_cpu_using_dask.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/xgboost_data_parallel_training_on_cpu_using_dask.ipynb)

### 使用 Reduction Server 訓練的最佳做法

如要最佳化 Reduction Server 訓練工作的效能與效率，請考慮下列設定叢集的最佳做法。

#### 機器類型與數量

在 Reduction Server 訓練中，每個工作站都需要連接至所有的 reducer 主機。為了盡量減少工作站主機上的連線數量，請為 reducer 主機使用網路頻寬最高的機器類型。

reducer 主機的理想選擇是至少具備 16 個 vCPU 的一般用途 N1/N2 VM，可提供
[32 Gbps 輸出頻寬](https://docs.cloud.google.com/compute/docs/networking/configure-vm-with-high-bandwidth-configuration.md.txt#bandwidth-tiers)，例如 `n1-highcpu-16` 與 `n2-highcpu-16`。N1/N2 VM 的第 1 層 VM 頻寬可將最大輸出頻寬提高到 50 Gbps 至 100 Gbps 之間，因此是 reducer VM 節點的理想選擇。

工作站與 reducer 的總輸出頻寬應該相同。例如，如果您使用 8 個 `a2-megagpu-16g` VM 做為工作站，應該使用至少 25 個 `n1-highcpu-16` VM 做為 reducer。

    `(8 worker VMs * 100&nbsp;Gbps) / 32&nbsp;Gbps egress = 25 reducer VMs`.

#### 將小型訊息批次合併

如果要彙總的訊息夠大，Reduction Server 的效果最佳。大多數 ML 架構都已提供不同名稱的技術，可在執行 all-reduce 之前將小型梯度張量批次合併。

##### Horovod

Horovod 支援 [Tensor Fusion](https://horovod.readthedocs.io/en/stable/tensor-fusion_include.html)，可在執行 all-reduce 之前將小型張量批次合併。張量會填入融合緩衝區，直到緩衝區填滿，緩衝區上的 all-reduce 操作才會執行。您可以設定 `HOROVOD_FUSION_THRESHOLD` 環境變數來調整融合緩衝區的大小。

`HOROVOD_FUSION_THRESHOLD` 環境變數的建議值至少為 128 MB。在此情況下，請將 `HOROVOD_FUSION_THRESHOLD` 環境變數設為 134217728（128 \* 1024 \* 1024）。

##### PyTorch

PyTorch 的 [DistributedDataParallel](https://pytorch.org/docs/stable/notes/ddp.html) 支援將訊息批次合併為「gradient bucketing」。請在 `DistributedDataParallel` 建構函式中設定 `bucket_cap_mb` 參數，以控制批次貯體的大小。預設大小為 25 MB。

最佳做法：bucket_cap_mb 的建議值為 64（64 MB）。

## 叢集的環境變數

Agent Platform 會在每個複本上填入環境變數 `CLUSTER_SPEC`，用來說明整體叢集的設定方式。如同 [TensorFlow 的 `TF_CONFIG`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training#tf-config)，`CLUSTER_SPEC` 會說明叢集中的每個複本，包括其索引與角色（主要複本、工作站、參數伺服器或評估器）。

當您使用 TensorFlow 執行分散式訓練時，系統會解析 `TF_CONFIG` 來建構
[`tf.train.ClusterSpec`](https://www.tensorflow.org/api_docs/python/tf/train/ClusterSpec)。同樣地，當您使用其他 ML 架構執行分散式訓練時，必須解析 `CLUSTER_SPEC`，以填入該架構所需的任何環境變數或設定。

### `CLUSTER_SPEC` 的格式

`CLUSTER_SPEC` 環境變數是一個 JSON 字串，格式如下：

| 索引鍵 | 說明 |   |
|---|---|---|
| `"cluster"` | 自訂容器的叢集說明。如同 `TF_CONFIG`，此物件的格式為 TensorFlow 叢集規格，可傳遞給 [tf.train.ClusterSpec](https://www.tensorflow.org/api_docs/python/tf/train/ClusterSpec) 的建構函式。叢集說明包含您指定的每個工作站集區的複本名稱清單。 ||
|   | `"workerpool0"` | 所有分散式訓練工作在第一個工作站集區中都有一個主要複本。 |
|   | `"workerpool1"` | 如果您在建立工作時指定了工作站複本，此工作站集區包含工作站複本。 |
|   | `"workerpool2"` | 如果您在建立工作時指定了參數伺服器，此工作站集區包含參數伺服器。 |
|   | `"workerpool3"` | 如果您在建立工作時指定了評估器，此工作站集區包含評估器。 |
| `"environment"` | 字串 `cloud`。 ||
| `"task"` | 說明程式碼正在執行的特定節點的任務。您可以使用此資訊，為分散式工作中的特定工作站撰寫程式碼。此項目是一個字典，包含下列索引鍵： ||
|   | `"type"` | 此任務執行所在的工作站集區類型。例如，`"workerpool0"` 指的是主要複本。 |
|   | `"index"` | 任務的零基索引。例如，如果您的訓練工作包含兩個工作站，此值在其中一個工作站上設為 `0`，在另一個上設為 `1`。 |
|   | `"trial"` | 目前正在執行的超參數調校試驗的識別碼。當您為工作設定超參數調校時，需要設定要訓練的試驗數量。此值可讓您在程式碼中區分正在執行的試驗。識別碼是一個字串值，包含試驗編號，從 1 開始。 |
| `job` | 您提供以建立目前訓練工作的 [`CustomJobSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec)，以字典表示。 ||

#### `CLUSTER_SPEC` 範例

以下是範例值：

```
{
   "cluster":{
      "workerpool0":[
         "cmle-training-workerpool0-ab-0:2222"
      ],
      "workerpool1":[
         "cmle-training-workerpool1-ab-0:2222",
         "cmle-training-workerpool1-ab-1:2222"
      ],
      "workerpool2":[
         "cmle-training-workerpool2-ab-0:2222",
         "cmle-training-workerpool2-ab-1:2222"
      ],
      "workerpool3":[
         "cmle-training-workerpool3-ab-0:2222",
         "cmle-training-workerpool3-ab-1:2222",
         "cmle-training-workerpool3-ab-2:2222"
      ]
   },
   "environment":"cloud",
   "task":{
      "type":"workerpool0",
      "index":0,
      "trial":"TRIAL_ID"
   },
   "job": {
      ...
   }
}

```

### `TF_CONFIG` 的格式

除了 `CLUSTER_SPEC` 之外，Agent Platform 還會在所有分散式訓練工作的每個複本上設定
[`TF_CONFIG`](https://www.tensorflow.org/guide/distributed_training#setting_up_tf_config_environment_variable) 環境變數。Agent Platform 不會為單一複本訓練工作設定 `TF_CONFIG`。

`CLUSTER_SPEC` 與 `TF_CONFIG` 有一些共同的值，但格式不同。兩個環境變數都包含超出 TensorFlow 需求的額外欄位。

使用 TensorFlow 進行分散式訓練時，使用自訂容器與使用預先建置容器的方式相同。

`TF_CONFIG` 環境變數是一個 JSON 字串，格式如下：`TF_CONFIG` 欄位 `cluster` 是 TensorFlow 叢集說明。一個字典，將一或多個任務名稱（`chief`、`worker`、`ps` 或 `master`）對應至這些任務正在執行的網路位址清單。對於特定訓練工作，此字典在每台 VM 上都相同。

這是
[`tf.train.ClusterSpec`](https://www.tensorflow.org/api_docs/python/tf/train/ClusterSpec)
建構函式的有效第一個引數。請注意，此字典絕不會包含 `evaluator` 做為索引鍵，因為即使您在工作中使用評估器，評估器也不被視為訓練叢集的一部分。
`task` 是設定此環境變數的 VM 的任務說明。對於特定訓練工作，此字典在每台 VM 上都不同。您可以使用此資訊，自訂分散式訓練工作中每台 VM 上執行的程式碼。您也可以使用它來改變訓練程式碼在超參數調校工作的不同試驗中的行為。

此字典包含下列索引鍵與值：
`task` 欄位 `type` 是此 VM 正在執行的任務類型。此值在工作站上設為 `worker`，在參數伺服器上設為 `ps`，在評估器上設為 `evaluator`。在您工作的 master 工作站上，此值會設為 `chief` 或 `master`。
`index` 是任務的零基索引。例如，如果您的訓練工作包含兩個工作站，此值在其中一個工作站上設為 `0`，在另一個上設為 `1`。
`trial` 是目前在此 VM 上執行的超參數調校試驗的 ID。只有在目前的訓練工作是超參數調校工作時，才會設定此欄位。

對於超參數調校工作，Agent Platform 會使用每次不同的超參數，在許多試驗中重複執行您的訓練程式碼。此欄位包含目前的試驗編號，從第一個試驗的 `1` 開始。
`cloud` 是 Agent Platform 內部使用的 ID。您可以忽略此欄位。
`job` 是您提供以建立目前訓練工作的 [`CustomJobSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec)，以字典表示。
`environment` 是字串 `cloud`。

#### `TF_CONFIG` 範例

下列範例程式碼會將 the`TF_CONFIG` 環境變數印出到訓練日誌：

```python
import json
import os

tf_config_str = os.environ.get('TF_CONFIG')
tf_config_dict  = json.loads(tf_config_str)

# Convert back to string just for pretty printing
print(json.dumps(tf_config_dict, indent=2))
```

在執行階段版本 2.1 或更新版本、使用一個 master 工作站、兩個工作站與一個參數伺服器的超參數調校工作中，此程式碼會為第一個超參數調校試驗期間的其中一個工作站產生下列日誌。範例輸出為了簡潔而隱藏 `job` 欄位，並以通用值取代部分 ID。

    {
      "cluster": {
        "chief": [
          "training-workerpool0-[ID_STRING_1]-0:2222"
        ],
        "ps": [
          "training-workerpool2-[ID_STRING_1]-0:2222"
        ],
        "worker": [
          "training-workerpool1-[ID_STRING_1]-0:2222",
          "training-workerpool1-[ID_STRING_1]-1:2222"
        ]
      },
      "environment": "cloud",
      "job": {
        ...
      },
      "task": {
        "cloud": "[ID_STRING_2]",
        "index": 0,
        "trial": "1",
        "type": "worker"
      }
    }

## 何時使用 `TF_CONFIG`

`TF_CONFIG` 僅針對分散式訓練工作設定。

您可能不需要在訓練程式碼中直接與 `TF_CONFIG` 環境變數互動。只有在 TensorFlow 的分佈策略與 Agent Platform 的標準超參數調校工作流程（兩者皆於下一節說明）不適用於您的工作時，才直接存取 the the `TF_CONFIG` 環境變數。

### 分散式訓練

Agent Platform 會設定 `TF_CONFIG` 環境變數，以擴充 [TensorFlow 分散式訓練所需的規格](https://www.tensorflow.org/guide/distributed_training#setting_up_tf_config_environment_variable)。

如要使用 TensorFlow 執行分散式訓練，請使用
[`tf.distribute.Strategy` API](https://www.tensorflow.org/guide/distributed_training)。特別建議您將 Keras API 與
[`MultiWorkerMirroredStrategy`](https://www.tensorflow.org/guide/distributed_training#multiworkermirroredstrategy) 搭配使用；或者，如果您
[為工作指定參數伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)，則使用
[`ParameterServerStrategy`](https://www.tensorflow.org/guide/distributed_training#parameterserverstrategy)。不過請注意，TensorFlow 僅對這些策略提供實驗性支援。

這些分佈策略會使用 `TF_CONFIG` 環境變數，為訓練工作中的每台 VM 指派角色，並促進 VM 之間的通訊。您不需要在訓練程式碼中直接存取 `TF_CONFIG` 環境變數，因為 TensorFlow 會為您處理。

只有在您想要自訂執行訓練工作的不同 VM 的行為時，才直接解析 `TF_CONFIG` 環境變數。

### 超參數調校

當您執行[超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview)時，Agent Platform 會為每次試驗提供不同的引數給您的訓練程式碼。您的訓練程式碼不一定需要知道目前正在執行哪個試驗。此外，您可以在 Google Cloud 控制台中監控超參數調校工作的進度。

如有需要，您的程式碼可以從 [`TF_CONFIG` 環境變數的 `task` 欄位的 `trial` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training#tf-config)讀取目前的試驗編號。

## 後續步驟

- 建立[訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)。
