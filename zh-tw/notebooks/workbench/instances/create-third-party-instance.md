---
title: "使用第三方憑證建立執行個體"
original_title: "Create an instance with third party credentials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance"
lastmod: "2026-11-20T00:25:09+00:00"
---

# 使用第三方憑證建立執行個體

本頁說明如何使用第三方憑證建立 Gemini Enterprise Agent Platform Workbench 執行個體。

## 總覽

您可以使用 Workforce Identity Federation 提供的第三方憑證，建立並管理 Gemini Enterprise Agent Platform Workbench 執行個體。Workforce Identity Federation 會使用您的外部身分識別提供者 (IdP)，透過 Proxy 授予一群使用者存取 Agent Platform Workbench 執行個體的權限。

將 [員工集區主體](https://docs.cloud.google.com/iam/docs/workforce-identity-federation.md.txt#representing-workforce-users) 指派給 Agent Platform Workbench 執行個體的服務帳戶，即可授予存取 Agent Platform Workbench 執行個體的權限。

## 開始之前

1. 使用 [員工身分識別集區](https://docs.cloud.google.com/iam/docs/workforce-identity-federation#workforce-identity-pools) 設定您的 IdP。

<br />

### 建立執行個體的必要角色


要確保員工集區主體具備建立 Agent Platform Workbench 執行個體所需的權限，

請要求管理員在專案上授予員工集區主體 [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin) (`roles/notebooks.admin`) IAM 角色。


如要進一步瞭解授予角色的相關資訊，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


管理員或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予員工集區主體所需的權限。

### 使用第三方憑證的必要角色

您的員工集區主體需要具備特定權限，才能存取 Agent Platform Workbench 執行個體的服務帳戶。


要確保員工集區主體具備使用第三方憑證搭配 Agent Platform Workbench 執行個體所需的權限，

請要求管理員在建立執行個體時指定的服務帳戶上，授予員工集區主體下列 IAM 角色：

- [Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountTokenCreator) (`roles/iam.serviceAccountTokenCreator`)
- [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) (`roles/iam.serviceAccountUser`)


如要進一步瞭解授予角色的相關資訊，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


管理員或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予員工集區主體所需的權限。

## 使用第三方憑證建立執行個體

要確保 Agent Platform Workbench 執行個體包含 `byoid.googleusercontent.com` 網域，您必須執行下列其中一項操作：

- 使用 Google Cloud Workforce Identity Federation 控制台建立執行個體。

- 建立執行個體時使用 `enable_third_party_identity` 旗標。

您可以使用 Google Cloud 控制台或 gcloud CLI，透過第三方憑證建立 Gemini Enterprise Agent Platform Workbench：

### 控制台

1. 使用員工集區提供者登入 Google Cloud 控制台。

   [前往控制台](https://console.cloud.google/vertex-ai/)
2. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google/vertex-ai/workbench/instances)
3. 按一下 **Create new**。

4. 在 **New instance** 對話方塊中，按一下 **Advanced options**。

5. 在 **Create instance** 對話方塊的 **IAM and security** 部分，執行下列操作：

   1. 確認已選取 **Service account**。

   2. 清除 **Use default Compute Engine service account**，然後在 **Service account email** 欄位中，輸入與您的員工主體相關聯的服務帳戶電子郵件地址。

6. 按一下 **Create**。

   Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用 **Open JupyterLab** 連結。

### gcloud

請按照 [IAM 指南](https://docs.cloud.google.com/iam/docs/workforce-obtaining-short-lived-credentials.md.txt)，使用員工身分識別集區驗證 gcloud CLI。


使用下列任何指令資料之前，請先進行以下替換：

- `INSTANCE_NAME`：Agent Platform Workbench 執行個體的名稱；必須以字母開頭，後接最多 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：要放置執行個體的區域
- `VM_IMAGE_PROJECT`：VM 映像所屬 Google Cloud 專案的 ID，格式如下：`projects/IMAGE_PROJECT_ID`
- `VM_IMAGE_NAME`：完整的映像名稱；要尋找特定版本的映像名稱，請參閱 [尋找您想要的特定版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version#find_the_specific_version_that_you_want)
- `MACHINE_TYPE`：執行個體 VM 的 [機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)
- `METADATA`：要套用至此執行個體的自訂中繼資料；例如，若要指定啟動後指令碼，可以使用 `post-startup-script` 中繼資料標記，格式如下：`"--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh"`
- `SERVICE_ACCOUNT_EMAIL`：與您的員工主體相關聯的服務帳戶電子郵件地址


執行下列指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA \
    --service-account-email=SERVICE_ACCOUNT_EMAIL \
    --enable-third-party-identity 
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --vm-image-project=VM_IMAGE_PROJECT `
    --vm-image-name=VM_IMAGE_NAME `
    --machine-type=MACHINE_TYPE `
    --metadata=METADATA `
    --service-account-email=SERVICE_ACCOUNT_EMAIL `
    --enable-third-party-identity 
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --vm-image-project=VM_IMAGE_PROJECT ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA ^
    --service-account-email=SERVICE_ACCOUNT_EMAIL ^
    --enable-third-party-identity 
```

<br />

如要進一步瞭解從指令列建立執行個體的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create)。

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 控制台中啟用 **Open JupyterLab** 連結。

## 使用第三方憑證存取 JupyterLab

新的 Gemini Enterprise Agent Platform Workbench 執行個體會建立兩個不同的 Proxy URL，其網域如下：

- `byoid.googleusercontent.com`：此網域僅供使用員工身分識別集區進行驗證的使用者使用。其值儲存在執行個體的中繼資料欄位 `proxy-byoid-url` 中。此中繼資料值會在 [Google Cloud Workforce Identity Federation 控制台](https://docs.cloud.google.com/iam/docs/workforce-console-learn-more)（`console.cloud.google/`）中啟用 **Open JupyterLab** 連結。

- `googleusercontent.com`：此網域僅供使用預設 Google 第一方驗證進行驗證的使用者使用。其值儲存在執行個體的中繼資料欄位 `proxy-url` 中。此中繼資料值會在 Google Cloud 控制台（`console.cloud.google.com`）中啟用 **Open JupyterLab** 連結。

## 後續步驟

- 要進一步瞭解可用於佈建筆記本的第三方主體，請參閱 [Workforce Identity Federation](https://docs.cloud.google.com/iam/docs/workforce-identity-federation.md.txt#what-is-wfif)。
