---
title: "建立特徵檢視"
original_title: "Create Featureview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以在現有的線上商店執行個體中建立特徵檢視。建立特徵檢視時，您可以透過下列方式將特徵與其建立關聯：

- **從 加入特徵群組與特徵：** 與 Feature Registry 中現有的特徵群組與特徵建立關聯。特徵群組會指定 BigQuery 資料來源的位置。特徵群組中的特徵則指向該資料來源中的特定特徵資料欄。您可以將特徵檢視與多個特徵群組建立關聯。

- **從 BigQuery 來源加入特徵：** 直接關聯 BigQuery 資料來源（例如 BigQuery 資料表或檢視表），並指定至少一個實體 ID 資料欄。

建立特徵檢視之後，Vertex AI Feature Store 會從 BigQuery 資料來源同步最新的特徵值。如果您將查詢參數 `run_sync_immediately=true` 設為 true，Vertex AI Feature Store 會在您建立特徵檢視時同步特徵值。否則，Vertex AI Feature Store 會依照為特徵檢視指定的[同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)排程同步特徵值。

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

## 同步特徵檢視中的特徵資料

Vertex AI Feature Store 可以從 BigQuery 資料來源重新整理或同步特徵值到特徵檢視。您可以使用
[`FeatureView.sync_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#FeatureView.FIELDS.sync_config)
參數，指定特徵檢視的資料同步類型。

> [!NOTE]
> **注意：** 如果您的線上商店執行個體使用 Bigtable 線上供應，即使您同步資料，您從 BigQuery 來源資料表刪除的特徵記錄仍會保留在對應的特徵檢視中。如要刪除這些特徵記錄，您必須[刪除特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-featureview.md.txt)。

Vertex AI Feature Store 支援下列資料同步類型：

- **排程資料同步**：您可以指定資料同步的排程或頻率。無論線上商店執行個體指定的線上供應類型為何，您都可以為特徵檢視選擇這種排程資料同步。

  如果您的特徵檢視設定為使用排程資料同步，您可以選擇略過等待下一次排程同步作業，改為手動啟動資料同步。如需瞭解手動觸發資料同步，請參閱[將特徵資料同步至線上商店](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)。

  在線上供應期間，如果您只想供應最新特徵值（包括 null 值），必須使用下列設定：
  1. [透過建立特徵群組註冊特徵資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)，並將 `dense` 參數設為 `true`。

  2. 在[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)時，選擇 Bigtable 線上供應。

  3. 在建立特徵檢視時，選擇排程資料同步。

- **持續資料同步**：每當 BigQuery 資料來源中的特徵資料更新時，系統就會重新整理特徵資料。只有在符合下列所有條件時，您才能為特徵檢視選擇這種資料同步類型：

  - 線上商店執行個體設定為 Bigtable 線上供應。

  - 特徵檢視與特徵群組及特徵資源建立了關聯。

  - BigQuery 資料來源位於下列任一區域：

    - `eu`

    - `us`

    - `us-central1`

  持續資料同步有下列限制：
  - 如果您為特徵檢視選取持續資料同步，就無法更新該特徵檢視。

  - 系統只會從 BigQuery 資料來源同步新的特徵記錄。持續資料同步不會同步您在 BigQuery 中更新或刪除的特徵記錄。

  - Feature Registry 來源中的特徵群組必須以 BigQuery 資料表作為來源。

### 在排程資料同步期間最佳化費用

資料同步作業可能涉及 BigQuery 資源使用費用。請遵循下列指南，在資料同步期間最佳化這些費用並提升效能：

- 請勿將同步排程設定為比 BigQuery 來源中資料預期變更頻率更高的頻率。

- 最佳化 BigQuery 中特徵資料來源的大小。建立特徵檢視時，只加入線上供應所需的資料。

- 避免在 BigQuery 中執行複雜的匯總。對資料表或檢視表執行 `SELECT *` 查詢，以估算資料處理的資料量與時間。

- 設定線上商店的擴展選項時，將 `max_node_count` 設為夠高的值，以因應資料同步期間的高負載。

- 將同一個線上商店中不同特徵檢視的同步排程安排在不同時間。

- 如果您的 BigQuery 資料表包含大量歷史資料，請考慮使用時間戳記對資料表進行分割，並指定擷取特徵資料的時間範圍。這樣可以盡量減少同步期間擷取過時特徵資料的情況。

- 資料同步期間 Bigtable 使用量會增加。對於在 Bigtable 線上供應線上商店中建立的特徵檢視，請將同步作業安排在離峰時間，以獲得最佳效能。

## 為特徵檢視設定服務帳戶

每個特徵檢視在同步期間都會使用服務帳戶存取 BigQuery 中的來源資料。Vertex AI Feature Store 會將
[BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer)
Identity and Access Management（IAM）角色指派給這個服務帳戶。

根據預設，特徵檢視會使用為您的專案設定的服務帳戶。採用這種設定時，專案中任何有權建立特徵檢視的使用者，都能存取 BigQuery 中的特徵資料。

或者，您也可以將特徵檢視設定為使用其專屬的服務帳戶。Vertex AI Feature Store 隨後會為該特徵檢視設定專用服務帳戶。採用這種設定時，您可以限制對 BigQuery 中特徵資料的存取權，或將存取權授予其他使用者。您可以使用
[`FeatureView.service_agent_type`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#FeatureView.FIELDS.service_agent_type)
參數指定服務帳戶設定。請注意，Vertex AI Feature Store 會為每個設定為使用專用服務帳戶的特徵檢視，產生專屬的服務帳戶電子郵件地址。

如果特徵檢視設定為使用專用服務帳戶，您可以透過下列任一方式查看服務帳戶電子郵件地址：

- 使用 [featureViews.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/list.md.txt) 方法，[擷取線上商店執行個體中所有特徵檢視的清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-featureviews.md.txt)。

- 使用 [featureViews.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/get.md.txt) 方法擷取特徵檢視的詳細資料。

## 為特徵檢視設定向量擷取


> [!CAUTION]
>
> Gemini Enterprise Agent Platform Feature Store 的 Optimized 線上供應已淘汰。
> 自 2026 年 5 月 17 日起，將不再加入新功能，只提供重大
> 修補程式。2027 年 2 月 17 日，這項功能將完全
> 停用，API 將不再提供。
>
>
> 如要改善延遲與費用最佳化，請遷移至
> [Bigtable 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#bigtable_serving)。
> 如要有效率地儲存及供應 embeddings，請使用專為此打造的
> [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

<br />

您可以使用
[`FeatureView.index_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#IndexConfig) 參數，為在針對 Optimized 線上供應建立的線上商店中的特徵檢視設定向量擷取。如需瞭解如何準備或更新 BigQuery 資料來源以加入 `embedding` 資料欄來支援 embeddings，請參閱[資料來源準備指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt#guidelines)。

請注意，只有在建立特徵檢視時指定 BigQuery 來源 URI（而非從 Feature Registry 的特徵群組與特徵建立）時，您才能設定向量擷取及管理 embeddings。

如需瞭解如何使用 Vertex AI Feature Store 中的 embeddings 搜尋近似最近鄰居，請參閱
[使用 embeddings 搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt)。

## 從特徵群組建立特徵檢視

您可以根據使用特徵群組與特徵註冊的特徵資料，建立特徵檢視。如要將多個 BigQuery 資料來源與同一個特徵檢視建立關聯，您可以指定多個特徵群組。

如果您透過指定特徵群組與特徵來建立特徵檢視：

- 您的資料來源必須有 `feature_timestamp` 資料欄，且可以包含歷史資料。

- Vertex AI Feature Store 只會根據特徵時間戳記供應最新特徵值。

- 您無法為特徵檢視設定 embedding 管理功能。

### 建立使用預設服務帳戶設定的特徵檢視

使用下列範例，關聯多個特徵群組以建立特徵檢視，且不指定服務帳戶設定。

### REST


如要建立 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視執行個體名稱。
- <var translate="no">FEATUREGROUP_NAME_A</var> 與 <var translate="no">FEATUREGROUP_NAME_B</var>：您要從中將特徵加入特徵檢視的特徵群組名稱。
- <var translate="no">FEATURE_ID_A1</var> 與 <var translate="no">FEATURE_ID_A2</var>：特徵群組 <var translate="no">FEATUREGROUP_NAME_A</var> 中您要加入特徵檢視的特徵 ID。
- <var translate="no">FEATURE_ID_B1</var> 與 <var translate="no">FEATURE_ID_B2</var>：特徵群組 <var translate="no">FEATUREGROUP_NAME_B</var> 中您要加入特徵檢視的特徵 ID。
- <var translate="no">SYNC_CONFIG</var>：為特徵檢視輸入下列其中一種同步設定：
  - 如要使用排程資料同步，請以下列格式提供同步排程：  
    `"cron": "cron_schedule_expression"`  
    將 \`cron_schedule_expression\` 替換為代表將資料同步至特徵檢視之頻率的 cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
  - 如要使用持續資料同步，請輸入下列內容：  
    `"continuous": true` 只有在包含特徵檢視的線上商店執行個體設定為 Bigtable 線上供應時，您才能使用持續資料同步。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "feature_registry_source": {
    "feature_groups": [
      {
        "feature_group_id": "FEATUREGROUP_NAME_A",
        "feature_ids": [ "FEATURE_ID_A1", "FEATURE_ID_A2" ]
      },
      {
        "feature_group_id": "FEATUREGROUP_NAME_B",
        "feature_ids": [ "FEATURE_ID_B1", "FEATURE_ID_B2" ]
      }
    ]
  },
  "sync_config": {
    SYNC_CONFIG
  }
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

### 建立使用專用服務帳戶的特徵檢視

使用下列範例，透過設定專用服務帳戶，從特徵群組建立特徵檢視。

### REST


如要建立 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視執行個體名稱。
- <var translate="no">FEATUREGROUP_NAME_A</var> 與 <var translate="no">FEATUREGROUP_NAME_B</var>：您要從中將特徵加入特徵檢視的特徵群組名稱。
- <var translate="no">FEATURE_ID_A1</var> 與 <var translate="no">FEATURE_ID_A2</var>：特徵群組 <var translate="no">FEATUREGROUP_NAME_A</var> 中您要加入特徵檢視的特徵 ID。
- <var translate="no">FEATURE_ID_B1</var> 與 <var translate="no">FEATURE_ID_B2</var>：特徵群組 <var translate="no">FEATUREGROUP_NAME_B</var> 中您要加入特徵檢視的特徵 ID。
- <var translate="no">SYNC_CONFIG</var>：為特徵檢視輸入下列其中一種同步設定：
  - 如要使用排程資料同步，請以下列格式提供同步排程：  
    `"cron": "cron_schedule_expression"`  
    將 \`cron_schedule_expression\` 替換為代表將資料同步至特徵檢視之頻率的 cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
  - 如要使用持續資料同步，請輸入下列內容：  
    `"continuous": true` 只有在包含特徵檢視的線上商店執行個體設定為 Bigtable 線上供應時，您才能使用持續資料同步。
- <var translate="no">SERVICE_AGENT_TYPE</var>：特徵檢視的服務帳戶設定。如要為特徵檢視使用專用服務帳戶，請輸入 `SERVICE_AGENT_TYPE_FEATURE_VIEW`。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "feature_registry_source": {
    "feature_groups": [
      {
        "feature_group_id": "FEATUREGROUP_NAME_A",
        "feature_ids": [ "FEATURE_ID_A1", "FEATURE_ID_A2" ]
      },
      {
        "feature_group_id": "FEATUREGROUP_NAME_B",
        "feature_ids": [ "FEATURE_ID_B1", "FEATURE_ID_B2" ]
      }
    ]
  },
  "sync_config": {
    SYNC_CONFIG
  },
  "service_agent_type": "SERVICE_AGENT_TYPE",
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

## 從 BigQuery 來源建立特徵檢視

如果您想在線上供應特徵，又不想使用特徵群組與特徵註冊 BigQuery 資料來源，您可以指定 BigQuery 資料來源的 URI 來建立特徵檢視。

如果您透過指定資料來源來建立特徵檢視：

- 您無法在 BigQuery 資料表或檢視表中加入 `feature_timestamp` 資料欄。

- 您無法在資料來源中加入歷史特徵值。每一列都必須包含不重複的實體 ID。

### 建立使用預設服務帳戶且不支援 embeddings 的特徵檢視

使用下列範例，直接關聯 BigQuery 資料來源且不指定服務帳戶設定，建立不支援 embeddings 的特徵檢視。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store
    from typing import List


    def create_feature_view_from_bq_source(
        project: str,
        location: str,
        existing_feature_online_store_id: str,
        feature_view_id: str,
        bq_table_uri: str,
        entity_id_columns: List[str],
    ):
        aiplatform.init(project=project, location=location)
        fos = feature_store.FeatureOnlineStore(existing_feature_online_store_id)
        fv = fos.create_feature_view(
            name=feature_view_id,
            source=feature_store.utils.FeatureViewBigQuerySource(
                uri=bq_table_uri, entity_id_columns=entity_id_columns
            ),
        )
        return fv

- `project`：您的專案 ID。
- `location`：您要建立特徵檢視的區域，例如 `us-central1`。
- `existing_feature_online_store_id`：您要在其中建立特徵檢視的線上商店執行個體名稱。
- `feature_view_id`：您要建立的新特徵檢視執行個體名稱。
- `bq_table_uri`：BigQuery 來源資料表或檢視表的 URI。
- `entity_id_columns`：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`。
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`。

### REST


如要建立 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視名稱。
- <var translate="no">PROJECT_NAME</var>：您的專案名稱。
- <var translate="no">DATASET_NAME</var>：您的 BigQuery 資料集名稱。
- <var translate="no">TABLE_NAME</var>：您的 BigQuery 資料集中的資料表名稱。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`
- <var translate="no">CRON</var>：代表將資料同步至特徵檢視之頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": "ENTITY_ID_COLUMNS"
  },
  "sync_config": {
    "cron": "CRON"
  }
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

