---
title: "建立執行個體"
original_title: "Create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何使用 Google Cloud 主控台或 Google Cloud CLI 建立 Gemini Enterprise Agent Platform Workbench 執行個體。建立執行個體時，您可以設定執行個體的硬體、加密類型、網路及其他詳細資料。

## 事前準備

建立 Agent Platform Workbench 執行個體之前，您必須完成下列步驟：

<br />

> [!NOTE]
> **注意：** [Notebooks API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest.md.txt) 可讓您管理 Agent Platform Workbench 資源。如需管理 Agent Platform 資源，請參閱 [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)。

### 必要角色


若要取得建立及管理 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您專案層級的 [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin)（`roles/notebooks.admin`）IAM 角色。


如需瞭解授予角色的相關資訊，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 建立執行個體

您可以透過 Google Cloud 主控台、gcloud CLI 或 Terraform 建立 Agent Platform Workbench 執行個體：

### 主控台

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下**建立新執行個體**。

3. 在**新增執行個體**對話方塊中，按一下**進階選項**。

4. 在**建立執行個體**對話方塊的**詳細資料**部分，為新執行個體提供下列資訊：

   - **名稱**：為新執行個體提供名稱。名稱必須以字母開頭，後面最多可接 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾。
   - **區域**和**可用區**：為新執行個體選取區域和可用區。為獲得最佳網路效能，請選取距離您最近的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#instances)。
   - **標籤**：選填。為執行個體提供自訂鍵值標籤。
   - **網路標記**：選填。為執行個體提供[網路標記](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-tags)。
5. 在**環境**部分，提供下列資訊：

   - **JupyterLab 版本**：選取 JupyterLab 版本。
   - **版本**：使用最新版本或先前版本的 Agent Platform Workbench 執行個體。
   - **啟動後指令碼**：選填。按一下**瀏覽**，選取要在建立執行個體後執行一次的指令碼。路徑必須是網址或 Cloud Storage 路徑，例如：`gs://PATH_TO_FILE/FILE_NAME`。
   - **中繼資料**：選填。為執行個體提供自訂中繼資料鍵。
6. 在**機器類型**部分，提供下列資訊：

   - **機器類型**：選取新執行個體的 CPU 數量和記憶體容量。Agent Platform Workbench 會為您選取的每種機器類型提供每月費用預估。
   - **GPU**：選填。如果您需要 GPU，請選取新執行個體的 **GPU 類型**和 **GPU 數量**。您要使用的加速器類型必須在執行個體的可用區中提供。若要瞭解各可用區的加速器供應情形，請參閱 [GPU 區域和可用區供應情形](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones)。如需瞭解不同 GPU 的相關資訊，請參閱 [Compute Engine 上的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt)。

     > [!NOTE]
     > **注意：** 建立執行個體後，您仍可修改執行個體的機器類型和 GPU 設定。如需瞭解詳情，請參閱[變更 Agent Platform Workbench 執行個體的機器類型並設定 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/change-machine-type)。

   - **Shielded VM**：選填。選取或清除下列核取方塊：

     - **Secure Boot**
     - **虛擬信任平台模組 (vTPM)**
     - **完整性監控**

     > [!NOTE]
     > **注意：** **Secure Boot** 與最新版 `workbench-instances-YYMM` VM 映像檔和 `workbench-container-YYMM` 自訂容器上的 GPU 相容。

   - **閒置關機**：選填。

     - 若要變更關機前的閒置分鐘數，請在**閒置多久後關機（分鐘）**欄位中，將值變更為 10 到 1440 之間的整數。

     - 若要關閉閒置關機，請清除**啟用閒置關機**核取方塊。

