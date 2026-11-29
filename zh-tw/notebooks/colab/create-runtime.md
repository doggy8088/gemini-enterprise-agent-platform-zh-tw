---
title: "建立執行階段"
original_title: "Create Runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-runtime"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何在 Colab Enterprise 中建立、啟動及刪除執行階段。

您可以建立執行階段，在組態與預設值不同的執行階段上執行程式碼。執行階段是依據執行階段範本建立的，範本包含機器類型和磁碟大小等規格。

如要進一步瞭解執行階段，請參閱[執行階段與執行階段範本](https://docs.cloud.google.com/colab/docs/runtimes.md.txt)。

## 開始之前

### 所需角色


若要取得在 Colab Enterprise 中建立執行階段所需的權限，

請要求管理員在專案上授予您 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseAdmin)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

## 建立執行階段

若要建立執行階段，您可以使用 Google Cloud 控制台或 Google Cloud CLI。

### 控制台

若要建立執行階段：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **Runtimes** 頁面。

   [前往 Runtimes](https://console.cloud.google.com/agent-platform/colab/runtimes)
2. 在 **Region** 選單中，選取要放置執行階段的區域。執行階段必須與使用它的筆記本位於相同區域。

3. 按一下 **Create**。

   系統會顯示 **Create Agent Platform runtime** 對話方塊。
4. 在 **Runtime template** 選單中，選取執行階段範本。如果未列出任何執行階段範本，請[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template)。

5. 在 **Runtime name** 欄位中，輸入執行階段的名稱。

6. 按一下 **Create**。

根據預設，建立執行階段時，您會自動取得啟動和刪除該執行階段所需的權限。

### gcloud


使用下列任何指令資料之前，請先進行以下取代：

- `DISPLAY_NAME`：執行階段的顯示名稱。
- `RUNTIME_TEMPLATE_ID`：執行階段範本的 ID。執行階段範本會指定執行階段的運算組態。
- `PROJECT_ID`：您的專案 ID。
- `REGION`：要放置執行階段的區域。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" \
    --runtime-template=RUNTIME_TEMPLATE_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" `
    --runtime-template=RUNTIME_TEMPLATE_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes create --display-name="DISPLAY_NAME" ^
    --runtime-template=RUNTIME_TEMPLATE_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

根據預設，建立執行階段時，您會自動取得啟動和刪除該執行階段所需的權限。

如要進一步瞭解從命令列建立執行階段範本的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes/create)。


<br />

## 啟動執行階段

若要啟動執行階段，您可以使用 Google Cloud 控制台或 gcloud CLI。

### 控制台

若要啟動執行階段：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **Runtimes** 頁面。

   [前往 Runtimes](https://console.cloud.google.com/agent-platform/colab/runtimes)
2. 在 **Region** 選單中，選取包含執行階段的區域。

3. 選取要啟動的執行階段。

4. 按一下 **Start**。

### gcloud


使用下列任何指令資料之前，請先進行以下取代：

- `RUNTIME_ID`：執行階段的 ID。
- `PROJECT_ID`：您的專案 ID。
- `REGION`：執行階段所在的區域。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes start RUNTIME_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

如要進一步瞭解從命令列建立執行階段範本的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/create)。


<br />

## 刪除執行階段

若要刪除執行階段，您可以使用 Google Cloud 控制台或 gcloud CLI。

### 控制台

若要刪除執行階段：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **Runtimes** 頁面。

   [前往 Runtimes](https://console.cloud.google.com/agent-platform/colab/runtimes)
2. 在 **Region** 選單中，選取包含執行階段的區域。

3. 選取要刪除的執行階段。

4. 按一下 **Delete**。

5. 按一下 **Confirm**。

### gcloud


使用下列任何指令資料之前，請先進行以下取代：

- `RUNTIME_ID`：執行階段的 ID。
- `PROJECT_ID`：您的專案 ID。
- `REGION`：執行階段所在的區域。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID \
    --project=PROJECT_ID \
    --region=REGION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID `
    --project=PROJECT_ID `
    --region=REGION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtimes delete RUNTIME_ID ^
    --project=PROJECT_ID ^
    --region=REGION
```

如要進一步瞭解從命令列建立執行階段範本的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes/delete)。


<br />

## 疑難排解

本節說明如何解決 Colab Enterprise 中建立執行階段的問題。

### 無法建立執行階段

這個問題發生在您無法建立執行階段時。另請參閱[無法建立預設執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-runtime#unable-to-create-default-runtime-no-template-create-permission)。最常見的原因如下：

#### 配額不足


如果您無法建立執行階段，可能是已超出 Compute Engine 執行階段配額。

Colab Enterprise 會使用 Compute Engine 配額來建立執行階段。詳情請參閱 [Compute Engine 配額與限制總覽](https://docs.cloud.google.com/compute/quotas-limits)。

若要解決這個問題，請[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。

<br />

#### 資源無法使用


嘗試建立執行階段時，會發生下列錯誤。

```
No available zone found for runtime RUNTIME_ID
for machine type MACHINE_TYPE
with accelerator type: ACCELERATOR. Please try again later.
```

如果筆記本所在區域內沒有可供機器類型組態使用的資源，就會發生這個錯誤。

若要解決這個問題，請嘗試下列任一方法：

- 在其他區域建立執行階段。
- 建立使用不同機器類型組態的執行階段範本，再依據新的執行階段範本建立執行階段。

<br />

#### 預設執行階段已存在


嘗試從預設執行階段範本建立執行階段時，如果預設執行階段已存在，就會發生下列錯誤。

```
Failed to create runtime

One click runtime already exists.
```

如果您嘗試從預設執行階段範本建立執行階段，Colab Enterprise 會嘗試建立預設執行階段。每位使用者、每個專案、每個區域只能有一個預設執行階段。如果預設執行階段已存在，Colab Enterprise 就無法建立另一個預設執行階段。

若要解決這個問題，請連線至現有的預設執行階段，或從非預設執行階段範本建立執行階段。

<br />

### 無法建立預設執行階段


Colab Enterprise 建立預設執行階段時，會先建立一個預設執行階段範本，用來產生預設執行階段。如果您嘗試建立預設執行階段，但沒有建立執行階段範本所需的權限，Colab Enterprise 就無法建立預設執行階段。

若要解決這個問題，請要求管理員授予您包含 `aiplatform.notebookRuntimeTemplates.create` 權限的角色。

<br />

## 後續步驟

- 進一步瞭解[執行階段與執行階段範本](https://docs.cloud.google.com/colab/docs/runtimes.md.txt)。
- [連線至執行階段](https://docs.cloud.google.com/colab/docs/connect-to-runtime.md.txt)。
- 瞭解如何[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template.md.txt)。
