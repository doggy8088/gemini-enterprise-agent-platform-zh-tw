---
title: "使用互動式殼層監控與偵錯"
original_title: "Monitor and Debug with an Interactive Shell"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell"
lastmod: "2026-11-20T00:25:09+00:00"
---
本頁說明如何使用互動式殼層，檢查訓練程式碼正在執行的容器。您可以在每個於 Gemini Enterprise Agent Platform 上執行的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview)中，瀏覽檔案系統並執行偵錯公用程式。

使用互動式殼層檢查訓練容器，有助於偵錯訓練程式碼或 Agent Platform 設定的問題。舉例來說，您可以使用互動式殼層執行下列操作：

- 執行追蹤與剖析工具。
- 分析 GPU 使用情形。
- 檢查容器可用的 Google Cloud 權限。

您也可以使用 Cloud Profiler 來偵錯無伺服器訓練工作的模型訓練效能。詳情請參閱[使用 Profiler 分析模型訓練效能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt)。

## 開始之前

當您使用 `CustomJob` 資源、`HyperparameterTuningJob` 資源或自訂 `TrainingPipeline` 資源執行無伺服器訓練時，可以使用互動式殼層。在您[準備訓練程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)並[設定所選的無伺服器訓練資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods)時，請務必符合下列需求：

