---
title: "設定 Vertex AI TensorBoard"
original_title: "TensorBoard setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup"
lastmod: "2026-11-20T00:25:16+00:00"
---

設定 Vertex AI TensorBoard 需要完成下列事項：

1. [建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-service-account)。
2. [建立 Cloud Storage 值區以儲存 Vertex AI TensorBoard 記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create_storage_bucket)。
3. [建立 Vertex AI TensorBoard 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance)。

### 建立具備必要權限的服務帳戶

Vertex AI TensorBoard 與自訂訓練的整合需要
[附加服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。

> [!NOTE]
> **注意：** 如果您已有用於自訂訓練的服務帳戶，可以略過此步驟。請確認該服務帳戶已關聯 [Storage Admin 角色](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt)（`roles/storage.admin`）與 [Agent Platform User 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#predefined-roles)（`roles/aiplatform.user`）。

1. 建立服務帳戶：

   ```bash
   gcloud --project=PROJECT_ID iam service-accounts create USER_SA_NAME
   ```

   請替換下列值：
   - `PROJECT_ID`：您要建立服務帳戶的專案
     ID。

   - `USER_SA_NAME`：您要建立的服務
     帳戶的專屬名稱。

2. 新的服務帳戶會由 Gemini Enterprise Agent Platform Training Service 用來
   存取 Google Cloud 服務與資源。
   如有需要，請使用下列指令授予這些角色：

   > [!NOTE]
   > **注意：** 您至少需要專案層級的 setIamPolicy 權限才能執行這些指令。詳情請參閱 [Required Permissions](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#required-permissions)。

   ```bash
   SA_EMAIL="USER_SA_NAME@PROJECT_ID.iam.gserviceaccount.com"

   gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:${SA_EMAIL}" \
      --role="roles/storage.admin"

   gcloud projects add-iam-policy-binding PROJECT_ID \
      --member="serviceAccount:${SA_EMAIL}" \
      --role="roles/aiplatform.user"
   ```

### 建立 Cloud Storage 值區以儲存 Vertex AI TensorBoard 記錄

必須使用 Cloud Storage 值區來儲存訓練指令碼產生的 Vertex AI TensorBoard
記錄。該值區必須是[區域型](https://docs.cloud.google.com/storage/docs/locations.md.txt#location-r)
（即非多區域或雙區域），且下列資源必須
位於相同區域：

- Cloud Storage 值區
- Gemini Enterprise Agent Platform 訓練工作
- Vertex AI TensorBoard 執行個體

您可以使用現有的值區，不必依照此處所述的值區建立步驟操作。使用現有值區時，該值區的位置
必須與您
[建立 Vertex AI TensorBoard 執行個體的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance)相同。

```bash
UNIQUE_SUFFIX=$(python3 -c "import uuid; print(uuid.uuid4().hex[:8])")
GCS_BUCKET_NAME="PROJECT_ID-tb-logs-LOCATION_ID-${UNIQUE_SUFFIX}"
gcloud storage buckets create "gs://${GCS_BUCKET_NAME}" --location=LOCATION_ID
```

請替換下列值：

- <var translate="no">LOCATION_ID</var>：建立 Vertex AI TensorBoard 執行個體的位置，例如 `us-central1`。

> [!NOTE]
> **注意：** 為值區命名時使用專屬後置字元，有助於防止 [bucket squatting](https://cloud.google.com/storage/docs/best-practices#naming)，也就是攻擊者預先以可預測的名稱建立值區。在將資料寫入值區之前，請務必確認該值區為您所有。

`GCS_BUCKET_NAME` 用於透過 REST
[建立自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#aiplatform_sdk_create_training_pipeline_custom_job_sample-drest)。

### 建立 Vertex AI TensorBoard 執行個體

Vertex AI TensorBoard 執行個體是區域化資源，用來儲存您的 Vertex AI TensorBoard 實驗，
在實驗能視覺化之前必須先存在。有兩個選項：您可以使用
預設執行個體，或手動建立一個。您*可以*在一個專案與區域內建立多個
執行個體，不過大多數使用者只需要單一
執行個體。

#### 使用預設的 Vertex AI TensorBoard 執行個體

預設的 TensorBoard 執行個體會在初始化
[Gemini Enterprise Agent Platform
實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment#vertex-ai-sdk-for-python)時自動建立。
這個背後的 TensorBoard 會與 Gemini Enterprise Agent Platform 實驗建立關聯，並用於所有
後續的 Gemini Enterprise Agent Platform Experiments 執行。`tensorboard_resource_name` 可以直接
從實驗取得。這是開始使用
Vertex AI TensorBoard 最簡單的方式，應能滿足大多數使用者的需求。

### Agent Platform SDK for Python


使用 Agent Platform SDK for Python 建立採用預設執行個體的 Vertex AI TensorBoard 實驗。從實驗取得 `tensorboard_resource_name`。
請參閱 Agent Platform SDK 參考文件中的 [init](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init) 與 [Experiment](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_Experiment)。

### Python

    from google.cloud import aiplatform


    def create_experiment_default_tensorboard_sample(
        experiment_name: str,
        experiment_description: str,
        project: str,
        location: str,
    ):
        aiplatform.init(
            experiment=experiment_name,
            experiment_description=experiment_description,
            project=project,
            location=location,
        )

        tensorboard = aiplatform.Experiment(experiment_name).get_backing_tensorboard_resource()
        print(f"Tensorboard resource name: {tensorboard.name}")

experiment_name: str, experiment_description: str, project: str, location: str,
- `experiment_name`：您的實驗名稱。
- `experiment_description`：您的實驗說明。
- ` project`：您要在其中建立 TensorBoard 執行個體的專案 `PROJECT_ID`。
- `location`：建立 TensorBoard 執行個體的位置。Vertex AI TensorBoard 的位置為區域型。請務必[選取支援 Vertex AI TensorBoard 的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

#### 手動建立 Vertex AI TensorBoard 執行個體

您可以手動建立 Vertex AI TensorBoard。這適用於較習慣使用
Google Cloud 控制台的使用者、需要啟用 CMEK 的 TensorBoard 的使用者
（請參閱 [CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)），或想要
使用多個 TensorBoard 的使用者。接著可以在
初始化 Gemini Enterprise Agent Platform 實驗、開始實驗執行或設定
訓練程式碼時，直接指定這個執行個體。

### Agent Platform SDK for Python


使用 Agent Platform SDK for Python
建立 Vertex AI TensorBoard 執行個體。

### Python

    def create_tensorboard_sample(
        project: str,
        location: str,
        display_name: Optional[str] = None,
    ):
        aiplatform.init(project=project, location=location)

        tensorboard = aiplatform.Tensorboard.create(
            display_name=display_name,
            project=project,
            location=location,
        )

        aiplatform.init(
            project=project,
            location=location,
            experiment_tensorboard=tensorboard
        )

        return tensorboard

- `project`：您要在其中建立 TensorBoard 執行個體的專案 `PROJECT_ID`。
- `display_name`：Vertex AI TensorBoard 執行個體的敘述性名稱。
- `location`：建立 TensorBoard 執行個體的位置。Vertex AI TensorBoard 的位置為區域型。請務必[選取支援 Vertex AI TensorBoard 的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

### Google Cloud CLI

使用 Google Cloud CLI 建立 Vertex AI TensorBoard 執行個體。

1. [安裝 gcloud CLI](https://cloud.google.com/sdk/docs/install)
2. 執行 `gcloud init` 初始化 Google Cloud CLI。
3. 如要確認安裝，請探索這些指令。  

   ```python
    gcloud ai tensorboards --help 
   ```

   指令包括 `create`、`describe`、`list`、`update` 與 `delete`。如有需要，您可以[依照這些
   步驟](https://cloud.google.com/sdk/gcloud/reference/config/set)在繼續之前，為專案與位置設定預設值。  
4. 向 gcloud CLI 進行驗證。  

   ```python
   gcloud auth application-default login
   ```
5. 提供專案名稱與顯示名稱，建立 Vertex AI TensorBoard 執行個體。在專案中第一次執行此步驟可能需要幾分鐘才能完成。請記下下列指令結尾印出的 Vertex AI TensorBoard 執行個體名稱（例如：`projects/123/locations/us-central1/tensorboards/456`）。後續步驟會用到它。   

   ```python
   gcloud ai tensorboards create --display-name DISPLAY_NAME \
          --project PROJECT_NAME
        
   ```

   請替換下列值：  
   - `PROJECT_NAME`：您要在其中建立 TensorBoard 執行個體的專案。
   - `DISPLAY_NAME`：TensorBoard 執行個體的敘述性名稱。

### Google Cloud console

如果您希望 Vertex AI TensorBoard 資料經過加密，必須在建立執行個體時啟用
[CMEK 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

請依照下列步驟，使用 Google Cloud 控制台建立啟用 CMEK 的 Vertex AI TensorBoard 執行個體。

1. 如果您是 Gemini Enterprise Agent Platform 新手，或要開始新專案，請[設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)。
2. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 區段中，前往 **Experiments** 頁面。  

   [前往 Experiments 頁面](https://console.cloud.google.com/agent-platform/experiments/)
3. 前往 **TensorBoard Instances** 分頁標籤。
4. 按一下頁面頂端的 **Create**。
5. 從 **Region** 下拉式清單中選取位置。
6. （選用）新增說明。
7. （選用）在 **Encryption** 下，選取 **Customer-managed encryption key (CMEK)** 並選取客戶管理的金鑰。
8. 按一下 **Create** 以建立您的 TensorBoard 執行個體。


![create tensorboard instance](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-create-instance-cmek.png)

### Terraform

下列範例使用 [`google_vertex_ai_tensorboard`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_tensorboard) Terraform 資源，建立未加密的 Vertex AI TensorBoard 執行個體。

如要瞭解如何套用或移除 Terraform 設定，請參閱
[Basic Terraform commands](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

### Terraform

```terraform
resource "google_vertex_ai_tensorboard" "default" {
  display_name = "vertex-ai-tensorboard-sample-name"
  region       = "us-central1"
}
```

### 刪除 TensorBoard 執行個體

刪除 TensorBoard 執行個體會一併刪除該 TensorBoard 以及所有相關聯的
TensorBoard 實驗與 TensorBoard 執行。與該執行個體相關聯的
Vertex AI Experiments 不會被刪除。

如要刪除 Vertex AI Experiments 及其相關聯的
Vertex AI TensorBoard 實驗，請參閱
[刪除實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.md.txt#delete_experiment)。

### Agent Platform SDK for Python


使用 Agent Platform SDK for Python
刪除 Vertex AI TensorBoard 執行個體。

### Python

    def delete_tensorboard_instance_sample(
        tensorboard_resource_name: str,
        project: str,
        location: str,
    ):
        aiplatform.init(project=project, location=location)

        tensorboard = aiplatform.Tensorboard(
            tensorboard_name=tensorboard_resource_name
        )

        tensorboard.delete()

- `tensorboard_resource_name`：提供 [TensorBoard Resource name](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_resource_name)。
- `project`：您的 TensorBoard 執行個體所在的 `PROJECT_ID`。
- `location`：您的 TensorBoard 執行個體所在的位置。

### Google Cloud console

請依照下列步驟，使用 Google Cloud 控制台刪除 Vertex AI TensorBoard 執行個體。

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 區段中，前往 **Experiments** 頁面。  

   [前往 Experiments 頁面](https://console.cloud.google.com/agent-platform/experiments/)
2. 選取 **TensorBoard Instances** 分頁標籤。畫面會顯示 TensorBoard 執行個體清單。
3. 選取 <button type="button" aria-label="More actions"> </button> 並按一下 **Delete**


![delete tensorboard instance](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tensorboard-delete-tb-instance.png)

### 相關術語

這些術語「TensorBoard resource name」與「TensorBoard instance ID」在
許多範例中都有引用。

#### TensorBoard resource name

TensorBoard Resource name 用於完整識別
Vertex AI TensorBoard 執行個體。格式如下：

`projects/PROJECT_ID_OR_NUMBER/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID`

TensorBoard resource name 會在使用 gcloud CLI 或 Vertex AI SDK 建立時印在記錄訊息中，也可以透過
為預留位置提供適當的值來建立。

### Agent Platform SDK for Python


可以透過 Vertex AI SDK 從 Vertex AI Experiments 取得 TensorBoard resource name。

### Python

    from google.cloud import aiplatform


    def get_experiment_backing_tensorboard_sample(
        experiment_name: str,
        project: str,
        location: str,
    ):
        backing_tensorboard = aiplatform.Experiment(
            project=project,
            location=location,
            experiment_name=experiment_name
        ).get_backing_tensorboard_resource()

        return backing_tensorboard.name

- `experiment_name`：您的實驗名稱。
- `project`：您的實驗的 `PROJECT_ID`。
- `location`：您的實驗所在的位置。

#### TensorBoard instance ID

TensorBoard instance ID 是與 TensorBoard 執行個體相關聯的產生 ID 值。如要尋找 `TENSORBOARD_INSTANCE_ID`，請前往
Google Cloud 控制台 Gemini Enterprise Agent Platform 區段的 Experiments 頁面，並
選取 **TensorBoard Instances** 分頁標籤。

您也可以從
[TensorBoard resource name](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_resource_name)取得執行個體 ID。
![TensorBoard ID](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tensorboard-id.png)