### 建立使用預設服務帳戶且支援 embeddings 的特徵檢視

使用下列範例，直接關聯 BigQuery 資料來源並採用預設服務帳戶設定，建立支援 embeddings 的特徵檢視。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store
    from typing import List


    def create_feature_view_from_bq_source_with_embedding_management(
        project: str,
        location: str,
        existing_feature_online_store_id: str,
        feature_view_id: str,
        bq_table_uri: str,
        entity_id_columns: List[str],
        embedding_column: str,
        embedding_dimensions: int,
    ):
        aiplatform.init(project=project, location=location)

        fos = feature_store.FeatureOnlineStore(existing_feature_online_store_id)

        bigquery_source = feature_store.utils.FeatureViewBigQuerySource(
            uri=bq_table_uri,
            entity_id_columns=entity_id_columns,
        )
        index_config = feature_store.utils.IndexConfig(
            embedding_column=embedding_column,
            dimensions=embedding_dimensions,
            algorithm_config=feature_store.utils.TreeAhConfig(),
        )
        fv = fos.create_feature_view(
            name=feature_view_id,
            source=bigquery_source,
            index_config=index_config,
        )
        return fv

- `project`：您的專案 ID。
- `location`：您要建立特徵檢視的區域，例如 `us-central1`。
- `existing_feature_online_store_id`：您要在其中建立特徵檢視的線上商店執行個體名稱。
- `feature_view_id`：您要建立的新特徵檢視執行個體名稱。
- `bq_table_uri`：BigQuery 來源資料表或檢視表的 URI。
- `entity_id_columns`：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`。
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`。
- `embedding_column`：包含用於為向量搜尋建立索引之來源資料的資料欄名稱。只有在您想以特徵檢視管理 embeddings 時，才需要提供這項資訊。
- `embedding_dimensions`：選用。embedding 資料欄中 embedding 的大小，以維度數量表示。

