---
title: "建立自訂容器"
original_title: "Create a custom container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何根據自訂容器建立 Gemini Enterprise Agent Platform Workbench 執行個體。

## 總覽

Agent Platform Workbench 執行個體支援使用衍生自 Google 提供的其中一個基礎容器的自訂容器。您可以修改這些基礎容器來製作自訂容器映像，並使用這些自訂容器建立 Agent Platform Workbench 執行個體。

基礎容器在主機虛擬機器 (VM) 中設定了 [Container-Optimized OS](https://docs.cloud.google.com/container-optimized-os/docs/concepts/features-and-benefits.md.txt)。主機映像是從 `cos-stable` [映像系列](https://docs.cloud.google.com/container-optimized-os/docs/concepts/versioning.md.txt#choosing_the_right_version) 建置而成。

## 限制

規劃專案時，請考量下列限制：

- 自訂容器必須衍生自 [Google 提供的基礎容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#base-containers)。使用未衍生自基礎容器的容器會增加相容性問題的風險，並限制我們支援您使用 Agent Platform Workbench 執行個體的能力。

- 一個 Agent Platform Workbench 執行個體不支援使用多個容器。

- 承載自訂容器的 VM 執行的是 [Container-Optimized OS](https://docs.cloud.google.com/container-optimized-os/docs/concepts/features-and-benefits.md.txt)，這會限制您與主機互動的方式。例如，Container-Optimized OS 不包含套件管理工具。這表示在主機上執行的套件作業必須在掛載的容器上執行。

- Agent Platform Workbench 執行個體使用 `nerdctl`（containerd CLI）來執行自訂容器。這是與 Image streaming 服務相容所必需的。使用中繼資料值新增的任何容器參數都必須符合 `nerdctl` 支援的內容。

- Agent Platform Workbench 執行個體設定為從 Artifact Registry 或公開容器存放區提取。若要設定執行個體從私人存放區提取，您必須手動設定 containerd 使用的憑證。

## 基礎容器

Agent Platform Workbench 提供 Google 建置的基礎容器映像，有標準版與精簡版兩種變體。每種變體包含 Python 3.10（預設）或 Python 3.12。撰寫衍生容器的 `FROM` 陳述式時，請使用符合所需 Python 版本的 URI。

### 標準基礎容器

標準基礎容器支援所有 Agent Platform Workbench 功能，包含以下內容：

- 預先安裝的 [資料科學套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview#pre-installed-packages)。
- 與 [Deep Learning Containers](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt) 類似的 [Cuda 程式庫](https://hub.docker.com/r/nvidia/cuda)。
- Google Cloud JupyterLab 整合，例如 [Managed Service for Apache Spark](https://docs.cloud.google.com/dataproc-serverless/docs/quickstarts/jupyterlab-sessions) 與 [BigQuery](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery.md.txt) 整合。
- 常見的系統套件，例如 `curl` 或 `git`。
- 以中繼資料為基礎的 JupyterLab 設定。
- 以 Micromamba 為基礎的核心管理。

### 規格

標準基礎容器具有下列規格：

- 基礎映像：`nvidia/cuda:12.6.1-cudnn-devel-ubuntu24.04`
- 映像大小：約 22 GB
- URI（Python 3.10，預設）：`us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container:latest`
- URI（Python 3.12）：`us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`

### 精簡基礎容器

精簡基礎容器提供一組最小設定，允許代理連線至執行個體。標準 Agent Platform Workbench 功能與套件皆不包含在內，下列項目除外：

- JupyterLab
- 以中繼資料為基礎的 JupyterLab 設定
- 以 Micromamba 為基礎的核心管理

其他套件或 JupyterLab 擴充功能必須自行安裝與管理。

### 規格

精簡基礎容器具有下列規格：

- 基礎映像：`marketplace.gcr.io/google/ubuntu24.04`
- 映像大小：約 2 GB
- URI（Python 3.10，預設）：`us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container-slim:latest`
- URI（Python 3.12）：`us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`

## 開始之前

<br />

### 必要角色


要取得建立使用自訂容器的 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您下列 IAM 角色：

- [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner) (`roles/notebooks.runner`)，授予使用者帳戶
- 若要從 Artifact Registry 存放區提取映像：[Artifact Registry Reader](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.reader) (`roles/artifactregistry.reader`)，授予服務帳戶


如要進一步瞭解授予角色的相關資訊，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得所需的權限。

## 建立自訂容器

要建立供 Agent Platform Workbench 執行個體使用的自訂容器：

1. 建立衍生自 [Google 提供的基礎容器映像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#base-containers) 的衍生容器。

2. 建置容器並推送至 Artifact Registry。建立 Agent Platform Workbench 執行個體時，您會使用該容器的 URI。例如，URI 可能如下所示：
   `gcr.io/PROJECT_ID/IMAGE_NAME`。

## 建立執行個體

您可以使用 Google Cloud 控制台或 Google Cloud CLI，根據自訂容器建立 Agent Platform Workbench 執行個體。

### 控制台

要根據自訂容器建立 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下 **Create new**。

3. 在 **New instance** 對話方塊中，按一下 **Advanced options**。

4. 在 **Create instance** 對話方塊的 **Environment** 部分，選取 **Use custom container**。

5. 在 **Docker container image** 部分，按一下 **Select**。

6. 在 **Select container image** 對話方塊中，瀏覽至要使用的容器映像，然後按一下 **Select**。

7. 選用。針對 **Post-startup script**，輸入要使用的啟動後指令碼路徑。

8. 選用。為執行個體新增中繼資料。詳情請參閱 [自訂容器中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#metadata)。

9. 選用。在 **Networking** 部分，自訂網路設定。詳情請參閱 [網路設定選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#network-options)。

10. 完成執行個體建立對話方塊的其餘部分，然後按一下 **Create**。

    Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用 **Open JupyterLab** 連結。

### gcloud


使用下列任何指令資料之前，請先進行以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱；必須以字母開頭，後接最多 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：要放置執行個體的區域
- `CUSTOM_CONTAINER_PATH`：容器映像存放區的路徑，例如：`gcr.io/PROJECT_ID/IMAGE_NAME`
- `METADATA`：要套用至此執行個體的自訂中繼資料；例如，若要指定啟動後指令碼，可以使用 `post-startup-script` 中繼資料標記，格式如下：`"--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh"`


執行下列指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --container-repository=CUSTOM_CONTAINER_URL \
    --container-tag=latest \
    --metadata=METADATA
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --container-repository=CUSTOM_CONTAINER_URL `
    --container-tag=latest `
    --metadata=METADATA
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --container-repository=CUSTOM_CONTAINER_URL ^
    --container-tag=latest ^
    --metadata=METADATA
```

<br />

如要進一步瞭解從指令列建立執行個體的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create)。

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 控制台中啟用 **Open JupyterLab** 連結。

## 網路設定選項

除了 [一般網路選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options) 之外，使用自訂容器的 Agent Platform Workbench 執行個體還必須能存取 Artifact Registry 服務。

如果您已關閉 VPC 的公開 IP 存取權，請確認已啟用 Private Google Access。

## 啟用 Image streaming

自訂容器主機已佈建，可與 Google Kubernetes Engine (GKE) 中的 Image streaming 互動，Image streaming 可更快提取容器，並在大型容器快取於 GKE 遠端檔案系統後縮短初始化時間。

要查看啟用 Image streaming 的需求，請參閱 [需求](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/image-streaming.md.txt#requirements)。在許多情況下，只要啟用 Container File System API，即可在 Agent Platform Workbench 執行個體上使用 Image streaming。

[啟用 Container File System API](https://console.cloud.google.com/apis/library/containerfilesystem.googleapis.com?q=container+file+system)

### 主機 VM 如何執行自訂容器

主機 VM 並非使用 Docker 執行自訂容器，而是使用 Kubernetes 命名空間下的 `nerdctl` 來載入並執行容器。這讓 Agent Platform Workbench 能為自訂容器使用 Image streaming。

```
# Runs the custom container.
sudo /var/lib/google/nerdctl/nerdctl --snapshotter=gcfs -n k8s.io run --name payload-container
```

## 範例安裝：使用自訂預設核心的自訂容器

下列範例說明如何建立預先安裝 pip 套件的新核心。

1. 建立新的自訂容器：

   ```
   FROM us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container:latest

   ENV MAMBA_ROOT_PREFIX=/opt/micromamba

   RUN micromamba create -n ENVIRONMENT_NAME -c conda-forge python=PYTHON_VERSION -y

   SHELL ["micromamba", "run", "-n", "ENVIRONMENT_NAME", "/bin/bash", "-c"]

   RUN micromamba install -c conda-forge pip -y
   RUN pip install PACKAGE
   RUN pip install ipykernel
   RUN python -m ipykernel install --prefix /opt/micromamba/envs/ENVIRONMENT_NAME --name ENVIRONMENT_NAME --display-name KERNEL_NAME
   # Creation of a micromamba kernel automatically creates a python3 kernel
   # that must be removed if it's in conflict with the new kernel.
   RUN rm -rf "/opt/micromamba/envs/ENVIRONMENT_NAME/share/jupyter/kernels/python3"
   ```
2. 將新容器新增至 Artifact Registry：

   ```
   gcloud auth configure-docker REGION-docker.pkg.dev
   docker build -t REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME .
   docker push REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME:latest
   ```
3. 建立執行個體：

   ```
   gcloud workbench instances create INSTANCE_NAME  \
       --project=PROJECT_ID \
       --location=ZONE \
       --container-repository=REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME \
       --container-tag=latest
   ```

## 自訂容器的持續性核心

Agent Platform Workbench 自訂容器只會將資料磁碟掛載至每個容器內的 `/home/USER` 目錄，其中 `jupyter` 為預設使用者。這表示 `/home/USER` 以外的任何變更都是暫時性的，重新啟動後不會保留。如果您需要讓已安裝的套件在特定核心中持續保留，可以在 `/home/USER` 目錄中建立核心。

> [!NOTE]
> **注意：**基礎容器設定了 `/home/USER` 的掛載點。要在建置自訂映像時建立持續性核心，您必須啟用 Docker BuildKit。請參閱 [關於指定磁碟區的注意事項](https://docs.docker.com/reference/dockerfile/#notes-about-specifying-volumes)。如要進一步瞭解 BuildKit，請參閱 [BuildKit 說明文件](https://docs.docker.com/build/buildkit/)。

要在 `/home/USER` 目錄中建立核心：

1. 建立 micromamba 環境：

   ```
   micromamba create -p /home/USER/ENVIRONMENT_NAME -c conda-forge python=3.11 -y
   micromamba activate /home/USER/ENVIRONMENT_NAME
   pip install ipykernel
   pip install -r ~/requirement.txt
   python -m ipykernel install --prefix "/home/USER/ENVIRONMENT_NAME" --display-name "Example Kernel"
   ```

   替換下列內容：
   - <var translate="no">USER</var>：使用者目錄名稱，預設為 `jupyter`
   - <var translate="no">ENVIRONMENT_NAME</var>：環境名稱
   - <var translate="no">PYTHON_VERSION</var>：Python 版本，例如 `3.11`
2. 等待 30 秒至 1 分鐘，讓核心重新整理。

## 更新基礎容器的啟動方式

Agent Platform Workbench 執行個體的基礎容器（`us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container:latest`）會執行 `/run_jupyter.sh` 來啟動 JupyterLab。

如果您在衍生容器中修改容器的啟動方式，必須附加 `/run_jupyter.sh` 來執行 JupyterLab 的預設設定。

以下是 Dockerfile 可能的修改方式範例：

```
# DockerFile
FROM us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container:latest

CP startup_file.sh /
# Ensure that you have the correct permissions and startup is executable.
RUN chmod 755 /startup_file.sh && \
    chown jupyter:jupyter /startup_file.sh

# Override the existing CMD directive from the base container.
CMD ["/startup_file.sh"]
```

```
# /startup_file.sh

echo "Running startup scripts"
...

/run_jupyter.sh
```

## 更新基礎容器內的 JupyterLab 設定

如果您需要修改基礎容器上的 JupyterLab 設定，必須執行下列操作：

- 確認 JupyterLab 已設定為使用通訊埠 8080。我們的 Proxy 代理設定為將所有請求轉送至通訊埠 8080，如果 Jupyter 伺服器未監聽正確的通訊埠，執行個體會發生佈建問題。

- 修改 `jupyterlab` micromamba 環境下的 JupyterLab 套件。我們提供獨立的套件環境來執行 JupyterLab 及其外掛程式，以確保與核心環境沒有相依性衝突。如果您要安裝其他 JupyterLab 擴充功能，必須在 `jupyterlab` 環境內安裝。例如：

  ```
  # DockerFile
  FROM us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container:latest
  RUN micromamba activate jupyterlab && \
    jupyter nbextension install nbdime
  ```

## 自訂容器中繼資料

除了可套用至 Gemini Enterprise Agent Platform Workbench 執行個體的標準 [中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt) 清單之外，使用自訂容器的執行個體還包含下列中繼資料，可用於管理承載容器的執行個體化：

| 功能 | 說明 | 中繼資料鍵 | 可接受的值與預設值 |
|---|---|---|---|
| 在容器映像上啟用 Cloud Storage FUSE | 將 `/dev/fuse` 掛載至容器，並在容器上啟用 `gcsfuse`。 | `container-allow-fuse` | - `true`：啟用 Cloud Storage FUSE。 - `false`（預設）：不啟用 Cloud Storage FUSE。 |
| 其他容器執行參數 | 將其他容器參數附加至 `nerdctl run`，其中 `nerdctl` 為 Containerd CLI。 | `container-custom-params` | 一組容器執行參數字串。範例：`--v /mnt/disk1:/mnt/disk1`。 |
| 其他容器環境旗標 | 將環境變數儲存至 `/mnt/stateful_partition/workbench/container_env` 下的旗標，並附加至 `nerdctl run`。 | `container-env-file` | 一組容器環境變數字串。範例：`CONTAINER_NAME=derivative-container`。 |

## 升級自訂容器

執行個體首次啟動時，會從儲存在 `custom-container-payload` 中繼資料中的 URI 提取容器映像。如果您使用 `:latest` 標記，容器會在每次重新啟動時更新。`custom-container-payload` 中繼資料值無法直接修改，因為它是 [受保護的中繼資料鍵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt#protected)。

要更新執行個體的自訂容器映像，您可以使用 Google Cloud CLI、Terraform 或 Notebooks API 支援的下列方法。

### gcloud

您可以使用下列指令，更新 Agent Platform Workbench 執行個體上的自訂容器映像中繼資料：

```bash
gcloud workbench instances update INSTANCE_NAME \
    --container-repository=CONTAINER_URI \
    --container-tag=CONTAINER_TAG
```

### Terraform

您可以變更 Terraform 設定中的 `container_image` 欄位來更新容器承載。

<br />

要瞭解如何套用或移除 Terraform 設定，請參閱 [基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    container_image {
      repository = "us-docker.pkg.dev/deeplearning-platform-release/gcr.io/workbench-container"
      family  = "latest"
    }
  }
}
```

### Notebooks API

使用 [`instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt) 方法，並在 `updateMask` 中變更 `gce_setup.container_image.repository` 與 `gce_setup.container_image.tag`。

## 執行診斷工具

診斷工具會檢查並驗證各種 Agent Platform Workbench 服務的狀態。詳情請參閱 [診斷工具執行的任務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health#tasks_performed_by_the_diagnostic_tool)。

使用自訂容器建立 Agent Platform Workbench 執行個體時，診斷工具不會以使用者可在主機環境中執行的指令碼形式提供。相反地，它會編譯為二進位檔，並載入至 Google 執行階段容器，該容器是為了在 Container-Optimized OS 環境中執行診斷服務而建置。請參閱 [Container-Optimized OS 總覽](https://docs.cloud.google.com/container-optimized-os/docs/concepts/features-and-benefits)。

要執行診斷工具，請完成下列步驟：

1. [使用 SSH 連線至您的 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access)。

2. 在 SSH 終端機中，執行下列指令：

   ```
   sudo docker exec diagnostic-service ./diagnostic_tool
   ```
3. 要查看其他指令選項，請執行下列指令：

   ```
   sudo docker exec diagnostic-service ./diagnostic_tool --help
   ```

如要進一步瞭解診斷工具的選項，請參閱 [監控健康狀態說明文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health#run_the_diagnostic_tool)。

要使用 REST API 執行診斷工具，請參閱 [REST API 說明文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose)。

## 存取執行個體

您可以透過 Proxy URL 存取執行個體。

執行個體建立完成並啟用後，您可以使用 gcloud CLI 取得 Proxy URL。


使用下列任何指令資料之前，請先進行以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：要放置執行個體的區域


執行下列指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances describe INSTANCE_NAME \
--project=PROJECT_ID \
--location=LOCATION | grep proxy-url
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances describe INSTANCE_NAME `
--project=PROJECT_ID `
--location=LOCATION | grep proxy-url
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances describe INSTANCE_NAME ^
--project=PROJECT_ID ^
--location=LOCATION | grep proxy-url
```

```
proxy-url: 7109d1b0d5f850f-dot-datalab-vm-staging.googleusercontent.com
```

`describe` 指令會傳回您的 Proxy URL。要存取執行個體，請在網頁瀏覽器中開啟 Proxy URL。

如要進一步瞭解從指令列描述執行個體的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/describe)。
