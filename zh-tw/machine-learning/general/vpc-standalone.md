---
title: "獨立 VPC"
original_title: "VPC Standalone"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-standalone"
lastmod: "2026-11-20T00:25:16+00:00"
---

本教學適用於企業資料科學家、研究人員與
網路管理員，說明如何透過在虛擬私人雲端（VPC）網路中建立
Agent Platform Workbench 執行個體來保護該執行個體。

[*VPC 網路*](https://docs.cloud.google.com/vpc/docs/overview.md.txt)是實體網路的虛擬版本，
實作於 Google 的正式網路內部。它是私人網路，
擁有自己的私人 IP 位址、子網路與網路閘道。
在企業中，VPC 網路用於透過控制其他網路與網際網路的存取來保護
資料與執行個體。

本教學中的 VPC 網路是獨立網路。
不過，您可以將一個專案（稱為主機專案）的 VPC 網路共用給
Google Cloud 機構中的其他專案。
如要進一步瞭解應使用哪種 VPC 網路，請參閱
[單一 VPC 網路與共用 VPC](https://cloud.google.com/architecture/best-practices-vpc-design#single_vpc_network_and)。

遵循網路安全性最佳做法，
本教學中的 VPC
網路結合使用
[Cloud Router](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/overview.md.txt)、
[Cloud NAT](https://docs.cloud.google.com/nat/docs/overview.md.txt) 與
[Private Google Access](https://docs.cloud.google.com/vpc/docs/private-google-access.md.txt)，
以下列方式保護執行個體：

- Agent Platform Workbench 執行個體沒有外部 IP 位址。
- 執行個體可透過區域性 Cloud Router 與 Cloud NAT 閘道對外存取網際網路，以便安裝軟體套件或其他相依性。Cloud NAT 允許對外連線以及這些連線的傳入回應，但*不*允許來自網際網路未經請求的傳入請求。
- 執行個體使用 Private Google Access 來連線至 Google API 與服務的外部 IP 位址。

本教學還會說明如何執行下列操作：

- 建立啟動後指令碼，以便在新建的 Agent Platform Workbench 執行個體中自動複製 GitHub 存放區。
- 使用 [Cloud Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt) 監控 Agent Platform Workbench 執行個體。
- 使用 [Compute Engine](https://docs.cloud.google.com/compute/docs/instances/schedule-instance-start-stop.md.txt) API 自動啟動與停止執行個體，以最佳化成本。

![位於 VPC 網路中的 Agent Platform Workbench 執行個體架構圖。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/images/vertex-netsec-codelab1.png)

## 目標

- 建立 VPC 網路，並新增已啟用 Private Google Access 的子網路。
- 為 VPC 網路建立 Cloud Router 與 Cloud NAT。
- 在子網路中建立 Agent Platform Workbench 執行個體，並使用啟動後指令碼複製 [Google Cloud Generative AI](https://github.com/GoogleCloudPlatform/generative-ai/) GitHub 存放區。
- 為執行個體啟用 Cloud Monitoring。
- 建立 VM 執行個體排程並將其附加至執行個體。

## 費用


在本文件中，您會使用下列 Google Cloud 計費元件：


- [Cloud NAT](https://docs.cloud.google.com/nat/pricing)
- [Compute Engine](https://cloud.google.com/compute/all-pricing)
- [Cloud Storage](https://docs.cloud.google.com/storage/pricing)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)
- [Virtual Private Cloud](https://docs.cloud.google.com/vpc/pricing)


如要根據預計用量產生費用估算，
請使用[定價計算機](https://docs.cloud.google.com/products/calculator)。
新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)資格。

<br />

完成本文件中所述的工作後，您可以刪除建立的資源，以避免
繼續計費。如需更多資訊，請參閱
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-standalone.md.txt#clean-up)。

## 開始之前

1. 在 Google Cloud 控制台中，前往專案選取器頁面。

   [前往專案選取器](https://console.cloud.google.com/projectselector2/home/dashboard)
2. 選取或建立 Google Cloud 專案。

   **選取或建立專案所需的角色**
   - **選取專案**：選取專案不需要特定的 IAM 角色，您可以選取已授予您角色的任何專案。
   - **建立專案**：如要建立專案，您需要具備 Project Creator 角色（`roles/resourcemanager.projectCreator`），其中包含 `resourcemanager.projects.create` 權限。[瞭解如何授予
     角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。
3.
   [確認已為您的 Google Cloud 專案啟用計費功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

4. 開啟 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor.md.txt) 以執行本教學中列出的指令。Cloud Shell 是 Google Cloud 的互動式 Shell 環境，可讓您透過網頁瀏覽器管理專案與資源。
[前往 Cloud Shell](https://ssh.cloud.google.com/cloudshell/editor)
5. 在 Cloud Shell 中，將目前的專案設為您的 Google Cloud 專案 ID，並將相同的專案 ID 存入 `projectid` Shell 變數：

   ```
     projectid="PROJECT_ID"
     gcloud config set project ${projectid}
   ```
   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。如有需要，您可以在 Google Cloud 控制台中找到專案 ID。如需更多資訊，請參閱[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。
6.


   啟用 IAM、Compute Engine、Notebooks、Cloud Storage 與 Agent Platform API（如果尚未啟用）：


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您
   建立了專案，那麼您可能已透過
   Owner 角色（`roles/owner`）擁有這項權限。否則，您可以透過
   Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable iam.googleapis.com  compute.googleapis.com notebooks.googleapis.com storage.googleapis.com aiplatform.googleapis.com
   ```
7. 如果您不是專案擁有者，請要求專案擁有者授予您 [Project IAM Admin (roles/resourcemanager.projectIamAdmin)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj.md.txt#resourcemanager.projectIamAdmin) 角色。您必須具備此角色，才能在下一步授予 IAM 角色。
8.
   將角色授予您的使用者帳戶。針對下列每個
   IAM 角色，各執行一次下列指令：
   `roles/aiplatform.user,
   roles/compute.networkAdmin, roles/compute.securityAdmin,
   roles/compute.instanceAdmin, roles/monitoring.viewer, roles/notebooks.admin,
   roles/resourcemanager.projectIamAdmin,
   roles/iam.serviceAccountAdmin, roles/iam.serviceAccountUser,
   roles/storage.Admin`

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替換下列項目：
   - `PROJECT_ID`：您的專案 ID。
   - `USER_IDENTIFIER`：您使用者帳戶的識別碼。例如 `myemail@example.com`。
   - `ROLE`：您授予使用者帳戶的 IAM 角色。

## 建立並設定獨立 VPC

1. 建立名為 `securevertex-vpc` 的 VPC 網路：

   ```bash
   gcloud compute networks create securevertex-vpc --subnet-mode=custom
   ```
2. 建立名為 `securevertex-subnet-a` 的子網路，其主要 IPv4 範圍為
   `10.10.10.0/29`：

   ```bash
   gcloud compute networks subnets create securevertex-subnet-a --range=10.10.10.0/29 --network=securevertex-vpc --region=us-central1 --enable-private-ip-google-access
   ```

   您可以為 `--range` 參數提供不同的值。
   不過，單一筆記本的最小前置長度為 29。
   如需更多資訊，
   請參閱 [IPv4 子網路範圍](https://docs.cloud.google.com/vpc/docs/subnets.md.txt#ipv4-ranges)。
3. 建立名為 `cloud-router-us-central1` 的區域性 Cloud Router：

   ```bash
   gcloud compute routers create cloud-router-us-central1 --network securevertex-vpc --region us-central1
   ```
4. 建立名為 `cloud-nat-us-central1` 的區域性 Cloud NAT 閘道：

   ```bash
   gcloud compute routers nats create cloud-nat-us-central1 --router=cloud-router-us-central1 --auto-allocate-nat-external-ips --nat-all-subnet-ip-ranges --region us-central1
   ```

## 建立 Cloud Storage 儲存桶

在本節中，您會建立 Cloud Storage 儲存桶，以存放啟動後指令碼，
供您在建立新的 Agent Platform Workbench 執行個體時執行。

1. 建立 Cloud Storage 儲存桶：

   ```bash
   gcloud storage buckets create --location=us-central1 --uniform-bucket-level-access gs://BUCKET_NAME
   ```

   將 <var translate="no">BUCKET_NAME</var> 替換為唯一的儲存桶名稱。
2. 設定 `BUCKET_NAME` Shell 變數，並確認其輸入正確：

   ```bash
   BUCKET_NAME=BUCKET_NAME
   echo $BUCKET_NAME
   ```

## 建立並上傳啟動後指令碼

在本節中，您會建立啟動後指令碼，將 GitHub
存放區複製到新的 Agent Platform Workbench 執行個體中。

1. 如要建立指令碼，請使用
   [`vim`](https://www.cs.cmu.edu/%7E15131/f17/topics/vim/vim-cheatsheet.pdf)
   或 [`nano`](https://www.nano-editor.org/dist/latest/cheatsheet.html)
   等文字編輯器建立 `poststartup.sh` 檔案。您需要在
   指令前方加上 `sudo`，
   才能取得寫入檔案的權限，例如：

   ```bash
   sudo vim poststartup.sh
   ```
2. 將下列 Shell 指令碼貼入檔案：

   ```bash
   #! /bin/bash
   echo "Current user: id" >> /tmp/notebook_config.log 2>&1
   echo "Changing dir to /home/jupyter" >> /tmp/notebook_config.log 2>&1
   cd /home/jupyter
   echo "Cloning generative-ai from github" >> /tmp/notebook_config.log 2>&1
   su - jupyter -c "git clone https://github.com/GoogleCloudPlatform/generative-ai.git" >> /tmp/notebook_config.log 2>&1
   echo "Current user: id" >> /tmp/notebook_config.log 2>&1
   echo "Installing python packages" >> /tmp/notebook_config.log 2&1
   su - jupyter -c "pip install --upgrade --no-warn-conflicts --no-warn-script-location --user \
        google-cloud-bigquery \
        google-cloud-pipeline-components \
        google-cloud-aiplatform \
        seaborn \
        kfp" >> /tmp/notebook_config.log 2>&1
   ```
3. 儲存檔案的方式如下：

   - 如果使用 `vim`，請按下 `Esc` 鍵，然後輸入 `:wq` 以儲存檔案並結束。
   - 如果使用 `nano`，請輸入 `Control+O` 並按下 `Enter` 以儲存檔案，然後輸入 `Control+X` 以結束。
4. 將檔案上傳至您的 Cloud Storage 儲存桶：

   ```bash
   gcloud storage cp poststartup.sh gs://BUCKET_NAME
   ```

## 建立自訂服務帳戶

建立 Agent Platform Workbench 執行個體時，我們強烈
建議您清除**使用 Compute Engine 預設服務帳戶**
核取方塊，並指定自訂服務帳戶。如果貴機構未強制執行 `iam.automaticIamGrantsForDefaultServiceAccounts`
機構政策限制，Compute Engine 預設服務帳戶
（因此也包括您指定為執行個體使用者的任何人）會被授予專案的 Editor 角色
（`roles/editor`）。如要關閉此行為，
請參閱[停用對預設服務帳戶的自動角色授予](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts#disable_service_account_default_grants)。

1. 建立名為 `workbench-sa` 的自訂服務帳戶：

   ```bash
   gcloud iam service-accounts create workbench-sa \
       --display-name="workbench-sa"
   ```
2. 將 Storage Object Viewer IAM 角色指派給服務
   帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/storage.objectViewer"
   ```
3. 將 Monitoring Metric Writer IAM 角色指派給服務
   帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/monitoring.metricWriter"
   ```
4. 將 Agent Platform User IAM 角色指派給服務
   帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:workbench-sa@$projectid.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```

## 建立 Agent Platform Workbench 執行個體

在本節中，您會建立 Agent Platform Workbench 執行個體。建立執行個體時，您建立的啟動後指令碼會自動執行。

1. 在 Google Cloud 控制台中，前往 **Agent Platform Workbench** 頁面中的**執行個體**
   分頁。

   [前往 Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下**建立**，然後
   按一下**進階選項**。

   **新增執行個體**頁面隨即開啟。
3. 在**新增執行個體**頁面上，
   於**詳細資料**區段中，提供新執行個體的下列資訊，然後按一下**繼續**：

   - **名稱**：為新執行個體提供名稱，或接受預設值。
   - **區域**：選取 **us-central1**。
   - **可用區**：選取 **us-central1-a**。
4. 在**環境**區段中，提供下列資訊，然後按一下**繼續**：

   - **啟動後指令碼**：按一下**瀏覽**，按一下儲存桶名稱旁的**檢視子資源**，按一下 `poststartup.sh`，然後按一下**選取**。
5. 在**機器類型**區段中，提供下列資訊，然後按一下**繼續**：

   - **Shielded VM**：選取下列核取方塊：

     - **Secure Boot**
     - **Virtual Trusted Platform Module (vTPM)**
     - **完整性監控**
6. 在**磁碟**區段中，確認已選取**Google 代管加密金鑰**，
   然後按一下**繼續**：

7. 在**網路**區段中，提供下列資訊，然後按一下**繼續**：

   - **網路**：選取**此專案中的網路**，並完成
     下列步驟：

     1. 在**網路**欄位中，選取 **securevertex-vpc**。

     2. 在**子網路**欄位中，選取 **securevertex-subnet-a**。

     3. 清除**指派外部 IP 位址**核取方塊。不指派
        外部 IP 位址可防止
        執行個體接收來自網際網路或其他 VPC 網路未經請求的通訊。

     4. 選取**允許 Proxy 存取**核取方塊。

8. 在 **IAM 與安全性**區段中，提供下列資訊，然後按一下
   **繼續**：

   - **IAM 與安全性**：如要授予單一使用者存取執行個體
     JupyterLab 介面的權限，請完成下列步驟：

     1. 選取**單一使用者**。
     2. 在**使用者電子郵件**欄位中，輸入單一使用者帳戶的電子郵件地址。如果您是為他人建立執行個體，適用下列條件：
        - 您（執行個體建立者）無法存取執行個體的 JupyterLab 介面。但您仍可控制執行個體，可以啟動、停止或刪除它。
        - 建立執行個體後，您需要將 Service Account User 角色（`roles/iam.serviceAccountUser`）授予執行個體服務帳戶上的使用者。請參閱[選用：將 Service Account User 角色授予執行個體使用者](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-standalone.md.txt#grant-sa-user-role)。
     3. 清除**使用 Compute Engine 預設服務帳戶**核取方塊。此步驟很重要，因為 Compute Engine 預設服務帳戶（因此也包括您剛才指定的單一使用者）可能擁有專案的 Editor 角色（`roles/editor`）。
     4. 在**服務帳戶電子郵件**欄位中，輸入下列內容，
        將 <var translate="no">PROJECT_ID</var> 替換為專案 ID：

        ```text
        workbench-sa@PROJECT_ID.iam.gserviceaccount.com
        ```

        （這是您稍早建立的自訂服務
        帳戶電子郵件地址。）此服務帳戶的權限有限。

        如要進一步瞭解授予存取權，請參閱
        [管理 Agent Platform Workbench 執行個體 JupyterLab 介面的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.md.txt)。
   - **安全性選項**：清除下列核取方塊：

     - **執行個體的根存取權**

     選取下列核取方塊：
     - **nbconvert**：[`nbconvert`](https://nbconvert.readthedocs.io/en/latest/) 可讓使用者將筆記本檔案匯出並下載為其他檔案類型，例如 HTML、PDF 或 LaTeX。[Google Cloud Generative AI](https://github.com/GoogleCloudPlatform/generative-ai/) GitHub 存放區中的某些筆記本需要這項設定。

     清除下列核取方塊：
     - **檔案下載**

     選取下列核取方塊，除非您處於正式環境：
     - **終端機存取**：此設定可讓您從 JupyterLab 使用者介面內存取執行個體的終端機。
9. 在**系統健康狀態**區段中，選取**環境自動升級**並
   提供下列資訊：

   - 在**回報**中，選取下列核取方塊：

     - **回報系統健康狀態**
     - **將自訂指標回報至 Cloud Monitoring**
     - **安裝 Cloud Monitoring**
     - **回報必要 Google 網域的 DNS 狀態**
10. 按一下**建立**，並等待幾分鐘，讓 Agent Platform Workbench
    執行個體建立完成。

## 選用：將 Service Account User 角色授予執行個體使用者

如果您是為其他使用者建立 Agent Platform Workbench
執行個體，
您必須將
[Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-accounts#user-role)
（`roles/iam.serviceAccountUser`）授予 `workbench-sa`
自訂服務帳戶上的他們，方式如下：

```bash
gcloud iam service-accounts add-iam-policy-binding \
    workbench-sa@PROJECT_ID.iam.gserviceaccount.com \
    --member="user:USER_EMAIL" \
    --role="roles/iam.serviceAccountUser"
```

替換下列值：

- <var translate="no">PROJECT_ID</var>：專案 ID
- <var translate="no">USER_EMAIL</var>：使用者的電子郵件地址

## 確認已建立 Agent Platform Workbench 執行個體

Agent Platform Workbench 會根據您指定的屬性建立 Agent Platform Workbench
執行個體，並自動啟動
執行個體。

當執行個體可供使用時，Agent Platform Workbench
會啟用**開啟 JupyterLab**連結。此連結僅供
您在建立執行個體時指定的單一使用者使用。

在 JupyterLab 中開啟執行個體，並確認已複製的
[Google Cloud Generative AI](https://github.com/GoogleCloudPlatform/generative-ai/)
GitHub 存放區存在。

1. 在 Google Cloud 控制台中，前往 **Vertex AI Workbench** 頁面。

   [前往 Vertex AI Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在 Agent Platform Workbench 執行個體清單中，
   按一下您建立的執行個體的**開啟 JupyterLab**
   連結。

   在資料夾清單中，您會看到 `generative-ai` 資料夾。這個
   資料夾包含複製的 GitHub 存放區。

## 透過 Monitoring 監控健康狀態

您可以使用
Google Cloud 控制台監控 Agent Platform Workbench 執行個體的系統與應用程式指標。
如要進一步瞭解執行個體監控與
建立自訂指標，請參閱
[監控健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health.md.txt)。

1. 在 Google Cloud 控制台中，前往 **Vertex AI Workbench** 頁面。

   [前往 Vertex AI Workbench](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下您要查看指標的 Agent Platform Workbench 執行個體
   名稱。

3. 在**執行個體詳細資料**頁面上，按一下**監控**分頁。檢視
   筆記本執行個體的 **CPU 使用率**與**網路位元組**。如要瞭解如何解讀這些指標，請參閱
   [檢視資源指標](https://docs.cloud.google.com/compute/docs/instances/observe-monitor-vms.md.txt#review_resource_metrics)。

   如果您剛建立執行個體，不會立即看到任何資料。請等待
   幾分鐘並重新整理控制台分頁。

## 為 Agent Platform Workbench 執行個體建立 VM 執行個體排程

由於 Agent Platform Workbench 執行個體
是 Compute Engine VM 執行個體，您可以使用 Compute Engine API
為其建立 VM 執行個體排程。

使用 VM 執行個體排程來啟動與停止
Agent Platform Workbench 執行個體。在執行個體停止的時段內，
您只需支付 Cloud Storage 費用。

您可以將執行個體排程附加至同一區域內的任何 VM 執行個體，因此您可以使用相同的執行個體
排程來控制該區域內的所有 Agent Platform Workbench 執行個體。

如要進一步瞭解 VM 執行個體排程，請參閱
[排定 VM 執行個體啟動與停止的時間](https://docs.cloud.google.com/compute/docs/instances/schedule-instance-start-stop.md.txt)。

### 建立自訂 IAM 角色

作為安全性最佳做法，我們建議建立自訂 IAM
角色，該角色僅具備下列權限，
並將其指派給 Compute Engine 預設服務帳戶：

- `compute.instances.start`
- `compute.instances.stop`

1. 在 Cloud Shell 內，建立名為 `Vm_Scheduler` 的自訂角色，並納入
   必要的權限：

   ```bash
   gcloud iam roles create Vm_Scheduler \
       --project=$projectid \
       --title=vm-scheduler-notebooks \
       --permissions="compute.instances.start,compute.instances.stop" --stage=ga
   ```
2. 描述自訂角色：

   ```bash
   gcloud iam roles describe Vm_Scheduler \
   --project=$projectid
   ```

### 將角色指派給 Compute Engine 預設服務帳戶

如要授予 Compute Engine 預設服務
帳戶啟動與停止
Agent Platform Workbench 執行個體的權限，
您需要將 `Vm_Scheduler` 自訂角色指派給它。

專案的 Compute Engine 預設服務帳戶
具有下列
電子郵件地址：`PROJECT_NUMBER-compute@developer.gserviceaccount.com`，
其中 `PROJECT_NUMBER` 是您的專案編號。

1. 找出您的專案編號，並將其存入 `project_number` Shell
   變數：

   ```bash
   project_number=$(gcloud projects describe $projectid --format 'get(projectNumber)')
   echo $project_number
   ```
2. 將自訂角色指派給預設服務帳戶：

   ```bash
   gcloud projects add-iam-policy-binding $projectid \
       --member="serviceAccount:service-$project_number@compute-system.iam.gserviceaccount.com" \
       --role="projects/$projectid/roles/Vm_Scheduler"
   ```

### 建立並附加排程

如要建立在上午 7 點啟動
Agent Platform Workbench 執行個體、下午 6 點停止的執行個體排程：

1. 建立名為 `optimize-notebooks` 的啟動與停止排程：

   ```bash
   gcloud compute resource-policies create instance-schedule optimize-notebooks \
       --region=us-central1 \
       --vm-start-schedule='0 7 * * *' \
       --vm-stop-schedule='0 18 * * *' \
       --timezone=TIME_ZONE
   ```

   將 <var translate="no">TIME_ZONE</var> 替換為此執行個體排程的
   位置型 IANA 時區，例如
   `America/Chicago`。如果省略，預設值為
   `UTC`。如需更多資訊，請參閱
   [時區](https://docs.cloud.google.com/compute/docs/instances/schedule-instance-start-stop.md.txt#time_zone)。
2. 執行下列指令，找出 Agent Platform Workbench 執行個體的名稱，
   並記下其傳回的 `NAME` 值：

   ```bash
   gcloud compute instances list
   ```
3. 將名稱存入 `notebook_vm` Shell 變數：

   ```bash
   notebook_vm=NOTEBOOK_VM_NAME
   echo $notebook_vm
   ```

   將 <var translate="no">NOTEBOOK_VM_NAME</var> 替換為您的
   Agent Platform Workbench 執行個體名稱。
4. 將執行個體排程附加至
   Agent Platform Workbench 執行個體：

   ```bash
   gcloud compute instances add-resource-policies $notebook_vm \
       --resource-policies=optimize-notebooks \
       --zone=us-central1-a
   ```
5. 描述執行個體排程：

   ```bash
   gcloud compute resource-policies describe optimize-notebooks \
       --region=us-central1
   ```

您可以透過檢查
[Compute Engine 稽核記錄](https://docs.cloud.google.com/compute/docs/logging/audit-logging.md.txt)，確認執行個體排程是否成功執行，
查看執行個體排程資源政策與附加的 VM 執行個體。
在每個排定的時間之後，您可能需要等待最多 15 分鐘。

## 清理

為避免因本教學使用的資源而向您的 Google Cloud 帳戶收取費用，請[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)（其中包含這些資源），或保留專案並刪除個別資源。

<br />

您可以依照下列方式，在 Cloud Shell 中執行
下列指令，刪除專案中的個別資源：

1. 從執行個體移除排程：

   ```bash
   gcloud compute instances remove-resource-policies $notebook_vm \
       --resource-policies=optimize-notebooks \
       --zone=us-central1-a --quiet
   ```
2. 刪除執行個體排程：

   ```bash
   gcloud compute resource-policies delete optimize-notebooks --region=us-central1 --quiet
   ```
3. 刪除 `Vm_Scheduler` 角色：

   ```bash
   gcloud iam roles delete Vm_Scheduler --project=$projectid
   ```
4. 刪除 Agent Platform Workbench 執行個體：

   ```bash
   gcloud workbench instances delete $notebook_vm \
       --location=us-central1-a \
       --quiet
   ```
5. 刪除服務帳戶：

   ```bash
   gcloud iam service-accounts delete workbench-sa@$projectid.iam.gserviceaccount.com --quiet
   ```
6. 刪除 Cloud Storage 儲存桶：

   ```bash
   gcloud storage rm -r gs://BUCKET_NAME
   ```
7. 刪除區域性 Cloud NAT 閘道：

   ```bash
   gcloud compute routers nats delete cloud-nat-us-central1 \
       --region=us-central1 \
       --router=cloud-router-us-central1 \
       --quiet
   ```
8. 刪除區域性 Cloud Router：

   ```bash
   gcloud compute routers delete cloud-router-us-central1 \
       --region=us-central1 \
       --quiet
   ```
9. 刪除 VPC 子網路：

   ```bash
   gcloud compute networks subnets delete securevertex-subnet-a \
       --region=us-central1 \
       --quiet
   ```
10. 刪除 VPC 網路：

    ```bash
    gcloud compute networks delete securevertex-vpc --quiet
    ```

## 後續步驟

- 瞭解 [Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt)。 - 瞭解如何[管理執行個體的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access.md.txt)。 - 瞭解如何[在服務邊界內使用執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/service-perimeter.md.txt)。
