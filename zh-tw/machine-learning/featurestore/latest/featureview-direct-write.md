---
title: "直接將特徵寫入特徵檢視"
original_title: "Featureview Direct Write"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/featureview-direct-write"
lastmod: "2026-11-20T00:24:58+00:00"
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

如果您的線上商店使用 Bigtable 線上供應，您可以直接更新特徵檢視中的特徵值，無需即時更新特徵資料來源。您可以更新現有 ID 的特徵值，也可以加入新的實體 ID 以及對應的特徵值。在下列情況下可使用這項功能：

- 您想以比批次同步更快的速度將特徵寫入線上商店，同時將資料新鮮度維持在 100 毫秒以內。

- 您想擷取特徵寫入線上商店的時間戳記。

Vertex AI Feature Store 不會根據直接寫入特徵檢視執行個體的特徵資料，更新 BigQuery 中的特徵資料來源。在資料同步期間，Vertex AI Feature Store 會以時間戳記最新的特徵值更新特徵檢視。舉例來說，如果您直接在特徵檢視中更新某個特徵值，隨後又在 BigQuery 來源中更新同一個特徵，那麼在下一次資料同步時，Vertex AI Feature Store 會以 BigQuery 中最近更新的特徵值更新特徵檢視。

如果您想為用於多個特徵檢視的特徵資料欄加入或更新特徵值，必須分別對每個特徵檢視進行相同的更新。

如果線上商店執行個體設定為 Optimized 線上供應
([已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt))，您就無法將特徵直接寫入該線上商店內的特徵檢視。

請注意，這項功能無法讓您在特徵檢視中加入或移除特徵資料欄。此外，您也無法刪除現有的特徵值或實體 ID。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。

1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱 Google Cloud 驗證文件中的
[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 直接在特徵檢視中更新特徵

使用下列範例，將特徵寫入特徵檢視中的某個實體。

### REST


如要將特徵值直接寫入
[`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
執行個體，請使用
[`featureViews.directWrite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/directWrite.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要寫入特徵的特徵檢視所在區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含該特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要寫入特徵的新特徵檢視執行個體名稱。
- <var translate="no">ENTITY_ID</var>：您要加入特徵值的實體 ID。
- <var translate="no">FEATURE_1</var> 和 <var translate="no">FEATURE_2</var>：您要加入的特徵。
- <var translate="no">FEATURE_1_VALUE</var> 和 <var translate="no">FEATURE_2_VALUE</var>：分別為 <var translate="no">FEATURE_1</var> 和 <var translate="no">FEATURE_2</var> 的特徵值。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:directWrite
```


請求 JSON 主體：

```
[
  {
      "feature_view": "LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      "data_key_and_feature_values": {
        "data_key": {
          "key": "ENTITY_ID"
        },
        "features": [{
          "name": "FEATURE_1",
          "value_and_timestamp": {
            "value": {
              "string_value": "FEATURE_1_VALUE"
            }
          }
        },
        {
          "name": "FEATURE_2",
          "value_and_timestamp": {
            "value": {
              "string_value": "FEATURE_2_VALUE"
            }
          }
        }
      ]
    }
  }
]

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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:directWrite"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:directWrite" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "status": {},
  "writeResponses": [
    {
      "dataKey": {
        "key": "ENTITY_ID"
      },
      "onlineStoreWriteTime": "2025-04-01T01:30:09.525061Z"
    }
  ]
}
```

<br />

## 後續步驟

- 瞭解如何[手動啟動資料同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)。

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。
