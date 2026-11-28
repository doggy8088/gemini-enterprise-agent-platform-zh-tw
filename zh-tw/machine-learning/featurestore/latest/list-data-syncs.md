---
title: "列出資料同步作業"
original_title: "List Data Syncs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-data-syncs"
lastmod: "2026-11-20T00:25:16+00:00"
---

您可以查看針對特定特徵檢視執行的資料同步作業清單。如果您想確認資料是否已從 BigQuery 資料來源成功同步，或特徵檢視的資料同步是否正在進行，這會很有幫助。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 列出特徵檢視中的同步作業

使用下列範例，查看針對某個特徵檢視執行的所有同步作業清單。

### REST


如要查看
[`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體中的資料同步作業清單，請使用
[featureViewSyncs.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list.md.txt)
方法傳送 `GET` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含該特徵檢視的線上商店名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要查看資料同步作業清單的特徵檢視名稱。


HTTP 方法和 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "featureViewSyncs": [
    {
      "name": "PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID_1",
      "createTime": "2023-09-11T15:33:24.906716Z",
      "dataTransfer": {
        "endTime": "2023-09-11T15:33:43.615598Z"
      },
      "finalStatus": {
        "code": 13
      },
      "runTime": {
        "endTime": "2023-09-11T15:33:43.615598Z"
      }
    },
    {
      "name": "PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID_2",
      "createTime": "2023-09-06T23:48:00.670844Z",
      "dataTransfer": {
        "endTime": "2023-09-06T23:48:19.086848Z"
      },
      "finalStatus": {
        "code": 13
      },
      "runTime": {
        "endTime": "2023-09-06T23:48:19.086848Z"
      }
    }
  ]
}
```

<br />

## 後續步驟

- 瞭解如何[手動啟動資料同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)。

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。
