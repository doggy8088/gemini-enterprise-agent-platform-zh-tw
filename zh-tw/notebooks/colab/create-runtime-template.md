---
title: "建立執行階段範本"
original_title: "Create Runtime Template"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-runtime-template"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何在 Colab Enterprise 中建立執行階段範本。

若要在筆記本中執行程式碼，您會使用一種稱為*執行階段* (runtime) 的運算資源。您可以使用預設執行階段，或使用從執行階段範本建立的執行階段。建立執行階段範本後，您可以設定範本，依據需求最佳化執行階段的效能、成本和其他特性。

進一步瞭解[執行階段與執行階段範本](https://docs.cloud.google.com/colab/docs/runtimes.md.txt)。

## 開始之前

### 所需角色


若要取得在 Colab Enterprise 中建立執行階段範本所需的權限，

請要求管理員在專案上授予您 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseAdmin)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

## 建立執行階段範本

若要建立執行階段範本，您可以使用 Google Cloud 控制台、Google Cloud CLI、REST API 或 Terraform。

### 控制台

若要建立執行階段範本：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **Runtime templates** 頁面。

   [前往 Runtime templates](https://console.cloud.google.com/agent-platform/colab/runtime-templates)
2. 按一下 **New template**。

   系統會顯示 **Create new runtime template** 對話方塊。

### 執行階段基本資訊

1. 在 **Runtime basics** 區段中，輸入 **Display name**。

2. 在 **Region** 選單中，選取要放置執行階段範本的區域。

3. 選用：新增執行階段範本的 **Description**。

4. 選用：若要新增標籤，請按一下 **Add label**，然後輸入 **Key** 與 **Value** 組合。若要新增更多標籤，請重複這個步驟。

5. 按一下 **Continue**。

### 設定運算資源

1. 在 **Configure compute** 區段中，於 **Machine type** 選單中選取機器類型。如要瞭解機器類型，請參閱 [機器系列資源與比較指南](https://docs.cloud.google.com/compute/docs/machine-resource)。

   如果您選取的機器類型有 GPU，請選取 **Accelerator type** 和 **Accelerator count**。如果無法選取想要的 GPU 數量，您可能需要提高配額。請參閱[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。
2. 在 **Data disk type** 選單中，選取磁碟類型。

3. 在 **Data disk size** 欄位中，輸入大小 (單位為 GB)。

4. 在 **Idle shutdown** 區段中：

   - 若要關閉閒置關機，請清除 **Enable idle shutdown**。

   - 若要變更閒置時間，請在 **Time of inactivity before shutdown (Minutes)** 中，將數字變更為您想要的閒置分鐘數。在 Google Cloud 控制台中，這項設定可以設為 10 到 1440 之間的任何整數值。

5. 按一下 **Continue**。

### 環境

1. 在 **Environment** 區段中，選取 **Environment**。預設值為 **Latest** (目前為 Python 3.13)。

2. 選用：在 **Post-startup script** 欄位中，輸入啟動後指令碼的 URI。如要進一步瞭解如何使用啟動後指令碼，請參閱[使用啟動後指令碼](https://docs.cloud.google.com/colab/docs/post-startup-script.md.txt)。

3. 選用：在啟動後指令碼網址下方，選取啟動後指令碼的行為。預設行為為 **Run once**。詳情請參閱[啟動後指令碼行為](https://docs.cloud.google.com/colab/docs/post-startup-script.md.txt#behavior)。

4. 選用：若要新增環境變數，請按一下 **Add env variable**，然後輸入 **Key** 與 **Value** 組合。若要新增更多環境變數，請重複這個步驟。

5. 按一下 **Continue**。

### 網路與安全性

1. 在 **Networking and security** 區段中，於 **Network** 選單中選取網路。如果未選取網路，系統會選取您的預設網路。

2. 在 **Subnetwork** 選單中，選取子網路。

3. 若要關閉公開網際網路存取權，請清除 **Enable public internet access**。

4. 若要關閉終端使用者憑證存取權，請清除 **Enable end-user credentials**。

### 完成建立執行階段範本

按一下 **Create**，完成建立執行階段範本。

您的執行階段範本會顯示在 **Runtime templates** 分頁的清單中。

### gcloud


使用下列任何指令資料之前，請先進行以下取代：

- `DISPLAY_NAME`：執行階段範本的顯示名稱。
- `PROJECT_ID`：您的專案 ID。
- `REGION`：要放置執行階段範本的區域。
- `MACHINE_TYPE`：執行階段要使用的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)。
- `ACCELERATOR_TYPE`：執行階段要使用的硬體加速器類型。
- `ACCELERATOR_COUNT`：執行階段要使用的加速器數量。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" \
    --project=PROJECT_ID \
    --region=REGION \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" `
    --project=PROJECT_ID `
    --region=REGION `
    --machine-type=MACHINE_TYPE `
    --accelerator-type=ACCELERATOR_TYPE `
    --accelerator-count=ACCELERATOR_COUNT
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud colab runtime-templates create --display-name="DISPLAY_NAME" ^
    --project=PROJECT_ID ^
    --region=REGION ^
    --machine-type=MACHINE_TYPE ^
    --accelerator-type=ACCELERATOR_TYPE ^
    --accelerator-count=ACCELERATOR_COUNT
```

如要進一步瞭解從命令列建立執行階段範本的指令，請參閱 [gcloud CLI 說明文件](https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtime-templates/create)。


### REST


使用任何請求資料之前，請先進行以下取代：

- `REGION`：要放置執行階段範本的區域。
- `PROJECT_ID`：您的專案 ID。
- `DISPLAY_NAME`：執行階段範本的顯示名稱。
- `MACHINE_TYPE`：執行階段要使用的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)。
- `ACCELERATOR_TYPE`：執行階段要使用的硬體加速器類型。
- `ACCELERATOR_COUNT`：執行階段要使用的加速器數量。


HTTP 方法與網址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates
```


請求 JSON 主體：

```
{
  "displayName": "DISPLAY_NAME",
  "machineSpec": {
    {
      "machineType": MACHINE_TYPE
      "acceleratorType": ACCELERATOR_TYPE,
      "acceleratorCount": ACCELERATOR_COUNT,
    }
  },
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (會自動為您登入 `gcloud` CLI)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/notebookRuntimeTemplates" | Select-Object -Expand Content
```
如果成功，回應主體會包含 [Operation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse.md.txt#Operation) 的執行個體。

詳情請參閱 [`notebookRuntimeTemplates.create` REST API 說明文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/create)。


<br />

## 授予執行階段範本存取權

建立執行階段範本後，您必須授予主體存取權，主體才能使用該範本。主體只有在具備下列條件時，才能從執行階段範本[建立執行階段](https://docs.cloud.google.com/colab/docs/create-runtime.md.txt)：

- 可存取執行階段範本。
- 具備建立執行階段所需的權限。

## 後續步驟

- 進一步瞭解[執行階段與執行階段範本](https://docs.cloud.google.com/colab/docs/runtimes.md.txt)。
- 瞭解如何依據執行階段範本[建立執行階段](https://docs.cloud.google.com/colab/docs/create-runtime.md.txt)。
