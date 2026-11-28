---
title: "建立特徵群組"
original_title: "Create Featuregroup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup"
lastmod: "2026-11-20T00:25:09+00:00"
---

是與包含您特徵資料的 BigQuery 資料表或檢視表建立關聯的資源。特徵群組可以包含多個 ，其中每個特徵都與特徵資料來源中的一個資料欄建立關聯。如果您想在 Feature Registry 中註冊特徵資料來源，請建立特徵群組，然後將特徵[加入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)其中。

建立特徵群組並關聯 BigQuery 資料來源之後，您就可以[建立特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)，將其與資料來源中的資料欄建立關聯。請注意，雖然在建立特徵群組時關聯資料來源是選用步驟，但在該特徵群組中建立特徵之前，您必須先關聯 BigQuery 資料表或檢視表。每個特徵都對應到與特徵群組建立關聯的資料來源中的一個資料欄。

## 為什麼要使用特徵群組與特徵？

註冊特徵資料來源是選用步驟。不過，在下列情境中，您必須透過建立特徵群組與特徵來註冊特徵資料：

- **使用時間序列格式的歷史資料訓練模型**：如果特徵資料來源同時包含最新與歷史特徵資料，且同一實體 ID 有多筆特徵記錄，請加入 `feature_timestamp` 資料欄，將這些資料格式化為時間序列。在這種情境下，您必須使用特徵群組與特徵註冊資料來源。之後您就可以透過下列方式供應特徵：

  - 使用[線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt)，根據時間戳記供應最新特徵值，以進行即時預測。

  - 使用[離線供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features.md.txt)，供應最新與歷史特徵值以訓練模型。

- **匯總多個來源的特徵**：在[建立特徵檢視執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)時，使用特徵群組匯總多個 BigQuery 資料來源中的特定資料欄。

- **供應 null 特徵值**：在線上供應期間，如果您只想供應最新特徵值（包括 null 值），請建立特徵群組並將 `dense` 參數設為 `true`，以註冊特徵資料來源。

  > [!NOTE]
  > **注意：** 如要供應 null 特徵值，您還必須使用設定為 Bigtable 線上供應的線上商店執行個體，並在特徵檢視中使用排程資料同步。

- **在特徵檢視中使用持續資料同步**：使用特徵檢視中的持續資料同步之前，必須先註冊特徵。

  > [!NOTE]
  > **注意：** 如要使用持續資料同步，您還必須符合下列需求：
  > - 線上商店執行個體必須設定為 Bigtable 線上供應。
  > - 關聯的 BigQuery 資料來源必須位於 `eu`、`us` 或 `us-central1`。

- **監控特徵異常**：如果您想設定[特徵監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt)來擷取特徵統計資料並偵測特徵漂移，就必須註冊特徵。

## 何時不應使用特徵群組與特徵

如果您想從特徵資料來源[供應 embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt)，就不要透過建立特徵群組與特徵來註冊資料來源。在這種情境下，您必須直接將 BigQuery 資料表或檢視表與特徵檢視建立關聯，以設定線上供應。

