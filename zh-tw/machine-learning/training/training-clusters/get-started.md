---
title: "開始使用"
original_title: "Get Started"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started"
lastmod: "2026-11-26T12:19:12+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

在 Gemini Enterprise Agent Platform 訓練叢集上部署您的第一個叢集之前，您必須先設定 Google Cloud 專案與環境。本指南涵蓋所有必要的先決條件，可分為三大類：

- 專案存取權：取得服務的存取權，該服務僅限受邀者使用。

- 資源設定：啟用 API，並設定必要的 VPC 網路與儲存空間服務。

- 使用者權限：授予叢集管理與資源存取所需的 IAM 角色。

完成這些步驟後，您的專案便已準備好成功部署。

## 先決條件

若要使用訓練叢集，您必須：

1. **將您的專案加入允許清單**，請聯絡您的業務代表以取得存取權。
2. **取得容量**，以便在支援的區域中使用 [GPU 叢集](https://docs.cloud.google.com/ai-hypercomputer/docs/process-overview.md.txt#choose-a-consumption-option-and-obtain-capacity)。
3. **啟用必要的 API**，包括 Compute Engine、Filestore、Cloud Storage、Managed Lustre（選用）、[Hypercomputer Configuration Service](https://docs.cloud.google.com/ai-hypercomputer/docs.md.txt) 與 Agent Platform API。
4. **設定網路**，確認現有網路符合特定條件（例如 Google Private Access、防火牆規則），或建立新的 VPC 網路與子網路。
5. **設定儲存空間**，建立區域性或地區性 Filestore 執行個體，做為 `/home` 目錄，並可選擇設定 [Google Cloud Managed Lustre 執行個體](https://docs.cloud.google.com/managed-lustre/docs/overview.md.txt)。
6. **授予 IAM 權限**，讓使用者取得叢集管理、儲存空間存取與叢集節點 SSH 存取權，如 [IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/get-started.md.txt#iam-permissions)一節所述。

### 支援的區域

加速器的供應情形因區域與可用區而異。若要查看各位置提供哪些加速器，請參閱
[使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

> [!NOTE]
> **注意：**向任何不在此清單上的區域發出請求，都會導致 API 錯誤。

- `us-central1`
- `us-east1`
- `us-east4`
- `us-east5`
- `us-south1`
- `us-west1`
- `us-west4`
- `asia-southeast1`
- `europe-west1`
- `europe-west4`
- `europe-north1`
- `asia-south2`
- `me-central1`

### IAM 權限

1. 將 `roles/aiplatform.admin` 角色授予將管理訓練叢集的使用者。
2. 將 `roles/aiplatform.viewer` 角色授予只需要查看叢集及其設定的使用者。
3. 將下列 IAM 角色授予管理（建立、刪除與更新）叢集的使用者或服務帳戶：

   | 角色名稱 | 角色 ID |
   |---|---|
   | Compute Instance Admin (v1) | `roles/compute.instanceAdmin.v1` |
   | Logs Writer | `roles/logging.logWriter` |
   | Monitoring Metric Writer | `roles/monitoring.metricWriter` |
   | Service Account User | `roles/iam.serviceAccountUser` |
   | Service Networking Admin | `roles/servicenetworking.networksAdmin` |

4. 若要透過 SSH 存取 Slurm 登入節點，請授予下列權限：

   | 權限 | 說明 | 用途 |
   |---|---|---|
   | [Compute OS Login](https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin.md.txt#configure_users) | 以標準（非管理員）使用者身分登入 VM。如果需要 `sudo`，請改用 Compute OS Admin Login。 | 透過 SSH 連線至已部署的登入節點 |
   | [IAP-secured Tunnel User](https://docs.cloud.google.com/iap/docs/managing-access.md.txt) | 存取使用 Identity-Aware Proxy 的通道資源。 | 透過 SSH 連線至已部署的登入節點 |

#### 叢集服務帳戶的必要角色

如果您在建立叢集時未設定 `runtime_spec.service_account`，Gemini Enterprise Agent Platform 訓練叢集會將
[Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)
附加至叢集節點。該帳戶可能持有專案範圍的角色，例如 `roles/editor`，讓在叢集上執行的任何使用者或工作都能修改其他專案資源。

請遵循最小權限原則，建立並附加一個專用的
[使用者自管服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#user-managed)，且該帳戶須與叢集位於同一專案，並僅授予最低必要的角色。如果叢集節點在先前已加入的專案上使用自訂服務帳戶時無法初始化，請聯絡您的帳戶團隊，更新專案的服務帳戶允許清單。請將下列 IAM 角色授予附加至叢集節點的服務帳戶：

| 角色名稱 | 角色 ID | 用途 |
|---|---|---|
| Logs Writer | `roles/logging.logWriter` | 必要。寫入叢集與工作負載日誌。 |
| Monitoring Metric Writer | `roles/monitoring.metricWriter` | 必要。寫入叢集與節點指標。 |
| Storage Object User | `roles/storage.objectUser` | 選用。請在叢集使用的特定 Cloud Storage 值區上授予，而非在專案上授予。讓節點能夠使用 Cloud Storage FUSE 讀取及寫入這些值區。 |
| Artifact Registry Reader | `roles/artifactregistry.reader` | 選用。請在叢集提取來源的特定 Artifact Registry 存放區上授予，而非在專案上授予。讓節點能夠從這些存放區提取容器映像檔。 |

請將 Service Account User 角色（`roles/iam.serviceAccountUser`）授予在叢集服務帳戶上建立或更新叢集，或連線至登入節點的使用者。

建立叢集後，您無法變更 `runtime_spec.service_account`。若要讓現有叢集不再使用權限過大的服務帳戶，請在同一專案中使用專用的使用者自管服務帳戶建立新叢集，並刪除現有叢集。

如果您無法重新建立叢集，可以就地縮減授予其附加服務帳戶的角色：

1. 將前面表格中的最低必要角色授予叢集附加的服務帳戶。
2. 查看 [IAM 角色建議](https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview.md.txt)，並稽核專案中使用同一服務帳戶的其他工作負載，確保它們不依賴更寬泛的權限。
3. 從服務帳戶撤銷過於寬泛的角色，例如 `roles/editor`。

> [!CAUTION]
> **注意：**如果現有叢集使用 Compute Engine 預設服務帳戶，專案中的其他 Compute Engine VM 與服務可能共用該服務帳戶。從預設服務帳戶撤銷過於寬泛的角色（例如 `roles/editor`），會影響所有使用該帳戶的工作負載。

### 啟用 API

1. 啟用 Compute Engine API：

          gcloud services enable compute.googleapis.com

2. 啟用服務網路，因為必須在建立叢集之前部署 Filestore。

          gcloud services enable servicenetworking.googleapis.com

3. 啟用 Cloud Storage API：

           gcloud services enable storage.googleapis.com

4. 啟用 Lustre API（若使用 Lustre）：

       gcloud services enable lustre.googleapis.com

5. 啟用 HCS API：

       gcloud services enable hypercomputecluster.googleapis.com

6. 啟用 [Gemini Enterprise API](https://console.cloud.google.com/)：

       gcloud services enable aiplatform.googleapis.com

7. 啟用 [Cloud Resource Manager API](https://console.cloud.google.com/)：

       gcloud services enable cloudresourcemanager.googleapis.com

## 後續步驟

如需建立訓練叢集並執行 AI/ML 工作負載的詳細指南，請聯絡您的業務代表。
