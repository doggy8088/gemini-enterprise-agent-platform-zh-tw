---
title: "刪除持續性資源"
original_title: "Delete a persistent resource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-delete"
lastmod: "2026-11-20T00:25:24+00:00"
---
持續性資源會一直可用，直到遭到刪除為止。刪除之後，若發生缺貨，便無法保證您能再次建立相同資源類型的持續性資源。本頁說明如何使用 Google Cloud 主控台、Google Cloud CLI、Agent Platform SDK for Python 和 REST API 刪除持續性資源。

## 必要角色


如要取得刪除持續性資源所需的權限，

請要求管理員將
[Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin)（`roles/aiplatform.admin`）IAM 角色授予您在專案中的身分。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含
`aiplatform.persistentResources.delete`
權限，
這是刪除持續性資源所需的權限。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
這項權限。

## 刪除持續性資源

如要瞭解不再需要持續性資源時如何刪除，請選取下列其中一個分頁。請注意，如果您刪除持續性資源時，上面有自訂工作正在執行，這些自訂工作會在持續性資源刪除之前自動取消。

### 主控台

如要在 Google Cloud 主控台中刪除持續性資源，請執行下列操作：

1. 在 Google Cloud 主控台中，前往**持續性資源**頁面。

   [前往持續性資源](https://console.cloud.google.com/agent-platform/training/persistent-resources)
2. 按一下要刪除的持續性資源名稱。

3. 按一下**刪除**。

4. 按一下**確認**。


### gcloud


使用下列任何指令資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要刪除的持續性資源的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要刪除的持續性資源所在的區域。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：要刪除的持續性資源的 ID。


執行下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources delete PERSISTENT_RESOURCE_ID \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources delete PERSISTENT_RESOURCE_ID `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources delete PERSISTENT_RESOURCE_ID ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

您應該會收到類似下列的回應：

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
Request to delete the PersistentResource [projects/sample-project/locations/us-central1/persistentResources/test-persistent-resource] has been sent.

You may view the status of your persistent resource with the command

  $ gcloud ai persistent-resources describe projects/sample-project/locations/us-central1/persistentResources/test-persistent-resource
```

### Python


試用這個範例之前，請先依照
[使用用戶端程式庫的 Agent Platform 快速入門指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定操作說明進行設定。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google.cloud.aiplatform.preview import persistent_resource

resource_to_delete = persistent_resource.PersistentResource(
    PERSISTENT_RESOURCE_ID
)

# Delete the persistent resource.
resource_to_delete.delete(sync=True)
```

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要刪除的持續性資源的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要刪除的持續性資源所在的區域。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：要刪除的持續性資源的 ID。


HTTP 方法與網址：

```
DELETE https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，其會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/123456789012/locations/us-central1/operations/1234567890123456789",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-07-28T17:22:08.316883Z",
      "updateTime": "2023-07-28T17:22:08.316883Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
```

<br />

## 後續步驟

- [瞭解持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。
- [在持續性資源上執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train.md.txt)。
- [建立及使用持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)。
- [取得持續性資源的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt)。
- [重新啟動持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-reboot.md.txt).