如需瞭解如何在不註冊特徵資料來源的情況下設定線上供應，請參閱
[從 BigQuery 來源建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#create_from_bq)。

## 控制存取權

您可以從下列層級控制特徵群組的存取權：

- **控制對 `FeatureGroup` 資源的存取權**：如要控制特定個人、Google 群組、網域或服務帳戶對特徵群組的存取權，請[為特徵群組設定 IAM 政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/control-access.md.txt#set_iam_fg)。

- **控制對 BigQuery 資料來源的存取權**：根據預設，特徵群組會使用為專案設定的預設服務帳戶。Vertex AI Feature Store 會將
  [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer)
  Identity and Access Management（IAM）角色指派給這個服務帳戶。這讓專案中任何有權建立特徵群組的使用者，都能存取 BigQuery 中的特徵資料來源。如要限制對 BigQuery 資料來源的存取權，或將存取權授予其他使用者，您可以將特徵群組設定為使用其專屬的專用服務帳戶。Vertex AI Feature Store 會為每個設定為使用專用服務帳戶的特徵群組，產生專屬的服務帳戶電子郵件地址。

  > [!NOTE]
  > **注意：** 您可以透過下列其中一種方式，查看特徵群組的專用服務帳戶電子郵件地址：
  > - 使用 [`featureGroups.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups/list.md.txt) 方法[擷取所有特徵群組的清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-featuregroups)。
  > - 使用 [`featureGroups.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups/get.md.txt) 方法擷取特徵群組的詳細資料。

## 開始之前

在建立特徵群組之前，請先完成下列必要條件：

- 確認您的專案中已至少建立一個線上商店執行個體，即使您打算建立新的線上商店執行個體也一樣。如果您使用的是新專案，請先[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)，再建立特徵群組。

- 將 BigQuery 資料表或檢視表中的特徵資料格式化，使其符合[資料來源準備指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt#guidelines)。

- 確認您的 BigQuery 資料來源至少包含一個值為 `string` 或 `int` 的實體 ID 資料欄。

-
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

## 建立特徵群組以註冊特徵資料來源

使用下列範例，建立特徵群組並關聯特徵資料來源，例如 BigQuery 資料表或檢視表。

### Console

重要事項：您無法從 Google Cloud 主控台建立使用專用服務帳戶的特徵群組。如要建立使用專用服務帳戶的特徵群組，請使用 REST API 或 Agent Platform SDK for Python。

請按照下列指示，使用 Google Cloud 主控台建立特徵群組：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 在 **Feature groups** 區段中，按一下 **Create**，在 **Create Feature Group** 頁面開啟 **Basic info** 窗格。

3. 指定 **Feature group name**。

4. 選用：如要加入標籤，請按一下 **Add label**，並指定標籤名稱與值。您可以為特徵群組加入多個標籤。

5. 在 **BigQuery path** 欄位中，按一下 **Browse**，選取要與特徵群組建立關聯的 BigQuery 來源資料表或檢視表。

6. 在 **Entity ID column** 清單中，選取 BigQuery 來源資料表或檢視表中的實體 ID 資料欄。

   請注意，如果 BigQuery 來源資料表或檢視表有一個名為 `entity_id` 的資料欄，這個步驟就是選用的。在這種情況下，如果您未選取實體 ID 資料欄，特徵群組會使用 `entity_id` 資料欄作為預設實體 ID 資料欄。
7. 按一下 **Continue**。

8. 在 **Register** 窗格中，按一下下列其中一個選項，表明您是否要將特徵加入新的特徵群組：

   - **Include all columns from the BigQuery table**---為 BigQuery 來源資料表或檢視表中的所有資料欄，在特徵群組中建立特徵。

   - **Manually enter your features** ---根據 BigQuery 來源中的特定資料欄建立特徵。為每個特徵輸入 **Feature name**，並按一下清單中對應的 BigQuery 來源資料欄名稱。

     如要加入更多特徵，請按一下 **Add another feature**。
   - **Create an empty feature group**---建立特徵群組，但不將特徵加入其中。

9. 按一下 **Create**。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

注意：這個範例會以預設服務帳戶設定建立特徵群組。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store
    from typing import List


    def create_feature_group_sample(
        project: str,
        location: str,
        feature_group_id: str,
        bq_table_uri: str,
        entity_id_columns: List[str],
    ):
        aiplatform.init(project=project, location=location)
        fg = feature_store.FeatureGroup.create(
            name=feature_group_id,
            source=feature_store.utils.FeatureGroupBigQuerySource(
                uri=bq_table_uri, entity_id_columns=entity_id_columns
            ),
        )
        return fg

- `project`：您的專案 ID。
- `location`：您要建立特徵群組的區域，例如 `us-central1`。
- `feature_group_id`：您要建立的新特徵群組名稱。
- `bq_table_uri`：您要為特徵群組註冊的 BigQuery 來源資料表或檢視表 URI。
- `entity_id_columns`：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`。
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`。

### REST


如要建立 [`FeatureGroup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.md.txt#resource:-featuregroup)
資源，請使用
[featureGroups.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立特徵群組的區域，例如 `us-central1`。
- <var translate="no">SERVICE_AGENT_TYPE</var>：選用。特徵群組的服務帳戶設定。如要為特徵群組使用專用服務帳戶，請輸入 `SERVICE_AGENT_TYPE_FEATURE_GROUP`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">ENTITY_ID_COLUMNS</var>：包含實體 ID 的資料欄名稱。您可以指定一個資料欄或多個資料欄。
  - 如要只指定一個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `"entity_id_column_name"`。
  - 如要指定多個實體 ID 資料欄，請以下列格式指定資料欄名稱：  
    `["entity_id_column_1_name", "entity_id_column_2_name", ...]`。
- <var translate="no">FEATUREGROUP_NAME</var>：您要建立的新特徵群組名稱。
- <var translate="no">BIGQUERY_SOURCE_URI</var>：您要為特徵群組註冊的 BigQuery 來源資料表或檢視表 URI。
- <var translate="no">TIMESTAMP_COLUMN</var>：選用。指定 BigQuery 來源資料表或檢視表中包含特徵時間戳記的資料欄名稱。  
  只有在資料格式化為時間序列，且包含特徵時間戳記的資料欄名稱不是 `feature_timestamp` 時，才需要指定時間戳記資料欄名稱。  

  > [!CAUTION]
  > **警告**：如果您將 `static_data_source` 參數設為 `true`，請勿加入 `time_series` 參數。

- <var translate="no">STATIC_DATA_SOURCE</var>：選用。如果資料未格式化為時間序列，請輸入 `true`。預設設定為 `false`。  

  > [!CAUTION]
  > **警告**：如果您使用 `time_series` 參數，請勿加入 `static_data_source` 參數。

- <var translate="no">DENSE</var>：選用。表明 Vertex AI Feature Store 在從與特徵群組建立關聯的特徵檢視供應資料時，如何處理 null 值：
  - `false`---這是預設設定。Vertex AI Feature Store 只供應最新的非 null 特徵值。如果某個特徵的最新值為 null，Vertex AI Feature Store 會供應最近的非 null 歷史值。不過，如果該特徵目前與歷史值全都是 null，Vertex AI Feature Store 就會以 null 作為特徵值供應。
  - `true`---對於使用排程資料同步的特徵檢視，Vertex AI Feature Store 只供應最新特徵值，包括 null 值。對於使用持續資料同步的特徵檢視，Vertex AI Feature Store 只供應最新的非 null 特徵值。不過，如果該特徵目前與歷史值全都是 null，Vertex AI Feature Store 就會以 null 作為特徵值供應。如需瞭解資料同步類型，以及如何在特徵檢視中設定資料同步類型，請參閱[同步特徵檢視中的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_featuredata)。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATUREGROUP_NAME
```


請求 JSON 主體：

```
{
  "service_agent_type": "SERVICE_AGENT_TYPE",
  "big_query": {
    "entity_id_columns": "ENTITY_ID_COLUMNS",
    "big_query_source": {
      "input_uri": "BIGQUERY_SOURCE_URI",
    }
    "time_series": {
      "timestamp_column": ""TIMESTAMP_COLUMN"",
    },
    "static_data_source": STATIC_DATA_SOURCE,
    "dense": DENSE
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATUREGROUP_NAME"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATUREGROUP_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateFeatureGroupOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T03:00:13.060636Z",
      "updateTime": "2023-09-18T03:00:13.060636Z"
    }
  }
}
```

<br />

## 後續步驟

- 瞭解如何[建立特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。

- 瞭解如何[更新特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-featuregroup.md.txt)。

- 瞭解如何[刪除特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/delete-featuregroup.md.txt)。