### REST


如要建立 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視名稱。
- <var translate="no">PROJECT_NAME</var>：您的專案名稱。
- <var translate="no">DATASET_NAME</var>：您的 BigQuery 資料集名稱。
- <var translate="no">TABLE_NAME</var>：您的 BigQuery 資料集中的資料表名稱。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`
- <var translate="no">CRON</var>：代表將資料同步至特徵檢視之頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
- <var translate="no">EMBEDDING_COLUMN</var>：包含用於為向量搜尋建立索引之來源資料的資料欄名稱。只有在您想以特徵檢視管理 embeddings 時，才需要提供這項資訊。
- <var translate="no">FILTER_COLUMN_1</var> 與 <var translate="no">FILTER_COLUMN_2</var>：選用：用於篩選向量搜尋結果的資料欄名稱。
- <var translate="no">CROWDING_COLUMN</var>：選用：包含 crowding 屬性的資料欄名稱。
- <var translate="no">EMBEDDING_DIMENSION</var>：選用：embedding 資料欄中 embedding 的大小，以維度數量表示。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": "ENTITY_ID_COLUMNS"
  },
  "sync_config": {
    "cron": "CRON"
  },
  "index_config": {
    "embedding_column": "EMBEDDING_COLUMN",
    "filter_columns": ["FILTER_COLUMN_1", "FILTER_COLUMN_2"],
    "crowding_column": "CROWDING_COLUMN",
    "embedding_dimension": EMBEDDING_DIMENSION
    "tree_ah_config": {}
  }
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

### 建立使用專用服務帳戶且不含 embedding 管理功能的特徵檢視

使用下列範例，直接關聯 BigQuery 資料來源並指定服務帳戶設定，建立不支援 embeddings 的特徵檢視。

### REST


如要建立支援 embeddings 的 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求，並指定 [`FeatureView.index_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#IndexConfig)
參數。請注意，只有在線上商店設定為 Optimized 線上供應時，您才能使用 embedding 管理功能。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視名稱。
- <var translate="no">PROJECT_NAME</var>：您的專案名稱。
- <var translate="no">DATASET_NAME</var>：您的 BigQuery 資料集名稱。
- <var translate="no">TABLE_NAME</var>：您的 BigQuery 資料集中的資料表名稱。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`
- <var translate="no">CRON</var>：代表將資料同步至特徵檢視之頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
- <var translate="no">SERVICE_AGENT_TYPE</var>：特徵檢視的服務帳戶設定。如要為特徵檢視使用專用服務帳戶，請輸入 `SERVICE_AGENT_TYPE_FEATURE_VIEW`。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": "ENTITY_ID_COLUMNS"
  },
  "sync_config": {
    "cron": "CRON"
  },
  "service_agent_type": "SERVICE_AGENT_TYPE",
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

### 建立具備 embedding 管理功能且使用專用服務帳戶的特徵檢視

使用下列範例，直接關聯 BigQuery 資料來源並指定服務帳戶設定，建立支援 embeddings 的特徵檢視。

### REST


如要建立支援 embeddings 的 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
資源，請使用
[featureViews.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/create.md.txt)
方法傳送 `POST` 請求，並指定 [`FeatureView.index_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#IndexConfig)
參數。請注意，只有在線上商店設定為 Optimized 線上供應時，您才能使用 embedding 管理功能。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵檢視的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：您要在其中建立特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要建立的新特徵檢視名稱。
- <var translate="no">PROJECT_NAME</var>：您的專案名稱。
- <var translate="no">DATASET_NAME</var>：您的 BigQuery 資料集名稱。
- <var translate="no">TABLE_NAME</var>：您的 BigQuery 資料集中的資料表名稱。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`
- <var translate="no">CRON</var>：代表將資料同步至特徵檢視之頻率的 Cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
- <var translate="no">SERVICE_AGENT_TYPE</var>：特徵檢視的服務帳戶設定。如要為特徵檢視使用專用服務帳戶，請輸入 `SERVICE_AGENT_TYPE_FEATURE_VIEW`。
- <var translate="no">EMBEDDING_COLUMN</var>：包含用於為向量搜尋建立索引之來源資料的資料欄名稱。只有在您想以特徵檢視管理 embeddings 時，才需要提供這項資訊。
- <var translate="no">FILTER_COLUMN_1</var> 與 <var translate="no">FILTER_COLUMN_2</var>：選用：用於篩選向量搜尋結果的資料欄名稱。
- <var translate="no">CROWDING_COLUMN</var>：選用：包含 crowding 屬性的資料欄名稱。
- <var translate="no">EMBEDDING_DIMENSION</var>：選用：embedding 資料欄中 embedding 的大小，以維度數量表示。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```


請求 JSON 主體：

```
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": "ENTITY_ID_COLUMNS"
  },
  "sync_config": {
    "cron": "CRON"
  },
  "service_agent_type": "SERVICE_AGENT_TYPE",
  "index_config": {
    "embedding_column": "EMBEDDING_COLUMN",
    "filter_columns": ["FILTER_COLUMN_1", "FILTER_COLUMN_2"],
    "crowding_column": "CROWDING_COLUMN",
    "embedding_dimension": EMBEDDING_DIMENSION
    "tree_ah_config": {}
  }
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

<br />

## 後續步驟

- 瞭解如何[在線上供應特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt)。

- 瞭解如何[更新特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featureview.md.txt)。

- 瞭解如何[刪除特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-featureview.md.txt)。
