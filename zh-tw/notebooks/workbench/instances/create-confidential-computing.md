---
title: "建立啟用 Confidential Computing 的執行個體"
original_title: "Create Confidential Computing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-confidential-computing"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何建立啟用 Confidential Computing 的 Gemini Enterprise Agent Platform Workbench 執行個體。

## 總覽

Confidential Computing 是透過硬體式可信執行環境 (TEE) 保護使用中資料的技術。TEE 是安全且隔離的環境，可防止應用程式和資料在使用時遭到未經授權的存取或修改。這項安全標準由 [Confidential Computing Consortium](https://confidentialcomputing.io/) 定義。

建立啟用 Confidential Computing 的 Agent Platform Workbench 執行個體時，新的 Agent Platform Workbench 執行個體就是一個 Confidential VM 執行個體。如需瞭解 Confidential VM 執行個體的相關資訊，請參閱 [Confidential VM 總覽](https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview)。

## 事前準備

<br />

### 必要角色


若要取得建立 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您專案層級的 [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner)（`roles/notebooks.runner`）IAM 角色。


如需瞭解授予角色的相關資訊，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 建立執行個體

您可以透過 Google Cloud 主控台、gcloud CLI 或 REST API，建立啟用 Confidential Computing 的執行個體：

### 主控台

若要建立啟用 Confidential Computing 的 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下**建立新執行個體**。

3. 在**新增執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**機器類型**部分，選取 N2D 機器類型。僅支援 N2D 機器類型。

5. 在**Confidential VM 服務**下方，選取**啟用 Confidential Computing**。

6. 在**啟用 Confidential Computing** 對話方塊中，按一下**啟用**。

7. 按一下**建立**。

   Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用**開啟 JupyterLab** 連結。

### gcloud

若要建立啟用 Confidential Computing 的 Agent Platform Workbench 執行個體，請使用 [`gcloud workbench instances create`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create) 指令，並將 `--confidential-compute-type` 設為 `SEV`。


使用下列任何指令資料之前，請先完成以下替換：

- `INSTANCE_NAME`：您的 Agent Platform Workbench 執行個體名稱；必須以字母開頭，後面最多可接 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的可用區
- `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)，例如：`n2d-standard-2`


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --machine-type=MACHINE_TYPE \
    --confidential-compute-type=SEV
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --machine-type=MACHINE_TYPE `
    --confidential-compute-type=SEV
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --machine-type=MACHINE_TYPE ^
    --confidential-compute-type=SEV
```

<br />

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 主控台中啟用**開啟 JupyterLab** 連結。

### REST

若要建立啟用 Confidential Computing 的 Agent Platform Workbench 執行個體，請使用 [`projects.locations.instances.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create.md.txt) 方法，並在 [`GceSetup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances.md.txt#gcesetup) 中加入 `confidentialInstanceConfig`。


使用任何請求資料之前，請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的可用區
- `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)，例如：`n2d-standard-2`


HTTP 方法和網址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances
```


請求 JSON 主體：

```
{
  "gce_setup": {
    "machine_type": "MACHINE_TYPE",
    "confidentialInstanceConfig": {
      "confidentialInstanceType": SEV
    }
  }
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances" | Select-Object -Expand Content
```

<br />

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 主控台中啟用**開啟 JupyterLab** 連結。

## 確認執行個體是否已啟用 Confidential Computing

若要確認 Agent Platform Workbench 執行個體是否已啟用 Confidential Computing，請執行下列操作：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在**執行個體名稱**欄中，按一下您要檢查的執行個體名稱。

   **執行個體詳細資料**頁面隨即開啟。
3. 在 **VM 詳細資料**旁邊，按一下**在 Compute Engine 中查看**。

4. 在 Compute Engine 詳細資料頁面中，**Confidential VM 服務**的值會顯示 `Enabled` 或 `Disabled`。

## 限制

建立或使用啟用 Confidential Computing 的 Agent Platform Workbench 執行個體時，適用下列限制：

- 僅支援 N2D 機器類型。請參閱 [N2D 機器類型](https://docs.cloud.google.com/compute/docs/general-purpose-machines#n2d_machine_types)。

- 僅支援 AMD SEV 機密運算技術。如需瞭解詳情，請參閱 [AMD SEV](https://docs.cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview#amd_sev)。

- 建立 Agent Platform Workbench 執行個體後，無法啟用或關閉 Confidential Computing。

## 計費

使用啟用 Confidential Computing 的 Agent Platform Workbench 執行個體時，系統會收取下列費用：

- Agent Platform Workbench 執行個體用量。請參閱 [Agent Platform 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#notebooks)。

- Confidential Computing 用量。請參閱 [Confidential VM 定價](https://cloud.google.com/confidential-computing/confidential-vm/pricing)。

## 後續步驟

- 若要使用筆記本協助您開始使用 Gemini Enterprise Agent Platform 和其他 Google Cloud 服務，請參閱 [Agent Platform 筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks)。
- 若要查看 Agent Platform Workbench 執行個體的健康狀態，請參閱[監控健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt)。
