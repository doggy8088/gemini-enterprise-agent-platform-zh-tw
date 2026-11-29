---
title: "重新啟動持續性資源"
original_title: "Reboot a persistent resource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-reboot"
lastmod: "2026-11-20T00:25:30+00:00"
---
您可以重新啟動任何處於 `RUNNING` 或 `ERROR` 狀態的持續性資源。重新啟動持續性資源可讓您從持續性資源無法自行復原的錯誤中復原。您也可以重新啟動持續性資源，手動取得較新的叢集。本頁說明如何使用 Google Cloud 主控台和 REST API 重新啟動持續性資源。

<br />

## 必要角色


如要取得重新啟動持續性資源所需的權限，

請要求管理員將
[Agent Platform Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin)（`roles/aiplatform.admin`）IAM 角色授予您在專案中的身分。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含
`aiplatform.persistentResources.update`
權限，
這是重新啟動持續性資源所需的權限。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
這項權限。

## 重新啟動持續性資源

請選取下列其中一個分頁，查看重新啟動持續性資源的操作說明。請確認持續性資源上沒有訓練工作正在執行。

### 主控台

如要在 Google Cloud 主控台中重新啟動持續性資源，請執行下列操作：

1. 在 Google Cloud 主控台中，前往**持續性資源**頁面。

   [前往持續性資源](https://console.cloud.google.com/agent-platform/training/persistent-resources)
2. 在要重新啟動的持續性資源名稱旁邊，按一下
   垂直省略符號 ()。

3. 按一下**重新啟動**。

4. 按一下**確認**。


### gcloud


使用下列任何指令資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要重新啟動的持續性資源的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要重新啟動的持續性資源所在的區域。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：要重新啟動的持續性資源的 ID。


執行下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources reboot PERSISTENT_RESOURCE_ID \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources reboot PERSISTENT_RESOURCE_ID `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai persistent-resources reboot PERSISTENT_RESOURCE_ID ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

您應該會收到類似下列的回應：

```
Using endpoint [https://us-central1-aiplatform.googleapis.com/]
Request to reboot the PersistentResource [projects/sample-project/locations/us-central1/persistentResources/test-persistent-resource] has been sent.

You may view the status of your persistent resource with the command

  $ gcloud ai persistent-resources describe projects/sample-project/locations/us-central1/persistentResources/test-persistent-resource
```

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：要重新啟動的持續性資源的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要重新啟動的持續性資源所在的區域。
- <var class="edit" scope="PERSISTENT_RESOURCE_ID" translate="no">PERSISTENT_RESOURCE_ID</var>：要重新啟動的持續性資源的 ID。


HTTP 方法與網址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID:reboot
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，其會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID:reboot"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，使用您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/persistentResources/PERSISTENT_RESOURCE_ID:reboot" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
response: 
  {
    "name": "projects/123456789012/locations/us-central1/persistentResources/test-persistent-resource/operations/1234567890123456789",
    "metadata": {
      "@type": "type.googleapis.com/google.cloud.aiplatform.v1.RebootPersistentResourceOperationMetadata",
      "genericMetadata": {
        "createTime": "2024-03-18T17:31:54.955004Z",
        "updateTime": "2024-03-18T17:31:55.204817Z",
        "state": "RUNNING",
        "worksOn": [
          "projects/123456789012/locations/us-central1/persistentResources/test-persistent-resource"
        ]
      },
      "progressMessage": "Waiting for persistent resource shut down."
    }
  }
```

<br />

重新啟動持續性資源是
[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)，
在此期間無法刪除持續性資源。該作業包含
`progressMessage` 欄位，若發生錯誤，系統會在其中填入錯誤狀態。作業指出 `"done: true"` 後，
請[查看持續性資源的狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt#get_information_about_a_persistent_resource)。如果持續性資源處於 `RUNNING`
狀態，表示重新啟動成功，且已可執行訓練工作。

## 限制

重新啟動持續性資源有下列限制：

- 在某些情況下，重新啟動持續性資源時可能會失去稀缺資源的容量。無法保證完整保留資源。
- Agent Platform 上的 Ray 不支援重新啟動。
- 含有自動調整資源配置工作站集區的持續性資源，會以最少副本數重新啟動。

## 後續步驟

- [瞭解持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。
- [建立及使用持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)。
- [在持續性資源上執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train.md.txt)。
- [取得持續性資源的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt)。
- [刪除持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-delete.md.txt).
