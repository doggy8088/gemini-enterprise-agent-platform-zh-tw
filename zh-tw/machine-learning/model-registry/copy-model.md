---
title: "複製模型"
original_title: "Copy model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model"
lastmod: "2026-11-20T00:25:09+00:00"
---

要在 Agent Platform 中將 AutoML、大型模型和自訂模型訓練到您想要的水準，需要時間與反覆實驗。如果您有一個表現良好的模型，想在另一個專案或位置使用，訓練一個新模型並不是最佳選擇。模型訓練本質上是非決定性的，因此即使使用相同的資料，也不太可能得到完全相同的模型。此外，在每個區域或專案中訓練模型，也不是維持跨區域模型行為一致性的萬無一失的方法。透過 Gemini Enterprise Agent Platform Model Registry 複製模型，您可以將模型從 Gemini Enterprise Agent Platform Model Registry 複製到同一專案中的另一個位置，或複製到不同的專案。

> [!NOTE]
> **注意：**複製模型不支援複製 AutoML 自然語言模型和 BigQuery ML 模型。

執行模型複製時，如果您沒有指定要複製的模型版本，系統會複製預設模型版本。如需進一步瞭解模型預設版本或模型別名，請參閱[如何使用模型別名](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-alias.md.txt)。

## 限制

複製模型時，並非所有模型資訊都會一併複製。複製的模型不會保留下列項目：

- 版本別名。
- 自訂模型 ID。模型複製完成後，您可以指定新的 ID。
- 任何現有的模型評估。
- 加密規格。為目標區域複製模型時，必須指定加密金鑰。
- 部署與批次推論。

對於跨專案複製，您無法複製使用第三方容器映像檔的自訂模型。

## 在專案之間複製模型

### 必要條件

若要跨專案複製模型，來源模型擁有者必須先將模型匯出權限授予目的地專案：

### 預設

1. 從 Google Cloud console 中選取您的來源專案。
2. 前往 IAM 與管理頁面。
3. 在 IAM 權限頁面上，按一下**授予存取權**，隨即會出現快顯視窗，讓您將新的主體加入來源專案。
4. 取得目的地專案的每產品、每專案服務帳戶 (P4SA) `service-{project_number}@gcp-sa-aiplatform.iam.gserviceaccount.com`。
5. 將目的地專案的 P4SA 做為新的主體加入來源專案，並為其指派 Vertex AI Service Agent 角色。
6. 按一下**儲存**後，目的地專案的 P4SA 將擁有從來源專案匯出模型的權限。

> [!NOTE]
> **注意：**將模型匯出權限授予目的地專案的 P4SA，表示在另一個專案中擁有模型上傳權限的任何人都可以觸發模型匯出程序。

### 使用自訂服務帳戶

