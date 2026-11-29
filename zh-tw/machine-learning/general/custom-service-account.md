---
title: "自訂服務帳戶"
original_title: "Custom Service Account"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account"
lastmod: "2026-11-20T00:25:30+00:00"
---

本指南說明如何在下列情境中，設定 Gemini Enterprise Agent Platform 使用自訂服務帳戶：

- 執行[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)時，您可以設定 Agent Platform 在訓練容器中使用自訂服務帳戶，無論該容器是[預先建構的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)還是[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview)。

- 當您將[自訂訓練的 `Model` 資源部署到 `Endpoint` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)以提供線上預測時，您可以設定 Agent Platform 在提供預測的容器中使用自訂服務帳戶，無論該容器是[預先建構的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)還是[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements)。

- 當您在專案之間[複製 `Model` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/copy.md.txt)時，您可以設定 Agent Platform 使用自訂服務帳戶來存取來源專案中的模型。

## 何時使用自訂服務帳戶

Agent Platform 執行時，通常是以 Google 為您的 Google Cloud 專案建立並管理的多個[服務帳戶](https://docs.cloud.google.com/iam/docs/service-accounts)之一的權限來行事。如要在特定情境中授予 Agent Platform 對其他 Google Cloud 服務更大的存取權，您可以[為 Agent Platform 的服務代理程式加入特定角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#grant_service_agents_access_to_other_resources)。

不過，自訂服務代理程式的權限，可能無法提供您想要的細緻存取控制。一些常見的使用案例包括：

- 讓 Agent Platform 工作與模型的權限更少。預設的 Agent Platform 服務代理程式可存取 BigQuery 與 Cloud Storage。
- 讓不同的工作存取不同的資源。您可能會想讓許多使用者在單一專案中啟動工作，但只授予每位使用者的工作存取特定 BigQuery 資料表或 Cloud Storage 值區的權限。

例如，您可能會想逐一自訂您執行的每個[自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)，使其能存取專案之外的不同 Google Cloud 資源。

此外，自訂服務代理程式的權限，並不會改變提供自訂訓練 `Model` 預測的容器可用的權限。

如要在每次執行自訂訓練時自訂存取權，或自訂自訂訓練 `Model` 的預測容器權限，您必須使用自訂服務帳戶。

## 預設存取權

本節說明自訂訓練容器與自訂訓練 `Model` 資源的預測容器可用的預設存取權。當您使用自訂服務帳戶時，您會針對特定的 `CustomJob`、`HyperparameterTuningJob`、`TrainingPipeline` 或 `DeployedModel` 資源，覆寫這項存取權。

### 訓練容器

當您建立 `CustomJob`、`HyperparameterTuningJob` 或自訂 `TrainingPipeline` 時，[訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings)預設會使用您 Google Cloud 專案的 Gemini Enterprise Agent Platform Custom Code Service Agent 執行。

進一步瞭解 [Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)，包括如何授予它對其他 Google Cloud 資源的存取權。

### 預測容器

當您將自訂訓練的 `Model` 部署到 `Endpoint` 時，預測容器會使用由 Agent Platform 管理的服務帳戶執行。這個服務帳戶與 [Agent Platform 服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents)不同。

預測容器預設使用的服務帳戶，有權[讀取模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#artifacts)，這些構件由 Agent Platform 提供，位於儲存在 [`AIP_STORAGE_URI` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#aip-variables)中的 URI。請勿假定該服務帳戶擁有任何其他權限。您無法自訂該服務帳戶的權限。

## 設定自訂服務帳戶

下列各節說明如何設定要與 Agent Platform 搭配使用的自訂服務帳戶，以及如何設定 `CustomJob`、`HyperparameterTuningJob`、`TrainingPipeline` 或 `DeployedModel` 使用該服務帳戶。請注意，您無法設定自訂服務帳戶來從 Artifact Registry 拉取映像。Gemini Enterprise Agent Platform 會使用預設服務帳戶來拉取映像。

### 設定自訂服務帳戶

如要設定自訂服務帳戶，請執行下列步驟：

1. [建立使用者管理的服務帳戶。](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts#creating)使用者管理的服務帳戶可以與您的 Agent Platform 資源位於同一個專案，也可以位於不同的專案。

2. [授予您的新服務帳戶 IAM 角色](https://docs.cloud.google.com/iam/docs/granting-roles-to-service-accounts)，使其能存取您希望 Agent Platform 在自訂訓練或預測期間能使用的 Google Cloud 服務與資源。

3. **選用**：如果使用者管理的服務帳戶與您的訓練工作位於不同的專案，您必須將 [Service Account Token Creator 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions.md.txt#token-creator-role) (roles/iam.serviceAccountTokenCreator) 授予您使用 Agent Platform 的專案的 Agent Platform Service Agent。

   ```bash
   gcloud iam service-accounts add-iam-policy-binding \
       --role=roles/iam.serviceAccountTokenCreator \
       --member=serviceAccount:AI_PLATFORM_SERVICE_AGENT \
       CUSTOM_SERVICE_ACCOUNT
   ```
4. **選用**：如果您也打算將使用者管理的服務帳戶用於預測，則必須將 Service Account Admin 角色 (`roles/iam.serviceAccountAdmin`) 授予您使用 Agent Platform 的專案的 Agent Platform Service Agent：

   ```bash
   gcloud iam service-accounts add-iam-policy-binding \
     --role=roles/iam.serviceAccountAdmin \
     --member=serviceAccount:AI_PLATFORM_SERVICE_AGENT \
     CUSTOM_SERVICE_ACCOUNT
   ```

   請替換下列項目：
   - <var translate="no">AI_PLATFORM_SERVICE_AGENT</var>：您專案的 Agent Platform Service Agent 的電子郵件地址，格式如下：

     `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`

     如要尋找 Agent Platform Service Agent，請前往 Google Cloud 控制台的 **IAM** 頁面。

     [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
   - <var translate="no">CUSTOM_SERVICE_ACCOUNT</var>：您在本節第一個步驟中建立的新使用者管理服務帳戶的電子郵件地址。

   > [!NOTE]
   > **注意：** 這個指令只會針對您的自訂服務帳戶資源（而非整個專案），授予您專案的 Agent Platform Service Agent Service Account Admin 角色。進一步瞭解[在資源層級與專案層級授予權限的差異](https://docs.cloud.google.com/iam/docs/overview#resource)。

### 為 Agent Platform 資源指定自訂服務帳戶

設定 Agent Platform 為某個資源使用特定服務帳戶的流程，稱為將服務帳戶[*附加*到資源](https://docs.cloud.google.com/iam/docs/attach-service-accounts#attaching-to-resources)。下列各節說明如何將[您在上一節建立的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account#setup)附加到數個 Agent Platform 資源。

> [!NOTE]
> **Note:** To attach the service account, you must have the `iam.serviceAccounts.actAs` permission for the service account. If you successfully completed the previous section of this guide, then you likely already have this permission. If you don't have the permission, ask a project administrator to give you access by granting you the [Service Account User role
> (`roles/iam.serviceAccountUser`)](https://docs.cloud.google.com/iam/docs/service-account-permissions#user-role) for the custom service account.

#### 將服務帳戶附加到自訂訓練資源

如要設定 Agent Platform 在自訂訓練期間使用您的[新服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt#setup)，請在開始自訂訓練時，於 [`CustomJobSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt) 訊息的 `serviceAccount` 欄位中指定該服務帳戶的電子郵件地址。視您建立的[自訂訓練資源類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods)而定，這個欄位在 API 請求中的位置有所不同：

- **如果您要建立 `CustomJob`**，請在 `CustomJob.jobSpec.serviceAccount` 中指定服務帳戶的電子郵件地址。

  進一步瞭解[建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。
- **如果您要建立 `HyperparameterTuningJob`**，請在 `HyperparameterTuningJob.trialJobSpec.serviceAccount` 中指定服務帳戶的電子郵件地址。

  進一步瞭解[建立 `HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)。
- **如果您要建立不含超參數調整的自訂 `TrainingPipeline`**，請在 `TrainingPipeline.trainingTaskInputs.serviceAccount` 中指定服務帳戶的電子郵件地址。

- **如果您要建立含超參數調整的自訂 `TrainingPipeline`**，請在 `TrainingPipeline.trainingTaskInputs.trialJobSpec.serviceAccount` 中指定服務帳戶的電子郵件地址。

#### 將服務帳戶附加到提供線上預測的容器

如要設定自訂訓練 `Model` 的預測容器使用您的[新服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account#setup)，請在將 `Model` 部署到 `Endpoint` 時指定該服務帳戶的電子郵件地址：

### Console

請依照[使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console)的步驟操作。指定模型設定時，請在 **Service account** 下拉式清單中選取該服務帳戶。

### gcloud

請依照[使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)的步驟操作。執行 `gcloud ai endpoints deploy-model` 指令時，請使用 `--service-account` 旗標指定您的服務帳戶電子郵件地址。


在使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">MODEL_ID</var>：要部署的模型的 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。這項部署每個節點使用的機器資源。其預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">MIN_REPLICA_COUNT</var>：這項部署的節點數量下限。節點數量可依推論負載需求增減，最高至節點數量上限，且不得低於此節點數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：這項部署的節點數量上限。節點數量可依推論負載需求增減，最高至此節點數量，且不得低於節點數量下限。
- <var translate="no">CUSTOM_SERVICE_ACCOUNT</var>：服務帳戶的電子郵件地址。例如：`SA_NAME@PROJECT_ID.iam.gserviceaccount.com`。


執行

[gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)

指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100 \
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID `
  --region=LOCATION `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME `
  --machine-type=MACHINE_TYPE `
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=100 `
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID ^
  --region=LOCATION ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME ^
  --machine-type=MACHINE_TYPE ^
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=100 ^
  --service-account=CUSTOM_SERVICE_ACCOUNT
```

<br />

### API

請依照[使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)的步驟操作。傳送 [`projects.locations.endpoints.deployModel` 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel)時，請將 [`deployedModel.serviceAccount` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel.FIELDS.service_account)設定為該服務帳戶的電子郵件地址。

#### 將服務帳戶附加到 CopyModel 請求

如要設定 Agent Platform 在複製模型時使用您的[新服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt#setup)，請在 [`CopyModelRequest`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/copy.md.txt) 訊息的 `customServiceAccount` 欄位中指定該服務帳戶的電子郵件地址。這個服務帳戶必須屬於模型複製目的地的專案，且您需要對這個服務帳戶擁有 `iam.serviceAccounts.actAs` 權限。

### REST

請依照[使用 Agent Platform API 複製模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model#copy-model-projects)的步驟操作，在請求 JSON 主體中加入 `customServiceAccount` 欄位。

### API

傳送 [`projects.locations.models.copy` 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/copy.md.txt)時，請將 `customServiceAccount` 欄位設定為該服務帳戶的電子郵件地址。

## 在程式碼中存取 Google Cloud 服務

如果您依照前面各節的指示設定 Agent Platform 使用自訂服務帳戶，那麼您的訓練容器或預測容器就能存取該服務帳戶有權存取的任何 Google Cloud 服務與資源。

如要存取 Google Cloud 服務，請撰寫您的[訓練程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)或[預測提供程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements)，使用 [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication#adc)，並明確指定您要存取的資源的專案 ID 或專案編號。進一步瞭解[撰寫程式碼以存取其他 Google Cloud 服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#other-services)。

## 限制

Gemini Enterprise Agent Platform 中的自訂服務帳戶有下列限制：

- 對於批次推論，即使已設定自訂服務帳戶，仍會使用 Gemini Enterprise Agent Platform 服務代理程式來存取 BigQuery 與 Cloud Storage。
- 每個專案、每個區域、每項服務最多可有 20 個自訂服務帳戶（例如 Vertex AI Inference）。

## 後續步驟

- 進一步瞭解 Agent Platform 的[存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。
- 瞭解特定的 [IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/iam-permissions.md.txt)及其支援的操作。
