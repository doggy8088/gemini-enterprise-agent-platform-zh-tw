---
title: "更新特徵群組"
original_title: "Update Featuregroup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featuregroup"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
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

您可以更新特徵群組，將 BigQuery 資料表或檢視表
註冊為該特徵群組的特徵資料來源。如果特徵群組已經有
關聯的資料來源，您可以改為關聯不同的 BigQuery
資料表或檢視表作為特徵資料來源。

> [!CAUTION]
> **注意：** 即使特徵群組已有關聯的特徵檢視與特徵，您仍然可以更新特徵群組。如果更新後的資料來源排除了某個正用於線上供應，或與特徵檢視或特徵建立關聯的資料欄，那麼您也需要更新該[特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)或[特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-feature.md.txt)。

在建立或更新特徵群組時，您可以選擇以標籤形式，將使用者定義的
中繼資料加入特徵群組。如需瞭解
如何更新特徵群組的使用者定義標籤，請參閱
[更新特徵群組的標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/feature-labels.md.txt#feature_group)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 更新特徵群組

使用下列範例，更新特徵群組。

### REST


如要更新 [`FeatureGroup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.md.txt#resource:-featuregroup)
資源，請使用
[featureGroups.patch](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups/patch.md.txt)
方法傳送 `PATCH` 請求。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：特徵群組所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATURE_GROUP_NAME</var>：您要更新的特徵群組名稱。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`。
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`。
- <var translate="no">BIGQUERY_SOURCE_URI</var>：您要與特徵群組建立關聯的 BigQuery 來源資料表或檢視表的 URI。


HTTP 方法與 URL：

```
PATCH https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATURE_GROUP_NAME
```


請求 JSON 主體：

```
{
  "big_query": {
    "entity_id_columns": "ENTITY_ID_COLUMNS",
    "big_query_source": {
      "input_uri": "BIGQUERY_SOURCE_URI"
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATURE_GROUP_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATURE_GROUP_NAME" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATURE_GROUP_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateFeatureGroupOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T03:00:13.060636Z",
      "updateTime": "2023-09-18T03:00:13.060636Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.FeatureGroup",
    "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATURE_GROUP_NAME"
  }
}
```

<br />

## 後續步驟

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。

- 瞭解如何[更新特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-feature.md.txt)。

- 瞭解如何[刪除特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。