- 確認您的訓練容器已安裝 [`bash`](https://www.gnu.org/software/bash/)。

  所有[預先建置的訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)都已安裝 `bash`。如果您要[建立自訂訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)，請使用包含 `bash` 的基礎容器，或在 Dockerfile 中安裝 `bash`。
- 在[支援互動式殼層的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#feature-availability)執行無伺服器訓練。

- 確認任何想存取互動式殼層的人員，對於執行無伺服器訓練的 Google Cloud 專案都具備下列權限：

  - `aiplatform.customJobs.create`
  - `aiplatform.customJobs.get`
  - `aiplatform.customJobs.cancel`

  如果您是自行啟動無伺服器訓練，那麼您很可能已經具備這些權限，可以存取互動式殼層。不過，如果您想使用互動式殼層，檢查組織中其他人建立的無伺服器訓練資源，則可能需要取得這些權限。

  取得這些權限的方法之一，是請組織的管理員授予您 [Agent Platform 使用者角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#predefined-roles)（`roles/aiplatform.user`）。

### 進階案例的需求

如果您使用某些進階功能，請符合下列額外需求：

- 如果您將[自訂服務帳戶附加](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt#attach)至無伺服器訓練資源，請確認任何想存取互動式殼層的使用者，對於附加的服務帳戶都具備 `iam.serviceAccounts.actAs` 權限。

  自訂服務帳戶指南指出，您必須具備這項權限才能附加服務帳戶。在無伺服器訓練期間，您也需要這項權限才能查看互動式殼層。

  舉例來說，如要建立附加服務帳戶的 `CustomJob`，您必須具備該服務帳戶的 `iam.serviceAccounts.actAs` 權限。如果您的其中一位同事接著想查看這個 `CustomJob` 的互動式殼層，他們也必須具備相同的 `iam.serviceAccounts.actAs` 權限。
- 如果您已將專案設定為[搭配 Agent Platform 使用 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls)，請留意下列額外限制：

  - 您無法使用[無伺服器訓練的私人 IP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt)。如果您需要搭配 VPC 對接使用 VPC-SC，則需要額外設定才能使用互動式殼層。請按照 [Ray 資訊主頁與互動式殼層搭配 VPC-SC + VPC 對接](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell.md.txt#workaround)中的指示，在您的使用者專案中設定搭配 VPC-SC 與 VPC 對接的互動式殼層設定。

  - 在互動式殼層中，您無法存取公開網際網路或服務邊界以外的 Google Cloud 資源。

  - 為確保互動式殼層的存取安全，您必須在服務邊界中將 `notebooks.googleapis.com` 新增為受限服務，此外還要加入 `aiplatform.googleapis.com`。如果您只限制 `aiplatform.googleapis.com`，而未限制 `notebooks.googleapis.com`，使用者就能從服務邊界以外的機器存取互動式殼層，這會降低使用 VPC Service Controls 的安全性優勢。

    > [!NOTE]
    > **注意：** 一般來說，我們建議您在建立服務邊界時限制所有服務。詳情請參閱 [VPC Service Controls 建立服務邊界指南](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters.md.txt)。

## 啟用互動式殼層

如要為無伺服器訓練資源啟用互動式殼層，請在建立 `CustomJob`、`HyperparameterTuningJob` 或自訂 `TrainingPipeline` 時，將 [`enableWebAccess` API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.enable_web_access)設為 `true`。

下列範例說明如何使用幾種不同的工具執行這項操作：

### 主控台

請按照指南[在 Google Cloud 主控台中建立自訂 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt#custom-job-model-upload)操作。在**訓練新模型**窗格中，當您進行到**模型詳細資料**步驟時，請執行下列操作：

1. 按一下**進階選項**。

2. 選取**啟用訓練偵錯**核取方塊。

接著，完成**訓練新模型**工作流程的其餘步驟。

### gcloud

- 如果您想建立 `CustomJob`，請執行 [`gcloud ai custom-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create.md.txt)，並在這個指令上指定 `--enable-web-access` 旗標。

- 如果您想建立 `HyperparameterTuningJob`，請執行 [`gcloud ai hp-tuning-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create.md.txt)，並在這個指令上指定 `--enable-web-access` 旗標。

如要瞭解如何使用這些指令，請參閱建立 [`CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#create) 的指南，以及建立 [`HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt#create) 的指南。

### API

下列部分 REST 請求主體範例說明了每種無伺服器訓練資源應在何處指定 `enableWebAccess` 欄位：

### CustomJob

下列範例是 [`projects.locations.customJobs.create` API 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/create)的部分請求主體：

```json
{
  ...
  "jobSpec": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

如需傳送 API 請求以建立 `CustomJob` 的範例，請參閱[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。

### HyperparameterTuningJob

下列範例是 [`projects.locations.hyperparameterTuningJobs.create` API 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/create)的部分請求主體：

```json
{
  ...
  "trialJobSpec": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

如需傳送 API 請求以建立 `HyperparameterTuningJob` 的範例，請參閱[使用超參數微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)。

### 自訂 TrainingPipeline

下列範例說明了 [`projects.locations.trainingPipelines.create` API 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines/create)的部分請求主體。請根據您是否使用超參數微調，選取下列其中一個分頁：

### 不使用超參數微調

```json
{
  ...
  "trainingTaskInputs": {
    ...
    "enableWebAccess": true
  }
  ...
}
```

### 使用超參數微調

```json
{
  ...
  "trainingTaskInputs": {
    ...
    "trialJobSpec": {
      ...
      "enableWebAccess": true
    }
  }
  ...
}
```

如需傳送 API 請求以建立自訂 `TrainingPipeline` 的範例，請參閱[建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

在執行下列其中一個方法時，請將 `enable_web_access` 參數設為 `true`：

- 如果您想建立 `CustomJob`，請使用 [`CustomJob.run` 方法](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_run)。

- 如果您想建立 `HyperparameterTuningJob`，請使用 [`HyperparameterTuningJob.run` 方法](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt#google_cloud_aiplatform_HyperparameterTuningJob_run)。

- 如果您想建立自訂 `TrainingPipeline`，請使用下列其中一個方法：

  - [`CustomTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt#google_cloud_aiplatform_CustomTrainingJob_run)
  - [`CustomContainerTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomContainerTrainingJob.md.txt#google_cloud_aiplatform_CustomContainerTrainingJob_run)
  - [`CustomPythonPackageTrainingJob.run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomPythonPackageTrainingJob.md.txt#google_cloud_aiplatform_CustomPythonPackageTrainingJob_run)

<br />

## 前往互動式殼層

在您按照上一節的指南啟動無伺服器訓練後，Agent Platform 會產生一或多個 URI，供您存取互動式殼層。Agent Platform 會為工作中的每個[訓練節點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)產生一個專屬 URI。

您可以透過下列其中一種方式前往互動式殼層：

- 按一下 Google Cloud 主控台中的連結
- 使用 Agent Platform API 取得殼層的網頁存取 URI

### 從 Google Cloud 主控台前往

1. 在 Google Cloud 主控台的 **Agent Platform** 區段中，前往下列其中一個頁面：

   - 如果您未使用超參數微調，請前往**自訂工作**頁面：

     [前往自訂工作](https://console.cloud.google.com/agent-platform/training/custom-jobs)
   - 如果您使用超參數微調，請前往**超參數微調工作**頁面：

     [前往超參數微調工作](https://console.cloud.google.com/agent-platform/training/hyperparameter-tuning-jobs)
2. 按一下無伺服器訓練資源的名稱。

   如果您為無伺服器訓練建立了 `TrainingPipeline`，請按一下由 `TrainingPipeline` 建立的 `CustomJob` 或 `HyperparameterTuningJob` 名稱。舉例來說，如果您的管道名稱為 `PIPELINE_NAME`，它可能稱為 `PIPELINE_NAME-custom-job` 或 `PIPELINE_NAME-hyperparameter-tuning-job`。
3. 在工作頁面上，按一下**啟動網頁終端機**。如果您的工作使用多個節點，請按一下要取得互動式殼層的節點旁邊的**啟動網頁終端機**。

   請注意，只有在工作執行期間才能存取互動式殼層。如果您沒有看到**啟動網頁終端機**，可能是因為 Agent Platform 尚未開始執行您的工作，或工作已經完成或失敗。如果工作的**狀態**為 `Queued` 或 `Pending`，請稍候一分鐘，然後再試著重新整理頁面。

   如果您使用超參數微調，每次試驗都有各自的**啟動網頁終端機**連結。

### 從 API 取得網頁存取 URI

使用 [`projects.locations.customJobs.get` API 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/get)或 [`projects.locations.hyperparameterTuningJobs.get` API 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs/get)，查看可用來存取互動式殼層的 URI。

> [!NOTE]
> **注意：** 如果您為無伺服器訓練建立了 `TrainingPipeline`，請針對由 `TrainingPipeline` 的 `trainingTaskMetadata.backingCustomJob` 欄位所識別的 `CustomJob`，或由 `TrainingPipeline` 的 `trainingTaskMetadata.backingHyperparameterTuningJob` 欄位所識別的 `HyperparameterTuningJob`，執行適當的 `get` 方法。

根據您使用的無伺服器訓練資源類型，請選取下列其中一個分頁，查看如何找到 `webAccessUris` API 欄位的範例，該欄位包含工作每個節點的互動式殼層 URI：

### CustomJob

下列分頁說明傳送 `projects.locations.customJobs.get` 請求的不同方式：


### gcloud

執行 [`gcloud ai custom-jobs describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/describe)：

```bash
gcloud ai custom-jobs describe JOB_ID \
  --region=LOCATION \
  --format=json
```

請替換下列內容：

-
  <var translate="no">JOB_ID</var>：您的工作的數字 ID。這個 ID 是工作 `name` 欄位的最後最後一部分。您可能在建立工作時看過這個 ID。（如果您不知道工作的 ID，可以執行 [`gcloud ai custom-jobs list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/list)，尋找適當的工作。）

-
  <var translate="no">LOCATION</var>：您建立工作的區域。

### REST


在使用任何請求資料之前，請先進行下列替換：

-
  <var translate="no">LOCATION</var>：您建立工作的區域。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  .

-
  <var translate="no">JOB_ID</var>：您的工作的數字 ID。這個 ID 是工作 `name` 欄位的最後最後一部分。您可能在建立工作時看過這個 ID。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 請確認您已將 [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) 環境變數設為服務帳戶私密金鑰檔案的路徑。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 請確認您已將 [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) 環境變數設為服務帳戶私密金鑰檔案的路徑。


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID" | Select-Object -Expand Content
```

<br />

在輸出內容中，尋找下列內容：

```json
{
  ...
  "state": "JOB_STATE_RUNNING",
  ...
  "webAccessUris": {
"workerpool0-0": "INTERACTIVE_SHELL_URI"
}
}
```


如果您沒有看到 `webAccessUris` 欄位，可能是因為 Agent Platform 尚未開始執行您的工作。請確認您在 `state` 欄位中看到 `JOB_STATE_RUNNING`。如果狀態為 `JOB_STATE_QUEUED` 或 `JOB_STATE_PENDING`，請稍候一分鐘，然後再試著取得專案資訊。

### HyperparameterTuningJob

下列分頁說明傳送 `projects.locations.hyperparameterTuningJobs.get` 請求的不同方式：


### gcloud

執行 [`gcloud ai hp-tuning-jobs describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/describe)：

```bash
gcloud ai hp-tuning-jobs describe JOB_ID \
  --region=LOCATION \
  --format=json
```

請替換下列內容：

-
  <var translate="no">JOB_ID</var>：您的工作的數字 ID。這個 ID 是工作 `name` 欄位的最後最後一部分。您可能在建立工作時看過這個 ID。（如果您不知道工作的 ID，可以執行 [`gcloud ai hp-tuning-jobs list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/list)，尋找適當的工作。）

-
  <var translate="no">LOCATION</var>：您建立工作的區域。

### REST


在使用任何請求資料之前，請先進行下列替換：

-
  <var translate="no">LOCATION</var>：您建立工作的區域。

- <var translate="no">PROJECT_ID</var>：
  您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
  .

-
  <var translate="no">JOB_ID</var>：您的工作的數字 ID。這個 ID 是工作 `name` 欄位的最後最後一部分。您可能在建立工作時看過這個 ID。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 請確認您已將 [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) 環境變數設為服務帳戶私密金鑰檔案的路徑。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 請確認您已將 [`GOOGLE_APPLICATION_CREDENTIALS`](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt#local-key) 環境變數設為服務帳戶私密金鑰檔案的路徑。


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/hyperparameterTuningJobs/JOB_ID" | Select-Object -Expand Content
```

<br />

在輸出內容中，尋找下列內容：

```json
{
  ...
  "state": "JOB_STATE_RUNNING",
  ...
  "trials": [
    ...
    {
      ...
      "state": "ACTIVE",
      ...
      "webAccessUris": {
"workerpool0-0": "INTERACTIVE_SHELL_URI"
}
    }
  ],
}
```


如果您沒有看到 `webAccessUris` 欄位，可能是因為 Agent Platform 尚未開始執行您的工作。請確認您在 `state` 欄位中看到 `JOB_STATE_RUNNING`。如果狀態為 `JOB_STATE_QUEUED` 或 `JOB_STATE_PENDING`，請稍候一分鐘，然後再試著取得專案資訊。

Agent Platform 會為每個[超參數微調試驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview#understanding-trials)提供一組互動式殼層 URI，該試驗進入 `ACTIVE` 狀態後即可取得。如果您想取得後續試驗的互動式殼層 URI，請在這些試驗開始後再次取得工作資訊。

上述範例顯示單一副本訓練的預期輸出：主要訓練節點有一個 URI。如果您執行的是分散式訓練，輸出內容會包含每個訓練節點一個 URI，並以工作集區識別。

舉例來說，如果您的工作有一個主要工作集區（一個副本）和一個次要工作集區（兩個副本），`webAccessUris` 欄位看起來會類似下列內容：

```json
{
  "workerpool0-0": "URI_FOR_PRIMARY",
  "workerpool1-0": "URI_FOR_FIRST_SECONDARY",
  "workerpool1-1": "URI_FOR_SECOND_SECONDARY"
}
```

## 使用互動式殼層

如要使用訓練節點的互動式殼層，請前往您在上一節中找到的其中一個 URI。瀏覽器中會出現 Bash 殼層，讓您可以存取 Agent Platform 執行訓練程式碼的容器檔案系統。

下列各節說明使用殼層時應注意的一些事項，並提供一些可在殼層中使用的監控工具範例。

### 防止工作結束

當 Agent Platform 完成工作或試驗的執行時，您會立即失去互動式殼層的存取權。如果發生這種情況，您可能會看到訊息 `command terminated with exit code 137`，或殼層可能停止回應。如果您在容器的檔案系統中建立了任何檔案，工作結束後這些檔案將不會保留。

在某些情況下，您可能會想刻意讓工作執行更久，以便使用互動式殼層進行偵錯。舉例來說，您可以在訓練程式碼中加入類似下列的程式碼，讓工作在發生例外狀況後至少繼續執行一小時：

```python
import time
import traceback

try:
    # Replace with a function that runs your training code
    train_model()
except Exception as e:
    traceback.print_exc()
    time.sleep(60 * 60)  # 1 hour
```

不過請注意，只要工作持續執行，您就會持續產生 [Vertex AI 訓練費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

### 檢查權限問題

互動式殼層環境會使用[應用程式預設憑證 (ADC)](https://docs.cloud.google.com/docs/authentication#adc)進行驗證，該憑證屬於 Agent Platform 用來執行訓練程式碼的服務帳戶。您可以在殼層中執行 `gcloud auth list`，查看更多詳細資料。

在殼層中，您可以使用 [`bq`](https://docs.cloud.google.com/bigquery/docs/bq-command-line-tool) 和其他支援 ADC 的工具。這有助於確認工作能否存取特定 Cloud Storage 值區、BigQuery 資料表，或訓練程式碼需要的其他 Google Cloud 資源。

### 使用 `py-spy` 視覺化 Python 執行情形

[`py-spy`](https://github.com/benfred/py-spy) 可讓您分析正在執行的 Python 程式，而不需要修改程式。如要在互動式殼層中使用 `py-spy`，請執行下列操作：

1. 安裝 `py-spy`：

   ```bash
   pip3 install py-spy
   ```
2. 在殼層中執行 `ps aux`，尋找 Python 訓練程式的 PID。

3. 使用您在上一步驟中找到的 PID，執行 [`py-spy` 說明文件](https://github.com/benfred/py-spy)中說明的任一子指令。

4. 如果您使用 `py-spy record` 建立 SVG 檔案，請將這個檔案複製到 Cloud Storage 值區，以便稍後在本機電腦上查看。舉例來說：

   ```bash
   gcloud storage cp profile.svg gs://BUCKET
   ```

   請將 <var translate="no">BUCKET</var> 替換為您有權存取的值區名稱。

### 使用 `perf` 分析效能

[`perf`](https://perf.wiki.kernel.org/) 可讓您分析訓練節點的效能。如要安裝適合節點 Linux 核心的 `perf` 版本，請執行下列指令：

```bash
apt-get update
apt-get install -y linux-tools-generic
rm /usr/bin/perf
LINUX_TOOLS_VERSION=$(ls /usr/lib/linux-tools | tail -n 1)
ln -s "/usr/lib/linux-tools/${LINUX_TOOLS_VERSION}/perf" /usr/bin/perf
```

完成後，您可以執行 [`perf` 說明文件](https://perf.wiki.kernel.org/)中說明的任一子指令。

### 擷取 GPU 使用情形資訊

在具備 GPU 的節點上執行的 GPU 容器，通常已預先安裝數個命令列工具，可協助您監控 GPU 使用情形。例如：

- 使用 [`nvidia-smi`](https://developer.nvidia.com/nvidia-system-management-interface) 監控各種處理程序的 GPU 使用率。

- 使用 [`nvprof`](https://docs.nvidia.com/cuda/profiler-users-guide/index.html) 收集各種 GPU 剖析資訊。由於 `nvprof` 無法附加至現有處理程序，您可能需要使用這個工具啟動另一個執行訓練程式碼的處理程序。（這表示您的訓練程式碼會在節點上執行兩次。）舉例來說：

  ```bash
  nvprof -o prof.nvvp python3 -m MODULE_NAME
  ```

  請將 <var translate="no">MODULE_NAME</var> 替換為訓練應用程式進入點模組的完整名稱（請參閱[訓練應用程式的進入點模組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container#python-modules)）；例如 `trainer.task`。

  接著將輸出檔案傳輸至 Cloud Storage 值區，以便稍後在本機電腦上分析。舉例來說：

  ```bash
  gcloud storage cp prof.nvvp gs://BUCKET
  ```

  請將 <var translate="no">BUCKET</var> 替換為您有權存取的值區名稱。
- 如果您遇到 GPU 錯誤（不是設定或 Agent Platform 的問題），請使用 [`nvidia-bug-report.sh`](https://forums.developer.nvidia.com/t/if-you-have-a-problem-please-read-this-first/27131) 建立錯誤報告。

  接著將報告傳輸至 Cloud Storage 值區，以便稍後在本機電腦上分析，或傳送給 NVIDIA。舉例來說：

  ```bash
  gcloud storage cp nvidia-bug-report.log.gz gs://BUCKET
  ```

  請將 <var translate="no">BUCKET</var> 替換為您有權存取的值區名稱。

如果 `bash` 找不到任何上述 NVIDIA 指令，請嘗試將 `/usr/local/nvidia/bin` 和 `/usr/local/cuda/bin` 加入殼層的 `PATH`：

```bash
export PATH="/usr/local/nvidia/bin:/usr/local/cuda/bin:${PATH}"
```

## Ray 資訊主頁與互動式殼層搭配 VPC-SC + VPC 對接

1.
   設定 `peered-dns-domains`。

   ```bash
   {
     VPC_NAME=NETWORK_NAME
     REGION=LOCATION
     gcloud services peered-dns-domains create training-cloud \
     --network=$VPC_NAME \
     --dns-suffix=$REGION.aiplatform-training.cloud.google.com.

     # Verify
     gcloud beta services peered-dns-domains list --network $VPC_NAME;
   }
       
   ```
   -
     <var translate="no">NETWORK_NAME</var>：變更為對接網路。

   -
     <var translate="no">LOCATION</var>：所需位置（例如 `us-central1`）。

2.
   設定 `DNS managed zone`。

   ```bash
   {
     PROJECT_ID=PROJECT_ID
     ZONE_NAME=$PROJECT_ID-aiplatform-training-cloud-google-com
     DNS_NAME=aiplatform-training.cloud.google.com
     DESCRIPTION=aiplatform-training.cloud.google.com

     gcloud dns managed-zones create $ZONE_NAME  \
     --visibility=private  \
     --networks=https://www.googleapis.com/compute/v1/projects/$PROJECT_ID/global/networks/$VPC_NAME  \
     --dns-name=$DNS_NAME  \
     --description="Training $DESCRIPTION"
   }
       
   ```
   -
     <var translate="no">PROJECT_ID</var>：您的專案 ID。您可以在 Google Cloud 主控台的[歡迎](https://console.cloud.google.com/welcome)頁面中找到這些 ID。

3.
   記錄 DNS 交易。

   ```bash
   {
     gcloud dns record-sets transaction start --zone=$ZONE_NAME

     gcloud dns record-sets transaction add \
     --name=$DNS_NAME. \
     --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction add \
     --name=*.$DNS_NAME. \
     --type=CNAME $DNS_NAME. \
     --zone=$ZONE_NAME \
     --ttl=300

     gcloud dns record-sets transaction execute --zone=$ZONE_NAME
   }
       
   ```
4.
   提交已啟用互動式殼層 + VPC-SC + VPC 對接的訓練工作。

## 後續步驟

- 瞭解如何使用 [Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 最佳化無伺服器訓練工作的效能。
- 進一步瞭解 [Agent Platform 如何協調自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service)。
- 閱讀[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)。
