---
title: "執行預先建置的工作負載"
original_title: "Run prebuilt workloads"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/run-prebuilt-workloads"
lastmod: "2026-11-20T00:25:30+00:00"
---

如果您有興趣使用 Gemini Enterprise Agent Platform Managed Training，請聯絡您的業務代表以取得存取權。

本指南說明如何在 Managed Training 叢集上使用 NVIDIA NeMo 生態系統，進行端對端生成式 AI 模型開發。指南提供逐步操作說明，說明以下各有專屬章節的不同但相關的工作流程：

- [NVIDIA NeMo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/run-prebuilt-workloads.md.txt#nvidia-nemo)：如需進行基礎模型開發，請按照這些操作說明執行大規模預先訓練、持續預先訓練 (CPT) 與監督式微調 (SFT)。
- [NVIDIA NeMo-RL](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/run-prebuilt-workloads.md.txt#nvidia-nemo-rl)：如需進行模型對齊與偏好調整，請使用本節套用強化學習 (RL) 等進階技術，讓模型符合人類指示與偏好。

無論您是從頭開始建立模型，還是要精進現有模型，本文件都會引導您完成環境設定、管理容器化工作，以及在叢集上啟動訓練指令碼。

## NVIDIA NeMo

[NVIDIA NeMo 框架](https://docs.nvidia.com/nemo-framework/user-guide/latest/overview.html)是端對端平台，可用於建立、自訂及部署生成式 AI 模型。本指南的這一節專為專注於模型開發基礎階段的開發人員與研究人員而設。指南提供逐步操作說明，說明如何使用 NeMo 在 Managed Training 叢集上執行大規模預先訓練、持續預先訓練 (CPT) 與監督式微調 (SFT)。

本訓練叢集指南提供使用 NeMo 框架執行訓練工作的完整工作流程。流程分為兩個主要部分：環境的初始一次性設定，以及啟動工作的重複步驟。

### 設定環境

啟動工作前，您需要準備環境，確保您擁有容器映像檔與必要的訓練指令碼。

#### 安裝 NeMo-Run

    pip install git+https://github.com/NVIDIA/NeMo-Run.git

#### 準備容器映像檔

容器映像檔有兩種選擇：使用預先建置的映像檔（建議）或自行建置。

##### 使用預先建置的映像檔（建議）

預先建置的容器映像檔以 `.squashfs` 格式提供。請將適合您區域的映像檔複製到工作目錄中。

```bash
# Example for the US region
gcloud storage cp gs://vmds-containers-us/vmds_nemo_squashfs/nemo-20250721.sqsh .
```

##### 建置自訂容器（進階）

只有在預先建置的容器不符合需求時，才按照下列步驟操作。這個程序會引導您使用 `enroot` 將自訂容器映像檔轉換為 `.squashfs` 格式。

步驟 1：向 Google Cloud 進行驗證。

使用下列指令，確保您的 Google Cloud 使用者帳戶與代管映像檔的 Docker 登錄檔都已通過驗證：

```bash
gcloud auth login
gcloud auth configure-docker us-docker.pkg.dev
```

> [!IMPORTANT]
> **重要事項：**此處使用的位址（`us-docker.pkg.dev`）是 Artifact Registry 存放區的範例。這個位址必須符合存放映像檔的登錄檔主機名稱（例如 Artifact Registry 或 Container Registry 位址）。例如，如果您的映像檔 URI 是 `gcr.io/my-project/my-image`，您必須使用 `gcr.io`。

步驟 2：建立轉換指令碼。

建立名為 `enroot-convert.sh` 的檔案，並加入下列指令碼內容。執行這個指令碼前，您必須更新 `REMOTE_IMG` 與 `LOCAL_IMG` 變數，使其指向您的容器映像檔與您選擇的輸出路徑。

    #!/bin/bash

    #SBATCH --gpus-per-node=8
    #SBATCH --exclusive
    #SBATCH --mem=0
    #SBATCH --ntasks-per-node=1

    # Run this script on the slurm login node:
    # sbatch -N 1 enroot-convert.sh

    set -x
    set -e

    # The remote docker image URI.
    REMOTE_IMG="docker://us-docker.pkg.dev/{YOUR_CONTAINER_IMG_URI}:{YOUR_CONTAINER_IMAGE_TAG}"

    # The local path to the to be imported enroot squash file.
    LOCAL_IMG="${HOME}/my_nemo.sqsh"

    # The path to the enroot config file.
    TMP_ENROOT_CONFIG_PATH="/tmp/\$(id -u --name)/config/enroot"

    # Download the docker image to each node.
    srun -l -N "${SLURM_NNODES}" \
    bash -c "
    mkdir -p ${TMP_ENROOT_CONFIG_PATH};
    echo 'machine us-docker.pkg.dev login oauth2accesstoken password $(gcloud auth print-access-token)' > ${TMP_ENROOT_CONFIG_PATH}/.credentials;
    rm -f ${LOCAL_IMG};
    ENROOT_CONFIG_PATH=${TMP_ENROOT_CONFIG_PATH} ENROOT_MAX_PROCESSORS=$(( $(nproc) / 2 )) enroot import -o ${LOCAL_IMG} ${REMOTE_IMG};
    "

步驟 3：執行指令碼並驗證輸出。

在 Slurm 登入節點上執行指令碼。

```bash
sbatch -N 1 enroot-convert.sh
```

工作完成後，請在名為 `slurm-<JOB_ID>`.out 的檔案中找到轉換記錄，並在您為 `LOCAL_IMG` 指定的路徑找到最終的容器映像檔。

#### 下載訓練配方

訓練配方存放在私人的 `googlesource.com` 存放區中。若要使用 Git 指令列存取這些配方，您必須先產生驗證憑證。

1. **產生驗證憑證**。

   前往下列網址，並按照畫面上的操作說明進行。這會設定您的本機環境，以向存放區進行驗證。<https://www.googlesource.com/new-password>
2. **複製存放區**。

   憑證通過驗證後，請執行下列指令以下載配方。

   ```bash
   git clone -b release-allowlist-ga https://vertex-model-garden.googlesource.com/vertex-oss-training
   ```

### 啟動訓練工作

設定好環境後，您就可以啟動訓練工作。

步驟 1：設定環境變數

您的工作可能需要下列環境變數：

- 需要 `HF_TOKEN` 才能從 Hugging Face 下載模型與資料集。
- 需要 `WANDB_API_KEY` 才能使用 [Weights \& Biases](https://docs.wandb.ai/) 進行實驗分析。

```bash
export HF_TOKEN=YOUR_HF_TOKEN
export WANDB_API_KEY=YOUR_WANDB_API_KEY
```

步驟 2：執行啟動指令碼

前往工作目錄並執行 `run.py` 指令碼以開始工作。這個範例會使用 Llama 3.1-2b 啟動示範訓練工作。

```bash
# Set the working directory
export WORK_DIR=$HOME/vertex-oss-training/nemo
cd $WORK_DIR

gcloud storage cp
gs://vmds-containers-<region>/vmds_nemo_squashfs/nemo-20250721.sqsh nemo-demo.sqsh

# Launch the training job
export NEMORUN_HOME=$WORK_DIR && \
python3 run.py -e slurm --slurm-type hcc-a3m --partition a3m \
  -d $WORK_DIR -i $WORK_DIR/nemo-demo.sqsh \
  -s pretrain/llama3p1_2b_pt.py -n 2 \
  --experiment-name nemo-demo-run
```

### 啟動參數

- `--slurm-type` 是根據叢集類型設定（例如 `hcc-a3m`、`hcc-a3u`、`hcc-a4`）。
- `--partition` 必須設為可用的分區。您可以使用 `sinfo` 指令查看分區名稱。
- `run.py` 指令碼會自動將多個目錄掛接至 Docker 容器，包括 `--log-dir`、`--cache-dir` 與 `--data-dir`（如果已設定）。

### 監控工作狀態與記錄

啟動工作後，畫面會顯示狀態區塊：

```bash
Experiment Status for nemo-demo-run_1753123402

Task 0: nemo-demo-run
- Status: RUNNING
- Executor: SlurmExecutor on @localhost
- Job id: 75
- Local Directory: $NEMORUN_HOME/experiments/nemo-demo-run/nemo-demo-run_1753123402/nemo-demo-run
```

執行記錄會寫入狀態輸出中 `Local Directory` 欄位顯示的路徑。例如，您可以在類似下列的路徑中找到記錄檔：

```bash
$NEMORUN_HOME/experiments/nemo-demo-run/nemo-demo-run_1753123402/nemo-demo-run/<JOB_ID>.log
```

### 常見錯誤與解決方法

本節說明工作執行期間可能發生的常見問題，並提供建議的解決步驟。

**分區無效錯誤**

根據預設，工作會嘗試在一般分區上啟動。如果一般分區不存在或無法使用，工作會失敗並顯示下列錯誤：

```bash
sbatch: error: invalid partition specified: general
sbatch: error: Batch job submission failed: Invalid partition name specified
```

解決方法：

使用啟動指令中的 `--partition` 或 `-p` 引數指定可用的分區。若要查看可用分區清單，請在 Slurm 登入節點上執行 `sinfo` 指令。

```bash
sinfo
```

輸出會顯示可用的分區名稱，例如本範例中的 `a3u`：

| PARTITION | AVAIL | TIMELIMIT | NODES | STATE | NODELIST |
|---|---|---|---|---|---|
| a3u\* | up | infinite | 2 | idle\~ | alice-a3u-\[2-3\] |
| a3u\* | up | infinite | 2 | idle | alice-a3u-\[0-1\] |

**分詞器下載錯誤**

當指令碼嘗試下載 GPT2 分詞器時，您可能會遇到與跨裝置連結相關的 OSError：

```bash
OSError: [Errno 18] Invalid cross-device link: 'gpt2-vocab.json' -> '/root/.cache/torch/megatron/megatron-gpt-345m_vocab'
```

解決方法：

您有兩種方式可以解決這個問題：

- 選項 #1：重新執行工作。這個錯誤通常是暫時性的。使用相同的 `--cache-dir` 重新執行工作可能可以解決問題。
- 選項 #2：手動下載分詞器檔案。如果重新執行工作失敗，請按照下列步驟操作：
  - 下載下列兩個檔案：
    - `gpt2-vocab.json`
    - `gpt2-merges.txt`
  - 將下載的檔案移至快取目錄中的 `torch/megatron/` 子目錄（例如 `<var>YOUR_CACHE_DIR</var>/torch/megatron/`）。
  - 依下列方式重新命名檔案：
    - 將 `gpt2-vocab.json` 重新命名為 `megatron-gpt-345m_vocab`。
    - 將 `gpt2-merges.txt` 重新命名為 `megatron-gpt-345m_merges`.

## NVIDIA NeMo-RL

[NVIDIA NeMo-RL](https://docs.nvidia.com/nemo/rl/latest/about/overview.html) 框架旨在讓大型語言模型符合人類偏好與指示。本節會引導您在叢集上使用 NeMo-RL 執行進階對齊工作，包括監督式微調 (SFT)、偏好調整（例如直接偏好最佳化，即 DPO）與強化學習 (RL)。

本指南涵蓋兩種主要工作流程：執行標準批次訓練工作，以及使用互動式開發環境進行除錯。

### 必要條件

開始之前，請按照[建立叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster.md.txt)頁面上的操作說明建立叢集；如果您已有一個 Managed Training 叢集，也可以使用現有叢集。

### 連線至叢集登入節點

若要連線至叢集的登入節點，請前往 Google Cloud 控制台中的 [Compute Engine Virtual Machine](https://console.cloud.google.com/compute/instances) 頁面，然後按一下「SSH」>「查看 Google Cloud CLI 指令」，找出正確的 Google Cloud CLI 指令。指令看起來會類似這樣：

```bash
ssh $USER_NAME@machine-addr
```

範例：

```bash
ssh $USER_NAME@nic0.sliua3m1-login-001.europe-north1-c.c.infinipod-shared-dev.internal.gcpnode.com
```

### 使用預先建置的 Docker 映像檔

系統會為預先建置的容器映像檔提供已轉換的 `.sqsh` 檔案。您可以為您的區域選取容器，並直接將其設為容器映像檔參數，或下載至叢集的檔案系統。

若要直接將其設為容器映像檔參數，請使用下列其中一個路徑。請注意，您應將 `<region>` 替換為您的特定區域（例如 `europe`、`asia`、`us`）：

```bash
/gcs/vmds-containers-<region>/vmds_nemo_rl_squashfs/nemo_rl-h20260302.sqsh
```

若要將映像檔下載至叢集的 lustre 儲存空間，請使用下列指令：

```bash
gs://vmds-containers-<region>/vmds_nemo_rl_squashfs/nemo_rl-h20260302.sqsh DESTINATION

```

### 下載程式碼

若要使用 git CLI 存取訓練配方，請前往 <https://www.googlesource.com/new-password>。您可以使用下列指令下載配方：

```bash
cd $HOME
git clone -b release-allowlist-ga https://vertex-model-garden.googlesource.com/vertex-oss-training
```

### 啟動工作

步驟 1：設定環境變數。

若要從 Hugging Face 取得模型與資料，可能需要設定 `HF_TOKEN`。若要使用 Weights \& Biases 進行實驗分析，需要設定 `WANDB_API_KEY`。請在下列檔案中更新這些變數：

要更新的檔案：`$HOME/vertex-oss-training/nemo_rl/configs/auth.sh`

如果您不想使用 Weights \& Biases，請在啟動指令碼中將 `logger.wandb_enabled` 設為 `False`。

步驟 2：將容器檔案下載或複製到啟動資料夾。

以下是一些範例。

```bash
gcloud storage cp \
  gs://vmds-containers-<region>/vmds_nemo_rl_squashfs/nemo_rl-h20260302.sqsh \
  $HOME/vertex-oss-training/nemo_rl/nemo_rl-h20260302.sqsh


# OR

/gcs/vmds-containers-<region>/vmds_nemo_rl_squashfs/nemo_rl-h20260302.sqsh \
  $HOME/vertex-oss-training/nemo_rl/nemo_rl-h20260302.sqsh

cd $HOME/vertex-oss-training/nemo_rl/

# Where region is either `us`, `asia`, or `europe`
```

步驟 3：準備或複製 NeMo-RL 存放區。

如果尚未建立 NeMo-RL 程式碼的複本，請建立一份。請注意，如果您先前複製存放區時未使用 `--recursive` 旗標，可能需要使用 `git submodule update --init --recursive`。

```bash
git clone https://github.com/NVIDIA-NeMo/RL --recursive
```

步驟 4：啟動訓練工作。

```bash
sbatch -N <num_nodes> launch.sh --cluster_type hcc-a3m --job_script algorithms/dpo.sh
```

其中：

- `--cluster-type` 是根據叢集類型設定：
  - A3-Mega：`hcc-a3m`
  - A3-Ultra：`hcc-a3u`
  - A4：`hcc-a4`
  - A3H：`hcc-a3h`
- `--partition` 應據此設定，您可以使用 `sinfo` 查看 slurm 分區。

工作啟動後，系統會在目前位置建立一個以其 SLURM 工作 ID 命名的目錄。在該目錄中，您會找到屬於這個工作的所有記錄與檢查點。更精確地說，在該目錄中，您會找到下列目錄與檔案：

- `checkpoints/` → 這個目錄會掛接至 NeMo-RL 容器內，內含訓練的所有檢查點。
- `ray-logs/` → 這個目錄內含 ray head 與 ray worker 的記錄。
- `nemo_rl_output.log` → 這個檔案內含您提交的工作的 Slurm 記錄。
- `attach.sh`（僅限互動式工作）→ 這是一個 bash 指令碼，可讓您附加至互動式工作。如果您的工作啟動成功，可能需要幾分鐘才會建立這個檔案。

### 使用 NeMo-RL 進行開發

**互動式設定**

使用 NeMo-RL 進行快速互動式開發有兩種選擇。

#### nemorlinteractive

這是一個簡單的輔助指令，可讓您從叢集中選擇 GPU 節點（例如節點編號 5），然後帶您進入所選節點內執行中的 NeMo-RL 容器。這個指令適用於您的單一節點工作流程。

若要使用 `nemorlinteractive`，您需要按照下列必要步驟操作：

1. 在 `configs/auth.sh` 檔案中提供您要載入工作的所有驗證 token（例如 HF 與 WandB）。
2. 根據下列指引設定 `CLUSTER_TYPE` 環境變數：

   ```bash
   export CLUSTER_TYPE="hcc-a3m" # --> if you have A3-Mega cluster
   export CLUSTER_TYPE="hcc-a3u" # --> if you have A3-Ultra cluster
   export CLUSTER_TYPE="hcc-a4"  # --> If you have A4 cluster
   export CLUSTER_TYPE="hcc-a3h" # --> If you have A3H cluster
   ```
3. 透過來源 `bash_utils.sh`，在 bash 終端機中匯入 `nemorlinteractive`：

   ```bash
   source bash_utils.sh
   ```
4. 執行 `nemorlinteractive` 指令。例如：

   ```bash
   # Assuming you want to take the compute node number 5.
   nemorlinteractive 5
   ```

#### 互動式啟動

這個選項可讓您在多個運算節點上以互動方式執行工作負載。互動式工作最適合用於除錯與驗證使用案例。這些工作負載會無限期保留節點，直到開發人員決定除錯已完成並想要釋出資源為止。

使用這個選項需要遵循下列步驟：

在 `configs/auth.sh` 檔案中提供您要載入工作的所有驗證 token（例如 HF 與 WandB）。

```bash
sbatch -N <num_nodes> launch.sh --cluster_type hcc-a3m --interactive
```

- 等待 2 至 5 分鐘，您應該會看到 `<job_id>/attach.sh` 已建立。

- 若要監控啟動進度，請查看 `<job_id>/nemo_rl_output.log` 以瞭解啟動指令碼的進度，並查看 `<job_id>/ray_logs/` 以瞭解 ray head 與 worker 的啟動進度。

- 連線至互動式工作。這個指令碼可讓您即使失去連線也能再次連線：

```bash
bash <job_id>/attach.sh
```

## 後續步驟

執行預先建置的工作負載可驗證叢集的運作狀態。下一步是執行您自己的自訂訓練應用程式。

- 執行您自己的自訂工作負載：將訓練程式碼封裝至容器中，並將容器做為 `CustomJob` 提交至訓練叢集。這個流程包括為分散式環境設定工作。
  - [瞭解如何執行分散式訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)
- 監控訓練工作：使用 Google Cloud 控制台或 Cloud Logging，有效追蹤叢集上執行的工作進度、資源使用率與記錄。
  - [在 Gemini Enterprise Agent Platform 上監控訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt)
- 查看叢集：執行測試後，查看叢集及其個別節點的狀態。
  - [瞭解如何查看訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt)
- 管理叢集：更新叢集設定，或刪除叢集以管理成本。
  - [瞭解如何管理訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)
- 使用 Gemini Enterprise Agent Platform Pipelines 協調工作：手動執行工作後，請建立管線來協調訓練工作流程，以自動執行這個流程。
  - [瞭解如何在訓練叢集上協調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/orchestration.md.txt)
