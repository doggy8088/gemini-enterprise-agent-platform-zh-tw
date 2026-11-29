---
title: "使用 NFS 共用區進行訓練"
original_title: "Train with an NFS share"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share"
lastmod: "2026-11-20T00:25:09+00:00"
---

您可以設定無伺服器訓練工作，將 Network File System (NFS) 共用區掛載至執行程式碼的容器。這樣一來，工作就能像存取本機檔案一樣存取遠端檔案，實現高輸送量與低延遲。

本指南說明在執行無伺服器訓練工作時，如何掛載 Network File System 共用區。

## 開始之前

1. 在 [Virtual Private Cloud (VPC)](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt) 中建立 NFS 共用區。您的共用區必須不需驗證即可存取。

   您可以使用第一方代管 NFS 服務（例如 [Filestore](https://docs.cloud.google.com/filestore) 或 [Google Cloud NetApp Volumes](https://docs.cloud.google.com/netapp/volumes/docs/discover/overview.md.txt)）做為 NFS 共用區。如果您使用 Filestore，且計畫在下一個步驟中為 Gemini Enterprise Agent Platform 使用 VPC 對等互連，請在建立執行個體時，將連線模式選為 **private service access**。範例請參閱 Filestore 文件中的[建立執行個體](https://docs.cloud.google.com/filestore/docs/creating-instances.md.txt)。
2. 如要將 Gemini Enterprise Agent Platform 連線至代管 NFS 共用區的 VPC，請依照[在 Gemini Enterprise Agent Platform 中使用 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)（建議做法）或[設定 VPC 網路對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)中的操作說明進行。

## 無伺服器訓練適用的 Network File System 資訊

建立掛載 NFS 共用區的無伺服器訓練工作時，您必須指定下列內容：

- Gemini Enterprise Agent Platform 要存取的網路名稱。指定網路名稱的方式會因無伺服器訓練工作的類型而異。詳情請參閱[執行無伺服器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#perform-serverless-training)。

- 在 [WorkerPoolSpec 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#WorkerPoolSpec)中的 NFS 設定。請包含下列欄位：

  | 欄位 | 說明 |
  |---|---|
  | `nfsMounts.server` | NFS 伺服器的 IP 位址，必須是您 VPC 中的私人位址。 |
  | `nfsMounts.path` | NFS 共用區路徑，必須是以 `/` 開頭的絕對路徑。 |
  | `nfsMounts.mountPoint` | 本機掛載點，必須是有效的 UNIX 目錄名稱。例如，如果本機掛載點是 `sourceData`，請從訓練 VM 執行個體指定路徑 `/mnt/nfs/sourceData`。 |

  詳情請參閱[在何處指定運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#where_to_specify_compute_resources)。

## 範例：使用 gcloud CLI 建立自訂工作

1. 依照[為預先建置的容器建立 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)中的步驟，建立要在 Gemini Enterprise Agent Platform 上執行的訓練應用程式。

2. 建立名為 `config.yaml` 的檔案，說明訓練工作的 PSA 或 Private Service Connect 介面設定掛載設定。請使用下列其中一種格式：

### Private Service Connect 介面

> [!WARNING]
>
> **Preview
> --- Private Service Connect interface**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

<br />

1. 如要使用 Private Service Connect 介面：

   ```bash
   pscInterfaceConfig:
        network_attachment: NETWORK_ATTACHMENT_NAME
   workerPoolSpecs:
       - machineSpec:
           machineType: MACHINE_TYPE
       replicaCount: 1
       pythonPackageSpec:
          executorImageUri: PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or PRE_BUILT_CONTAINER_IMAGE_URI
          packageUris:
          -  PYTHON_PACKAGE_URIS
          pythonModule: PYTHON_MODULE
       nfsMounts:
         - server: NFS_SERVER_IP
         path: NFS_SHARE_NAME
         mountPoint: LOCAL_FOLDER
   ```

   請替換下列內容：
   - <var translate="no">NETWORK_ATTACHMENT_NAME</var>：網路連結的名稱。

   - <var translate="no">MACHINE_TYPE</var>：虛擬機器類型的識別碼。

   - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI</var> 或 <var translate="no">PRE_BUILT_CONTAINER_IMAGE_URI</var>：
     Artifact Registry 中容器映像檔的 URI，該映像檔會執行所提供的 Python 套件。Gemini Enterprise Agent Platform 提供[各式各樣預先安裝套件的執行器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)，以滿足使用者的不同使用情境。

   - <var translate="no">PYTHON_PACKAGE_URIS</var>：以半形逗號分隔的 Cloud Storage URI 清單，指定組成訓練程式及其相依套件的 Python 套件檔案。套件 URI 的數量上限為 100 個。

   - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。

   - <var translate="no">NFS_SERVER_IP</var>：NFS 伺服器的 IP 位址。

   - <var translate="no">NFS_SHARE_NAME</var>：NFS 共用區路徑，是以 `/` 開頭的絕對路徑。

   - <var translate="no">LOCAL_FOLDER</var>：本機掛載點（UNIX 目錄名稱）。

   請確認網路名稱的格式正確，且 NFS 共用區存在於指定的網路中。
2. 建立自訂工作，並將 `config.yaml` 檔案傳遞至 `--config` 參數。

   ```bash
   gcloud ai custom-jobs create \
     --region=LOCATION \
     --display-name=JOB_NAME \
     --config=config.yaml
   ```

   請替換下列內容：
   - <var translate="no">LOCATION</var>：指定要建立工作的區域。

   - <var translate="no">JOB_NAME</var>：自訂工作的名稱。

### VPC 對等互連

1. 如果您希望工作使用 VPC Peering/PSA，請使用 VPC Peering。

   ```bash
   network: projects/PROJECT_NUMBER/global/networks/NETWORK_NAME
   workerPoolSpecs:
       - machineSpec:
           machineType: MACHINE_TYPE
         replicaCount: 1
         pythonPackageSpec:
           executorImageUri: PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or
                 PRE_BUILT_CONTAINER_IMAGE_URI
           packageUris:
             -  PYTHON_PACKAGE_URIS
           pythonModule: PYTHON_MODULE
         nfsMounts:
           - server: NFS_SERVER_IP
             path: NFS_SHARE_NAME
             mountPoint: LOCAL_FOLDER
   ```

   請替換下列內容：
   - <var translate="no">PROJECT_NUMBER</var>：您的 Google Cloud 專案的專案 ID。

   - <var translate="no">NETWORK_NAME</var>：您的私人或共用 VPC 的名稱。

   - <var translate="no">MACHINE_TYPE</var>：虛擬機器類型的識別碼。

   - <var translate="no">PYTHON_PACKAGE_EXECUTOR_IMAGE_URI or PRE_BUILT_CONTAINER_IMAGE_URI</var>：
     Artifact Registry 中容器映像檔的 URI，該映像檔會執行所提供的 Python 套件。Gemini Enterprise Agent Platform 提供[各式各樣預先安裝套件的執行器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)，以滿足使用者的不同使用情境。

   - <var translate="no">PYTHON_PACKAGE_URIS</var>：以半形逗號分隔的 Cloud Storage URI 清單，指定組成訓練程式及其相依套件的 Python 套件檔案。套件 URI 的數量上限為 100 個。

   - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。

   - <var translate="no">NFS_SERVER_IP</var>：NFS 伺服器的 IP 位址。

   - <var translate="no">NFS_SHARE_NAME</var>：NFS 共用區路徑，是以 `/` 開頭的絕對路徑。

   - <var translate="no">LOCAL_FOLDER</var>：本機掛載點（UNIX 目錄名稱）。

   請確認網路名稱的格式正確，且 NFS 共用區存在於指定的網路中。
2. 建立自訂工作，並將 `config.yaml` 檔案傳遞至 `--config` 參數。

   ```bash
   gcloud ai custom-jobs create \
     --region=LOCATION \
     --display-name=JOB_NAME \
     --config=config.yaml
   ```

請替換下列內容：

- <var translate="no">LOCATION</var>：指定要建立工作的區域。

- <var translate="no">JOB_NAME</var>：自訂工作的名稱。

## 限制事項

- 您必須使用 VPC 內部的 IP 位址掛載 NFS 共用區；不允許使用公開網址。

- 訓練工作掛載 NFS 共用區時不使用驗證；如果需要使用者名稱和密碼，工作將會失敗。

  為保護您的資料，請在 NFS 共用區上設定權限。如果您使用 Filestore，請參閱 Filestore 文件中的[存取權控管](https://docs.cloud.google.com/filestore/docs/access-control.md.txt)。
- 您無法同時執行兩個掛載來自不同 VPC 網路之 NFS 共用區的訓練工作。這是因為[網路對等互連限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#run-jobs-networks)。
