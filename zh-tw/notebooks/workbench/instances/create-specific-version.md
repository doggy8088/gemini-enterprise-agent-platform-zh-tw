---
title: "建立特定版本"
original_title: "Create a specific version"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何建立特定版本的 Gemini Enterprise Agent Platform Workbench 執行個體。

## 為什麼要建立特定版本

為了確保 Agent Platform Workbench 執行個體擁有的軟體與您的程式碼或應用程式相容，您可能想要建立特定版本。

Agent Platform Workbench 執行個體映像會頻繁更新，不同版本預先安裝的軟體與套件版本各不相同。

要進一步瞭解特定的 Agent Platform Workbench 版本，請參閱 [Agent Platform 版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)。

建立特定版本的 Agent Platform Workbench 執行個體後，您可以升級該執行個體。升級執行個體會更新預先安裝的軟體與套件。詳情請參閱 [升級執行個體的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade.md.txt)。

## 開始之前

<br />

## 建立特定版本

您可以使用 Google Cloud 控制台或 Google Cloud CLI，建立特定版本的 Agent Platform Workbench 執行個體。

### 控制台

要建立特定版本的 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 [建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt) 時，於 **Environment** 部分選取 **Use a previous version**。

2. 按一下 **Version** 清單，然後選取版本。版本編號的形式為 `M` 後接版本號碼，例如 `M123`。

3. 完成執行個體建立對話方塊的其餘部分，然後按一下 **Create**。

   Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用 **Open JupyterLab** 連結。

### gcloud


使用下列任何指令資料之前，請先進行以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱；必須以字母開頭，後接最多 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：要放置執行個體的區域
- `VM_IMAGE_NAME`：映像名稱；要取得可用映像名稱清單，請使用 [`get-config` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/get-config)
- `MACHINE_TYPE`：執行個體 VM 的 [機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)
- `METADATA`：要套用至此執行個體的自訂中繼資料；
  例如，若要指定啟動後指令碼，
  可以使用 `post-startup-script` 中繼資料標記，格式如下：
  `--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh`

  要啟用 JupyterLab 4 預覽版，請使用 `--metadata=enable-jupyterlab4-preview=true`。詳情請參閱 [JupyterLab 4 預覽版](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#jupyterlab-preview)。


執行下列指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project="cloud-notebooks-managed" \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --vm-image-project="cloud-notebooks-managed" `
    --vm-image-name=VM_IMAGE_NAME `
    --machine-type=MACHINE_TYPE `
    --metadata=METADATA
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --vm-image-project="cloud-notebooks-managed" ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA
```

<br />

如要進一步瞭解從指令列建立執行個體的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create)。

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 控制台中啟用 **Open JupyterLab** 連結。

## 後續步驟

- 進一步瞭解 [升級 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade)，確保執行個體只在您準備好時才升級。

- 瞭解如何 [監控執行個體的健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt)。
