---
title: "刪除特徵群組"
original_title: "Delete Featuregroup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-featuregroup"
lastmod: "2026-11-20T00:25:09+00:00"
---

刪除特徵群組時，系統會自動取消註冊曾為該特徵群組註冊的任何
BigQuery 資料來源。如果
特徵群組包含現有特徵，您可以使用 `force` 查詢參數
刪除該特徵群組。刪除特徵群組會將
BigQuery 資料表或檢視表從特徵登錄庫中取消註冊，
不會影響這些資料來源中包含的特徵資料。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取您打算如何使用本頁範例的分頁：

### Console


當您使用 Google Cloud 主控台存取 Google Cloud 服務和
API 時，不需要設定驗證。

### REST


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 刪除特徵群組

使用下列範例，連同特徵群組的特徵一併刪除該特徵群組。

### Console

請按照下列指示，使用 Google Cloud 主控台刪除特徵群組及其所有特徵。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 在 **Feature groups** 區段中，勾選您要刪除的特徵群組旁的核取方塊。

3. 按一下 **Delete**，然後按一下 **Confirm**。

### REST


如要刪除 [`FeatureGroup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.md.txt#resource:-featuregroup)
資源，請使用
[featureGroups.delete](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups/delete.md.txt)
方法傳送 `DELETE` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：特徵群組所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATURE_GROUP_NAME</var>：您要刪除的特徵群組名稱。
- <var translate="no">BOOLEAN</var>：選用：如要即使特徵群組包含特徵也將其刪除，請輸入 `true`。預設值為 `false`。


HTTP 方法和網址：

```
DELETE https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATURE_GROUP_NAME?force=BOOLEAN
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATURE_GROUP_NAME?force=BOOLEAN"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATURE_GROUP_NAME?force=BOOLEAN" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T04:54:03.632646Z",
      "updateTime": "2023-09-15T04:54:03.632646Z"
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

- 瞭解如何[建立特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)。

- 瞭解如何[更新特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featuregroup.md.txt)。

- 瞭解如何[從特徵群組中刪除特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-feature.md.txt)。
