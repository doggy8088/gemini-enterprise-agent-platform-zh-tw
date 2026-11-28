---
title: "同步資料"
original_title: "Sync Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data"
lastmod: "2026-11-20T00:25:16+00:00"
---

如果您的特徵檢視設定為使用排程資料同步，您可以
選擇略過等待下一次排程同步作業，改為手動
啟動資料同步。

如果您的特徵檢視設定為使用持續資料同步，您就無法手動觸發資料同步。如需瞭解 Vertex AI Feature Store 支援的資料同步類型，以及如何為特徵檢視設定同步類型的詳細資訊，請參閱
[在特徵檢視中同步特徵資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_featuredata)。

請注意，如要同步整個線上存放區的資料，您需要同步
其所有特徵檢視的資料。

資料同步可能會產生 BigQuery 資源使用費用。如需瞭解如何為特徵檢視設定同步排程時最佳化費用的資訊，請參閱[在同步期間最佳化費用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_optimize_costs)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 手動啟動資料同步

使用下列範例，在設定為排程資料同步的特徵檢視中手動啟動資料同步。

請注意，一個特徵檢視在任何時間點都只能有一個資料同步作業處於進行中狀態。如果您在另一個同步進行期間嘗試手動啟動資料同步，新的同步作業會等到進行中的同步作業結束後才開始。

> [!CAUTION]
> **注意：** 如果您的特徵檢視設定為[持續資料同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_featuredata)，您就無法觸發資料同步。如果您的特徵檢視設定為持續資料同步，只要 BigQuery 資料來源中的特徵資料更新，特徵資料就會隨之重新整理。

### REST


如要在
[`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 中手動啟動資料同步，請使用
[featureViews.sync](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/sync.md.txt)
方法傳送 `POST` 請求。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：線上存放區所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含該特徵檢視的線上存放區名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要手動啟動資料同步的特徵檢視名稱。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:sync
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:sync"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:sync" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "featureViewSync": "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID"
}
```

<br />

## 後續步驟

- 瞭解如何[查看為特徵檢視執行的所有資料同步作業清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-data-syncs.md.txt)。

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)
