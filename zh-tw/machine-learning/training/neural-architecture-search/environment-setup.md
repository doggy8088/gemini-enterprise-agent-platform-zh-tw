---
title: "環境設定"
original_title: "Environment Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup"
lastmod: "2026-11-20T00:25:24+00:00"
---
在啟動 Agent Platform Neural Architecture Search 實驗之前，請先設定環境。

## 開始之前

1. 如要將 [Agent Platform 使用者](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt)角色（`roles/aiplatform.user`）授予所有 Agent Platform Neural Architecture Search 使用者，請聯絡您的專案管理員。
2. [安裝 Docker](https://docs.docker.com/install/linux/docker-ce/ubuntu/)。

   <br />

   如果您使用的是 Linux 作業系統（例如 Ubuntu 或 Debian），請將您的使用者名稱加入 `docker` 群組，這樣您就能在不使用 `sudo` 的情況下執行 Docker：

       sudo usermod -a -G docker ${USER}

   > [!CAUTION]
   > **注意**：`docker` 群組等同於 `root` 使用者。如需瞭解這會如何影響系統的安全性，請參閱 [Docker 說明文件](https://docs.docker.com/engine/security/security/#docker-daemon-attack-surface)。

   將自己加入 `docker` 群組後，您可能需要重新啟動系統。
3. 開啟 Docker。如要確認 Docker 正在執行，請執行下列 Docker 指令，該指令會傳回目前的時間與日期：

   ```bash
   docker run busybox date
   ```
4. 將 `gcloud` 用作 Docker 的憑證輔助程式：

   ```bash
   gcloud auth configure-docker
   ```
5. （選用）如果您想在本機使用 GPU 執行容器，請安裝 [`nvidia-docker`](https://github.com/NVIDIA/nvidia-docker#quickstart)。

### 設定 Cloud Storage 值區

本節說明如何建立新的值區。您可以使用現有的值區，但該值區必須位於您執行 AI Platform 工作的區域。此外，如果該值區不屬於您用來執行 Agent Platform Neural Architecture Search 的專案，您必須明確授予 Agent Platform Neural Architecture Search 服務帳戶存取權。

1. 為新的值區指定名稱。名稱在 Cloud Storage 的所有值區中必須是唯一的。

   ```bash
   BUCKET_NAME="YOUR_BUCKET_NAME"
   ```

   為了確保值區名稱唯一且無法預測，請在值區名稱中使用隨機產生的通用唯一識別碼 (UUID)，如以下範例所示。這種做法有助於防止值區遭人搶註。

   ```bash
   PROJECT_ID="YOUR_PROJECT_ID"
   BUCKET_NAME="${PROJECT_ID}-vertexai-nas-$(uuidgen)"
   ```
2. 檢查您建立的值區名稱。

   ```bash
   echo $BUCKET_NAME
   ```
3. 為您的值區選取區域，並設定 `REGION` 環境變數。

   請使用您打算執行 Agent Platform Neural Architecture Search 工作的相同區域。

   例如，下列程式碼會建立 `REGION` 並將其設為 `us-central1`：

   ```bash
   REGION=us-central1
   ```
4. 建立新的值區：

   ```bash
   gcloud storage buckets create gs://$BUCKET_NAME --location=$REGION
   ```

## 為專案申請額外的裝置配額

[教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/nas-tutorials.md.txt)大約使用五部 CPU 機器，不需要任何額外配額。完成教學課程後，請執行您的 Agent Platform Neural Architecture Search 工作。

Agent Platform Neural Architecture Search 工作會平行訓練一批模型。每個訓練過的模型都對應到一次*試驗*。請閱讀[設定 `number-of-parallel-trials`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt#parallel_trials)一節，以估算搜尋工作所需的 CPU 與 GPU 數量。舉例來說，如果每次試驗使用 2 個 T4 GPU，且您將 `number-of-parallel-trials` 設為 20，則搜尋工作總共需要 40 個 T4 GPU 的配額。此外，如果每次試驗使用 `highmem-16` CPU，則每次試驗需要 16 個 CPU 單位，20 次平行試驗共計 320 個 CPU 單位。*不過，我們要求至少具備 10 次平行試驗的配額（或 20 個 GPU 的配額）。*GPU 的預設初始配額*因區域與 GPU 類型而異*，Tesla_T4 通常為 0、6 或 12，Tesla_V100 則為 0 或 6。CPU 的預設初始配額因區域而異，通常為 20、450 或 2,200。

> [!NOTE]
> **注意：** Agent Platform Neural Architecture Search 目前不支援 TPU。

選用：如果您打算平行執行多個搜尋工作，請按比例提高配額需求。申請配額不會立即向您收費。您只有在執行工作後才會被收費。

> [!NOTE]
> **注意：** 配額是按區域申請。舉例來說，您無法使用 `us-central1` 的配額在 `europe-west4` 區域執行工作。

如果您的配額不足，卻嘗試啟動需要超出配額資源的工作，該工作將無法啟動，並顯示類似下列的錯誤：

```bash
Exception: Starting job failed: {'code': 429, 'message': 'The following quota metrics exceed quota limits: aiplatform.googleapis.com/custom_model_training_cpus,aiplatform.googleapis.com/custom_model_training_nvidia_v100_gpus,aiplatform.googleapis.com/custom_model_training_pd_ssd', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.DebugInfo', 'detail': '[ORIGINAL ERROR] generic::resource_exhausted: com.google.cloud.ai.platform.common.errors.AiPlatformException: code=RESOURCE_EXHAUSTED, message=The following quota metrics exceed quota limits: aiplatform.googleapis.com/custom_model_training_cpus,aiplatform.googleapis.com/custom_model_training_nvidia_v100_gpus,aiplatform.googleapis.com/custom_model_training_pd_ssd, cause=null [google.rpc.error_details_ext] { code: 8 message: "The following quota metrics exceed quota limits: aiplatform.googleapis.com/custom_model_training_cpus,aiplatform.googleapis.com/custom_model_training_nvidia_v100_gpus,aiplatform.googleapis.com/custom_model_training_pd_ssd" }'}]}
```

在某些情況下，如果同時為同一個專案啟動多個工作，且配額不足以支援所有工作，其中一個工作會停留在已排入佇列狀態，無法開始訓練。在這種情況下，請取消已排入佇列的工作，並申請更多配額，或等到先前的工作完成。

您可以前往**配額**頁面申請額外的裝置配額。您可以套用篩選器，找出想要編輯的配額：
![篩選配額](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/filter_quota.png)

1. 在**服務**中，選取 **Agent Platform API**。
2. 在**區域**中，選取您要篩選的區域。
3. 在**配額**中，選取前置字元為**自訂模型訓練**的加速器名稱。
   - 對於 V100 GPU，值為**每個區域的自訂模型訓練 Nvidia V100 GPU**。
   - 對於 CPU，值可以是**每個區域的 N1/E2 機器類型自訂模型訓練 CPU**。CPU 的數字代表 CPU 的單位。如果您想要 8 個 `highmem-16` CPU，請將配額申請設為 8 \* 16 = 128 個 CPU 單位。此外，請為**區域**輸入所需的值。

建立配額申請後，您會收到 `Case number`，以及關於申請狀態的後續電子郵件。GPU 配額核准大約需要兩到五個工作天。一般來說，申請大約 20 到 30 個 GPU 的配額，大約兩到三天就能更快獲得核准，而申請大約 100 個 GPU 的配額則可能需要五個工作天。CPU 配額核准最多可能需要兩個工作天。不過，如果某個區域的某種 GPU 類型嚴重短缺，即使配額申請數量很少，也無法保證獲得核准。在這種情況下，系統可能會要求您改用不同的區域或不同的 GPU 類型。一般來說，T4 GPU 比 V100 更容易取得。T4 GPU 需要較長的實際運作時間，但成本效益較高。

如需更多資訊，請參閱[申請配額調整](https://docs.cloud.google.com/docs/quotas/help/request_increase)。

## 為專案設定 Artifact Registry

您必須為專案和推送 Docker 映像檔的區域設定 [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview#introduction)。

前往專案的 **Artifact Registry** 頁面。如果尚未啟用，請先為專案啟用 Artifact Registry API：

![啟用 Artifact Registry](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/enable_artifact_registry.png)

啟用後，按一下 **CREATE REPOSITORY**，開始建立新的存放區：

![建立 Artifact Registry](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/create_artifact_registry.png)

將**名稱**選為 **nas**、**格式**選為 **Docker**、**位置類型**選為**區域**。在**區域**中，選取您執行工作的位置，然後按一下 **CREATE**。

![Artifact Registry 設定](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/artifact_registry_setting.png)

如此應可建立您需要的 Docker 存放區，如下所示：

![已建立 Artifact Registry](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/artifact_registry_created.png)

您還需要設定驗證機制，才能將 Docker 推送至這個存放區。下列[本機環境設定一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#local-environment-setup)包含這個步驟。

## 設定本機環境

您可以使用本機環境中的 Bash 殼層執行這些步驟，或在 Gemini Enterprise Agent Platform Workbench 執行個體的筆記本中執行。

1. 設定基本環境變數：

   ```bash
   gcloud config set project PROJECT_ID
   gcloud auth login
   gcloud auth application-default login
   ```
2. 為 Artifact Registry 設定 [Docker 驗證](https://docs.cloud.google.com/artifact-registry/docs/docker/authentication.md.txt#gcloud-helper)：

   ```bash
   # example: REGION=europe-west4
   gcloud auth configure-docker REGION-docker.pkg.dev
   ```
3. （選用）設定 Python 3 虛擬環境。建議使用 Python 3，但並非必要：

   ```bash
   sudo apt install python3-pip && \
   pip3 install virtualenv && \
   python3 -m venv --system-site-packages ~/./nas_venv && \
   source ~/./nas_venv/bin/activate
   ```
4. 安裝其他程式庫：

   ```bash
   pip install google-cloud-storage==2.6.0
   pip install pyglove==0.1.0
   ```

## 設定服務帳戶

在執行 NAS 工作之前，您必須先設定[服務帳戶](https://docs.cloud.google.com/iam/docs/service-accounts)。您可以使用本機環境中的 Bash 殼層執行這些步驟，或在 Gemini Enterprise Agent Platform Workbench 執行個體的筆記本中執行。

1. 建立服務帳戶：

   ```bash
   gcloud iam service-accounts create NAME \
       --description=DESCRIPTION \
       --display-name=DISPLAY_NAME
   ```
2. 將 `roles/aiplatform.user` 和 `roles/storage.objectAdmin` 角色授予服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member=serviceAccount:NAME@PROJECT_ID.iam.gserviceaccount.com \
       --role=roles/aiplatform.user
   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member=serviceAccount:NAME@PROJECT_ID.iam.gserviceaccount.com \
       --role=roles/storage.objectAdmin
   ```

例如，下列指令會在 `my-nas-project` 專案下建立名為 `my-nas-sa` 的服務帳戶，並授予 `roles/aiplatform.user` 和 `roles/storage.objectAdmin` 角色：

```bash
  gcloud iam service-accounts create my-nas-sa \
      --description="Service account for NAS" \
      --display-name="NAS service account"
  gcloud projects add-iam-policy-binding my-nas-project \
      --member=serviceAccount:my-nas-sa@my-nas-project.iam.gserviceaccount.com \
      --role=roles/aiplatform.user
  gcloud projects add-iam-policy-binding my-nas-project \
      --member=serviceAccount:my-nas-sa@my-nas-project.iam.gserviceaccount.com \
      --role=roles/storage.objectAdmin
```

## 下載程式碼

如要開始進行 Agent Platform Neural Architecture Search 實驗，您需要下載 Python 範例程式碼，其中包含預先建置的訓練器、搜尋空間定義，以及相關的用戶端程式庫。

請執行下列步驟以下載原始程式碼。

1. 開啟新的殼層終端機。

2. 執行 Git 複製指令：

   ```bash
   git clone https://github.com/google/vertex-ai-nas.git
   ```
