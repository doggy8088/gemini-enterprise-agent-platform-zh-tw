---
title: "列出特徵檢視"
original_title: "List Feature Views"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-featureviews"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以擷取在 Google Cloud 專案的線上商店中建立的所有特徵檢視執行個體清單。針對每個特徵檢視，您也可以查看其特徵資料來源，可能是下列其中之一：

- 一或多個特徵群組及其構成特徵。每個特徵群組都與一個特徵資料來源建立關聯，例如 BigQuery 資料表或檢視表。每個特徵都指定 BigQuery 資料來源中的一個資料欄。

- 直接與特徵檢視建立關聯的 BigQuery 資料表或檢視表。

如果特徵檢視設定為使用專屬服務帳戶，該特徵檢視的詳細資料也會包含相關聯的服務帳戶電子郵件地址。如需瞭解如何建立具有專屬服務帳戶設定的特徵檢視，請參閱
[為特徵檢視設定服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#serviceaccount)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取您打算如何使用本頁範例的分頁：

### Console


當您使用 Google Cloud 主控台存取 Google Cloud 服務和 API 時，不需要設定驗證。

### REST


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 列出線上商店中的特徵檢視

使用下列範例，擷取為專案中特定位置的線上商店建立的特徵檢視清單。

### Console

使用下列操作說明，透過 Google Cloud 主控台查看線上商店中的特徵檢視清單。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 按一下 **Online store**。

3. 按一下線上商店的名稱，在 **Online store details** 頁面查看其詳細資料。

4. 在 **Feature views** 區段中，您可以查看所選位置的所有線上商店清單。

### REST


如要擷取在專案中特定線上商店內建立的所有 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體清單，請使用
[featureViews.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/list.md.txt)
方法傳送 `GET` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要查看特徵檢視清單的線上商店名稱。


HTTP 方法和網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews" | Select-Object -Expand Content
```
您應該會收到類似下列內容的 JSON 回應。如果回應中列出的任一特徵檢視具有專屬服務帳戶設定，其詳細資料中也會列出服務帳戶電子郵件地址。在這個範例中，<var translate="no">SERVICE_ACCOUNT_EMAIL</var> 是與特徵檢視 <var translate="no">FEATUREVIEW_NAME_1</var> 建立關聯的服務帳戶電子郵件地址。

```
{
  "featureViews": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME_1",
      "createTime": "2023-09-06T23:46:49.936284Z",
      "updateTime": "2023-09-06T23:46:49.936284Z",
      "etag": "sample_etag",
      "featureRegistrySource": {
        "featureGroups": [
          {
            "featureGroupId": "FEATUREGROUP_ID",
            "featureIds": [
              "FEATURE_ID_1",
              "FEATURE_ID_2",
            ]
          }
        ]
      }
      "serviceAccountEmail": "SERVICE_ACCOUNT_EMAIL"
    },
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME_2",
      "createTime": "2024-02-05T23:48:49.936284Z",
      "updateTime": "2024-02-05T23:48:49.936284Z",
      "etag": "sample_etag",
      "featureRegistrySource": {
        "featureGroups": [
          {
            "featureGroupId": "FEATUREGROUP_ID",
            "featureIds": [
              "FEATURE_ID_3",
              "FEATURE_ID_4",
            ]
          }
        ]
      }
    }
  ]
}
```

<br />

## 後續步驟

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。

- 瞭解如何[刪除特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-featureview.md.txt)。

- [新增更多特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)。