7. 在**磁碟**部分，提供下列資訊：

   - **磁碟**：選填。若要變更預設資料磁碟設定，請選取**資料磁碟類型**和**資料磁碟大小（GB）**。如需瞭解磁碟類型的相關資訊，請參閱[儲存空間選項](https://docs.cloud.google.com/compute/docs/disks.md.txt#introduction)。

   - **刪除至垃圾桶**：選填。勾選此核取方塊，即可使用作業系統預設的垃圾桶行為，如果您使用預設的垃圾桶行為，使用 JupyterLab 使用者介面刪除的檔案可以復原，但這些已刪除的檔案確實會佔用磁碟空間。

   - **加密**：選取 **Google 代管加密金鑰**或**客戶自行管理的加密金鑰 (CMEK)**。若要使用 CMEK，請參閱[客戶自行管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt)。

8. 在**網路**部分，提供下列資訊：

   - **網路**：調整網路選項，以使用目前專案中的網路，或使用主專案中已設定的[共用 VPC 網路](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt)。如果您在主專案中使用[共用 VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt)，還必須將 [Compute Network User 角色](https://docs.cloud.google.com/compute/docs/access/iam.md.txt#compute.networkUser)（`roles/compute.networkUser`）授予服務專案中的 [Notebooks 服務代理](https://docs.cloud.google.com/iam/docs/service-agents#cloud-ai-platform-notebooks-service-account)。

     1. 在**網路**欄位中，選取您要使用的網路。只要網路已啟用 [Private Google Access](https://docs.cloud.google.com/vpc/docs/private-google-access.md.txt) 或可存取網際網路，您就可以選取 VPC 網路。如需瞭解詳情，請參閱[網路設定選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options)。

     2. 在**子網路**欄位中，選取您要使用的子網路。

     3. 若要關閉外部 IP 位址，請清除**指派外部 IP 位址**核取方塊。

        > [!NOTE]
        > **注意：** 如果您停用**指派外部 IP 位址**，請務必從[網路設定選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#network-options)一節新增 DNS 項目。

     4. 若要關閉 Proxy 存取，請清除**允許 Proxy 存取**核取方塊。

        > [!NOTE]
        > **注意：** 如果您關閉 Proxy 存取，必須[使用 SSH 連線至執行個體的 JupyterLab 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access)。

9. 在 **IAM 與安全性**部分，提供下列資訊：

   - **IAM 與安全性**：若要授予執行個體 JupyterLab 介面的存取權，請完成下列其中一個步驟：

     - 若要透過服務帳戶授予 JupyterLab 存取權，請選取**服務帳戶**。

       > [!CAUTION]
       > **注意：** 建立執行個體後，您無法變更指定的服務帳戶，無論是直接變更或修改底層 Compute Engine VM 皆然。若要使用其他服務帳戶，您必須建立指定所需服務帳戶的新執行個體。

       - 若要使用預設 Compute Engine 服務帳戶，請選取**使用預設 Compute Engine 服務帳戶**。

       - 若要使用自訂服務帳戶，請清除**使用預設 Compute Engine 服務帳戶**核取方塊，然後在**服務帳戶電子郵件**欄位中輸入自訂服務帳戶電子郵件地址。

     - 若要授予單一使用者存取 JupyterLab 介面的權限，請執行下列操作：

       1. 選取**單一使用者**，然後在**使用者電子郵件**欄位中輸入您要授權的使用者帳戶。如果指定的使用者不是執行個體的建立者，您必須將 [Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions#user-role)（`roles/iam.serviceAccountUser`）授予指定使用者，套用於執行個體的服務帳戶。

       2. 您的執行個體會使用服務帳戶與 Google Cloud 服務和 API 互動。

          - 若要使用預設 Compute Engine 服務帳戶，請選取**使用預設 Compute Engine 服務帳戶**。

          - 若要使用自訂服務帳戶，請清除**使用預設 Compute Engine 服務帳戶**核取方塊，然後在**服務帳戶電子郵件**欄位中輸入自訂服務帳戶電子郵件地址。

     > [!NOTE]
     > **注意：** 若要透過服務帳戶或單一使用者選項授予執行個體存取權，您必須使用個人使用者帳戶電子郵件地址。不支援群組存取權。

     如需瞭解授予存取權的相關資訊，請參閱[管理存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access.md.txt)。
   - **安全性選項**：選取或清除下列核取方塊：

     - **執行個體的 Root 存取權**
     - **nbconvert**
     - **檔案下載**
     - **終端機存取權**
10. 在**系統健康狀態**部分，提供下列資訊：

    - **環境升級與系統健康狀態**：若要自動升級至新發布的環境版本，請選取**環境自動升級**並完成**升級排程**。

    - 在**回報**中，選取或清除下列核取方塊：

      - **回報系統健康狀態**
      - **將自訂指標回報至 Cloud Monitoring**
      - **安裝 Cloud Monitoring**
      - **回報必要 Google 網域的 DNS 狀態**
11. 按一下**建立**。

    Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會啟用**開啟 JupyterLab** 連結。

### gcloud


使用下列任何指令資料之前，請先完成以下替換：

- `INSTANCE_NAME`：您的 Agent Platform Workbench 執行個體名稱；必須以字母開頭，後面最多可接 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾
- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的可用區
- `VM_IMAGE_PROJECT`：VM 映像檔所屬 Google Cloud 專案的 ID；支援映像檔的預設 Google Cloud 專案 ID 為 `cloud-notebooks-managed`
- `VM_IMAGE_NAME`：映像檔名稱；若要尋找特定版本的映像檔名稱，請參閱[尋找特定版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version#find_the_specific_version_that_you_want)
- `MACHINE_TYPE`：執行個體 VM 的[機器類型](https://docs.cloud.google.com/compute/docs/machine-resource.md.txt)
- `METADATA`：要套用至此執行個體的自訂中繼資料；例如，若要指定啟動後指令碼，可以使用 `post-startup-script` 中繼資料標記，格式如下：
  `--metadata=post-startup-script=gs://BUCKET_NAME/hello.sh`

  若要啟用 JupyterLab 4 預覽版，請使用 `--metadata=enable-jupyterlab4-preview=true`。如需瞭解詳情，請參閱 [JupyterLab 4 預覽版](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#jupyterlab-preview)。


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
    --vm-image-project=VM_IMAGE_PROJECT \
    --vm-image-name=VM_IMAGE_NAME \
    --machine-type=MACHINE_TYPE \
    --metadata=METADATA
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    --vm-image-project=VM_IMAGE_PROJECT `
    --vm-image-name=VM_IMAGE_NAME `
    --machine-type=MACHINE_TYPE `
    --metadata=METADATA
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證和專案初始化 Google Cloud CLI。

```bash
gcloud workbench instances create INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    --vm-image-project=VM_IMAGE_PROJECT ^
    --vm-image-name=VM_IMAGE_NAME ^
    --machine-type=MACHINE_TYPE ^
    --metadata=METADATA
```

<br />

如需瞭解從指令列建立執行個體的指令相關資訊，請參閱 [gcloud CLI 文件](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/create)。

Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 主控台中啟用**開啟 JupyterLab** 連結。

### Terraform

下列範例使用 [`google_workbench_instance`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/workbench_instance) Terraform 資源，建立名為 `workbench-instance-example` 的 Agent Platform Workbench 執行個體。

<br />

若要瞭解如何套用或移除 Terraform 設定，請參閱[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

<br />

```terraform
resource "google_workbench_instance" "default" {
  name     = "workbench-instance-example"
  location = "us-central1-a"

  gce_setup {
    machine_type = "n1-standard-1"
    accelerator_configs {
      type       = "NVIDIA_TESLA_T4"
      core_count = 1
    }
    vm_image {
      project = "cloud-notebooks-managed"
      family  = "workbench-instances"
    }
  }
}
```

## 變更現有執行個體的 JupyterLab 版本

本節說明如何使用 Google Cloud 主控台或 gcloud CLI，變更執行個體的 JupyterLab 版本。

### 主控台

若要變更現有執行個體的 JupyterLab 版本，請執行下列操作：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. [關閉執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down.md.txt)。

3. 按一下執行個體名稱，開啟**執行個體詳細資料**頁面。

4. 在**系統**分頁中，執行下列其中一項操作：

   - 若要啟用 JupyterLab 3，請清除**啟用 JupyterLab 4** 核取方塊。

   - 若要啟用 JupyterLab 4，請保持**啟用 JupyterLab 4** 核取方塊為選取狀態。

5. 按一下**提交**。

6. 若要重新啟動執行個體，請選取執行個體並按一下**啟動**。

### gcloud

您可以使用下列指令，變更現有執行個體的 JupyterLab 版本：

```bash
gcloud workbench instances update INSTANCE_NAME \
    --project="PROJECT_ID" \
    --location="LOCATION" \
    --metadata=enable-jupyterlab4=ENABLEMENT_BOOLEAN
```

請替換下列項目：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：您要建立執行個體的可用區
- `INSTANCE_NAME`：您的 Agent Platform Workbench 執行個體名稱
-
  `ENABLEMENT_BOOLEAN`：請使用下列其中一個值：

  - `false`：切換至 JupyterLab 3。
  - `true`：切換至 JupyterLab 4。根據預設，JupyterLab 4 為啟用狀態。

## JupyterLab 4 的限制

在 JupyterLab 4 中排程筆記本執行時，Agent Platform Workbench 會將筆記本目前狀態的副本儲存在 Cloud Storage 中，然後依照排程執行這份副本。如果您編輯原始筆記本，必須建立新的排程來執行更新後的版本。

## 網路設定選項

Agent Platform Workbench 執行個體必須存取 VPC 網路以外的服務端點。

您可以透過下列其中一種方式提供存取權：

- 為執行個體指派外部 IP 位址。建立新執行個體時，系統預設會這麼做。請確認您的環境符合[存取 Google API 和服務的規定](https://docs.cloud.google.com/vpc/docs/access-apis-external-ip#requirements)。

- 將執行個體連線至已啟用 [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt) 的子網路。請確認您的環境符合 [Private Google Access 的規定](https://docs.cloud.google.com/vpc/docs/configure-private-google-access#requirements)。

如果您使用 `private.googleapis.com` 或 `restricted.googleapis.com` VIP 來提供服務端點的存取權，請[為每個必要的服務端點新增 DNS 項目](https://docs.cloud.google.com/vpc/docs/configure-private-google-access#config-domain)：

- `notebooks.cloud.google.com`
- `notebooks.googleapis.com`
- `*.notebooks.byoid.googleusercontent.com`
- `*.notebooks.cloud.google.com`
- `*.notebooks.googleusercontent.com`
- `*.kernels.googleusercontent.com`

如果您使用 Private Service Connect，必須為這些網域建立私人 DNS 區域，例如 `kernels.googleusercontent.com`。請將網域和萬用字元（例如 `*.kernels.googleusercontent.com`）對應至 Private Service Connect 端點的內部 IP 位址。

如果您使用[第三方憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance.md.txt)，必須使用 `restricted.googleapis.com` 並新增下列 DNS 項目：

- `*.byoid.googleusercontent.com`

### Private Service Connect 的 VPC Service Controls 考量事項

如果您的環境使用 VPC Service Controls，必須將代管 Private Service Connect 端點的專案納入與服務專案相同的服務範圍。這個端點代管專案可以是共用 VPC 主專案或全域轉運中樞專案。

如果沒有這項設定，VPC Service Controls 會封鎖從 JupyterLab UI 連線至必要網域（例如 `*.kernels.googleusercontent.com`）的連線。之所以會封鎖，是因為 JupyterLab UI 使用 Kernels Mixer 反向 Proxy，因而觸發 `NETWORK_NOT_IN_SAME_SERVICE_PERIMETER` 違規。

> [!NOTE]
> **注意：** 使用 Agent Platform 搭配 Private Google Access 存取 Google Cloud API 時，必須將執行個體設定為略過任何網頁 Proxy 或其他網路流量檢查或篩選裝置（例如次世代防火牆），以存取 [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt) 文件中所列網域內的任何主機名稱。

## 網路標記

新建立的 Agent Platform Workbench 執行個體會自動獲指派 `deeplearning-vm` 和 `notebook-instance` 網路標記。

![主控台導覽選單的「虛擬機器」部分，已選取「VM 執行個體」，顯示目前指派的網路標記。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/notebook-network-tags.png)

這些標記可讓您透過在 VPC 網路防火牆規則中參照標記，來管理 Agent Platform Workbench 執行個體的進出網路存取權。如需瞭解網路標記的相關資訊，請參閱[新增網路標記](https://docs.cloud.google.com/vpc/docs/add-remove-network-tags.md.txt)。

若要查看 Agent Platform Workbench 執行個體的網路標記，請執行下列操作：

1. 在 Google Cloud 主控台中，前往 **VM 執行個體**頁面。

   [前往 VM 執行個體](https://console.cloud.google.com/compute/instances)
2. 按一下執行個體的名稱。

3. 在**網路**部分中，找到**網路標記**。

## 疑難排解

如果您在建立執行個體時遇到問題，請參閱[疑難排解 Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#instances)，瞭解常見問題的解決方法。

## 後續步驟

- 若要使用筆記本協助您開始使用 Gemini Enterprise Agent Platform 和其他 Google Cloud 服務，請參閱 [Agent Platform 筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks)。
- [建立啟用 Confidential Computing 的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-confidential-computing)。
- 若要查看 Agent Platform Workbench 執行個體的健康狀態，請參閱[監控健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt)。
- 如需簡化 Agent Platform 網路設定的 Terraform 解決方案，請參閱[簡化雲端網路設定解決方案](https://github.com/GoogleCloudPlatform/cloudnetworking-config-solutions)。
- 您可以使用私人 IP 建立 Agent Platform Workbench 執行個體。如需 Terraform 解決方案，請參閱 [Workbench](https://github.com/GoogleCloudPlatform/cloudnetworking-config-solutions/tree/main/execution/06-consumer/Workbench)。
- 若要進一步瞭解授予存取權，請參閱[管理存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access.md.txt)。
- 若要使用 CMEK，請參閱 [CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt)。
