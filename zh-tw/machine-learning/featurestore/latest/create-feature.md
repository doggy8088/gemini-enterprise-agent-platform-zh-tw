---
title: "建立特徵"
original_title: "Create Feature"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature"
lastmod: "2026-11-20T00:25:30+00:00"
---

在您[建立特徵群組並將 BigQuery 資料表或 BigQuery 檢視表與其建立關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup)之後，就可以建立特徵。您可以為一個特徵群組建立多個特徵，並將每個特徵與 BigQuery 資料來源中的特定資料欄建立關聯。如需瞭解如何使用 BigQuery，請參閱 [BigQuery 文件](https://docs.cloud.google.com/bigquery/docs.md.txt)。

舉例來說，如果特徵群組 `featuregroup1` 與包含資料欄 `fval1` 及 `fval2` 中特徵值的 BigQuery 資料表 `datasource_1` 建立了關聯，您就可以在 `featuregroup1` 底下建立特徵 `feature_1`，並將它與資料欄 `fval1` 中的特徵值建立關聯。同樣地，您也可以建立另一個名為 `feature_2` 的特徵，並將它與資料欄 `fval2` 中的特徵值建立關聯。

特徵群組必須先有關聯的特徵資料來源，您才能建立特徵。如果特徵群組沒有關聯的資料來源，您必須先[更新特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featuregroup.md.txt)以關聯 BigQuery 資料來源，才能在其中建立特徵。

如要瞭解使用特徵群組與特徵註冊特徵資料對您而言是必要、選用還是不建議，請參閱下列內容：

- [為什麼要使用特徵群組與特徵？](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt#why_use_feature_groups_and_features)

- [何時不應使用特徵群組與特徵。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt#when_not_to_use_feature_groups_and_features)

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


請選取您打算如何使用本頁範例的分頁：

### Console


當您使用 Google Cloud 主控台存取 Google Cloud 服務和 API 時，不需要設定驗證。

### Python


如要在本機開發環境中使用本頁的 Python 範例，請安裝並初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），必須先
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要執行這個步驟。


   如果系統傳回驗證錯誤，且您使用的是外部身分提供者（IdP），請確認您已
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱
[為本機開發環境設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#local-development)。

### REST


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 在特徵群組中建立特徵

使用下列範例，在特徵群組中建立特徵，並將包含特徵值的資料欄與為該特徵群組註冊的 BigQuery 資料來源建立關聯。

### Console

請按照下列指示，使用 Google Cloud 主控台將特徵加入現有的特徵群組。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 在 **Feature groups** 區段中，按一下您要加入特徵的特徵群組所在資料列中的 ，然後按一下 **Add features**。

3. 為每個特徵輸入 **Feature name**，並按一下清單中對應的 BigQuery 來源資料欄名稱。如要加入更多特徵，請按一下 **Add another feature**。

4. 按一下 **Create**。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store


    def create_feature_sample(
        project: str,
        location: str,
        existing_feature_group_id: str,
        feature_id: str,
        version_column_name: str,
    ):
        aiplatform.init(project=project, location=location)
        feature_group = feature_store.FeatureGroup(existing_feature_group_id)
        feature = feature_group.create_feature(
            name=feature_id, version_column_name=version_column_name
        )
        return feature

- `project`：您的專案 ID。
- `location`：特徵群組所在的區域，例如 `us-central1`。
- `existing_feature_group_id`：您要在其中建立特徵的現有特徵群組名稱。
- `version_column_name`：選用。您要與特徵建立關聯的 BigQuery 資料表或檢視表中的資料欄。如果您未指定這個參數，預設會設為 <var translate="no">FEATURE_NAME</var>。
- `feature_id`：您要建立的新特徵名稱

### REST


如要建立 [`Feature`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features.md.txt#resource:-feature) 資源，請使用
[features.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：特徵群組所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREGROUP_NAME</var>：您要在其中建立特徵的特徵群組名稱。
- <var translate="no">FEATURE_NAME</var>：您要建立的新特徵名稱。
- <var translate="no">VERSION_COLUMN_NAME</var>：選用。您要與特徵建立關聯的 BigQuery 資料表或檢視表中的資料欄。如果您未指定這個參數，預設會設為 <var translate="no">FEATURE_NAME</var>。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features?feature_id=FEATURE_NAME
```


請求 JSON 主體：

```
{
  "version_column_name": "VERSION_COLUMN_NAME"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features?feature_id=FEATURE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features?feature_id=FEATURE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateFeatureOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T02:36:22.870679Z",
      "updateTime": "2023-09-18T02:36:22.870679Z"
    }
  }
}
```

<br />

## 後續步驟

- 瞭解如何[列出特徵群組中的所有特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-features.md.txt)。

- 瞭解如何[更新特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-feature.md.txt)。

- 瞭解如何[刪除特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-feature.md.txt)。

- 瞭解如何[更新特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featuregroup.md.txt)。

- 為特徵群組中的特徵設定[特徵監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt)。

- Vertex AI Feature Store 中的[線上供應類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt)。