1. 建立[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt#setup)或使用現有的服務帳戶。這個服務帳戶必須屬於模型要複製到的目的地專案，而且您必須對這個服務帳戶擁有 `iam.serviceAccounts.actAs` 權限。
2. 從 Google Cloud console 中選取您的來源專案。
3. 前往 IAM 與管理頁面。
4. 在 IAM 權限頁面上，按一下**授予存取權**，隨即會出現快顯視窗，讓您將新的主體加入來源專案。
5. 將自訂服務帳戶做為新的主體加入來源專案，並為其指派 Agent Platform User 角色，或任何具有 `aiplatform.models.export` 權限的自訂角色。
6. 按一下**儲存**後，自訂服務帳戶將擁有從來源專案匯出模型的權限。
7. 取得目的地專案的每產品、每專案服務帳戶 (P4SA) `service-{project_number}@gcp-sa-aiplatform.iam.gserviceaccount.com`。
8. 在自訂服務帳戶上授予目的地專案的 P4SA `Service Account Token Creator` 角色。

在專案之間複製模型：

### REST

> [!NOTE]
> **注意：**如果您使用自訂服務帳戶，請在請求 JSON 主體中加入 `customServiceAccount` 欄位。


在使用任何請求資料之前，請先進行以下替換：

- `DESTINATION_LOCATION`：您要將模型複製到的區域。例如，`us-central1`
- `DESTINATION_PROJECT_ID`：您要將模型複製到的專案 ID 或專案編號。
- `SOURCE_PROJECT_ID`：您的專案 ID 或專案編號。
- `SOURCE_LOCATION`：您要從中複製模型的 Agent Platform 區域。
- `SOURCE_MODEL_ID`：要複製的模型 ID 來源。
- `VERSION_ID`：（選用）要複製的模型版本的 ID（如果未提供，則複製預設版本）


HTTP 方法與 URL：

```
POST https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/DESTINATION_PROJECT_ID/locations/DESTINATION_LOCATION/models:copy
```


請求 JSON 主體：

```
   {
    "sourceModel": "projects/SOURCE_PROJECT_ID/locations/SOURCE_LOCATION/models/SOURCE_MODEL_ID"
    }
```

若要傳送您的請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI；或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/DESTINATION_PROJECT_ID/locations/DESTINATION_LOCATION/models:copy"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/DESTINATION_PROJECT_ID/locations/DESTINATION_LOCATION/models:copy" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
  {
    "name": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
    "metadata": {
      "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CopyModelOperationMetadata",
      "genericMetadata": {
        "createTime": "2022-07-01T00:10:55.621355Z",
        "updateTime": "2022-07-01T00:10:55.621355Z"
      }
    }
  }
```

<br />

### Console


<br />


請使用下列指示，將模型複製到不同的專案。

1. 在 Google Cloud console 中，前往 **Gemini Enterprise Agent Platform Model Registry** 頁面。[前往 Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在 Model Registry 中，選取要複製的模型的**更多動作**選單。
3. 按一下**複製模型**。
4. 選擇**到另一個專案**或**到另一個區域**。


**將模型複製到不同的專案**

1. 選擇**到另一個專案**。
2. 選擇要複製的模型版本。
3. 選擇要複製到的目的地專案。
4. 選擇目的地區域，例如 `us-central1`。
5. **進階選項**：可選擇加密方法，使用 Google 擁有且由 Google 管理的加密金鑰，或 Cloud Key Management Service 金鑰。

<br />

## 在位置之間複製模型

### REST


在使用任何請求資料之前，請先進行以下替換：

- `DESTINATION_LOCATION`：您使用 Agent Platform 的區域。例如，`us-central1`
- `SOURCE_LOCATION`：您要從中複製模型的 Agent Platform 區域。
- `PROJECT_ID`：您的專案 ID 或專案編號。
- `MODEL_ID`：要複製的模型 ID。
- `VERSION_ID`：（選用）要複製的模型版本的 ID（如果未提供，則複製預設版本）


HTTP 方法與 URL：

```
POST https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models:copy
```


請求 JSON 主體：

```
{"sourceModel": "projects/PROJECT_ID/locations/SOURCE_LOCATION/models/MODEL_ID[@VERSION_ID]"
}

```

若要傳送您的請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI；或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models:copy"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://DESTINATION_LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/models:copy" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
  {
    "name": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID/operations/OPERATION_ID",
    "metadata": {
      "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CopyModelOperationMetadata",
      "genericMetadata": {
        "createTime": "2022-07-01T00:10:55.621355Z",
        "updateTime": "2022-07-01T00:10:55.621355Z"
      }
    }
  }
```

### Console

<br />

進行跨區域複製時，您可以將模型複製為目標區域中的新模型，或複製為該區域中現有模型的新版本。


請使用下列指示來複製模型。

1. 在 Google Cloud console 中，前往 **Gemini Enterprise Agent Platform Model Registry** 頁面。[前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 在 Model Registry 中，選取要複製的模型的**更多動作**選單。
3. 按一下**複製模型**
4. 選擇**到另一個專案**或**到另一個區域**。


**將模型複製到不同的區域**

1. 選擇**到另一個區域**。
2. 選擇要複製的模型版本。
3. 選取**複製為新模型**或**複製為新版本**。
4. 選擇目的地區域。
5. 加入目的地模型名稱或模型 ID。如果您是第一次複製模型，系統會在新區域中為其指派預設別名。
