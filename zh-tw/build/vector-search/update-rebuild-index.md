---
title: "更新與重建索引"
original_title: "Update and Rebuild Index"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index"
lastmod: "2026-11-20T00:25:30+00:00"
---

在搜尋查詢量龐大時，更新索引非常重要，才能確保資訊隨時保持最正確的狀態。您可以用幾種不同的方式更新 Vector Search 索引：

- [取代整個索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#replace-index)
- [部分更新批次索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#update-batch)
- [部分更新串流索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#update-streaming)
- [更新索引中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#update-metadata)

## 取代整個索引

如要取代現有批次更新或串流 `Index` 的內容，請使用 `IndexService.UpdateIndex` 方法。

- 將 `Index.metadata.contentsDeltaUri` 設為包含您要更新之向量的 Cloud Storage URI。
- 將 `Index.metadata.isCompleteOverwrite` 設為 true。設為 true 時，整個索引會被您提供的新中繼資料檔案完全覆寫。

### gcloud

1. [更新索引中繼資料檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)，設定 `contentsDeltaUri` 和 `isCompleteOverwrite=true`。
2. 使用 [`gcloud ai indexes update` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update.md.txt)。

<br />


使用下列任何指令資料之前，請先進行以下替換：

- <var translate="no">LOCAL_PATH_TO_METADATA_FILE</var>：中繼資料檔案的本機路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


Execute the

following

command:

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用任何請求資料之前，請先進行以下替換：

- <var translate="no">INPUT_DIR</var>：索引內容的 Cloud Storage 目錄路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法和 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```


請求 JSON 主體：

```
{
 "metadata": {
   "contentsDeltaUri": "INPUT_DIR",
   "isCompleteOverwrite": true
 }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI；或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

呼叫下列方法時，將 `is_complete_overwrite=True` 設為完全取代索引的內容。

    def vector_search_update_index_embeddings(
        project: str,
        location: str,
        index_name: str,
        gcs_uri: str,
        is_complete_overwrite: Optional[bool] = None,
    ) -> None:
        """Update a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            gcs_uri (str): Required. The Google Cloud Storage uri for index content
            is_complete_overwrite (bool): Optional. If true, the index content will
              be overwritten wth the contents at gcs_uri.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        index.update_embeddings(
            contents_delta_uri=gcs_uri, is_complete_overwrite=is_complete_overwrite
        )

### Console


請使用這些操作說明更新批次索引內容。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要更新的索引。**Index info** 頁面隨即開啟。
3. 選取 **Edit Index**。編輯索引窗格隨即開啟。
4. 在 Cloud Storage 欄位中，搜尋並選取儲存向量資料的 Cloud Storage 資料夾。
5. 勾選完全覆寫方塊，覆寫所有現有資料。
6. 按一下 **Update**
7. 按一下 **Done** 關閉窗格。

## 部分更新批次索引

如要更新現有批次 `Index` 的嵌入，請使用 `IndexService.UpdateIndex` 方法。

- 將 `Index.metadata.contentsDeltaUri` 設為包含您要更新之向量的 Cloud Storage URI。
- 將 `Index.metadata.isCompleteOverwrite` 設為 false。

系統只會更新、插入或刪除 `Index.metadata.contentsDeltaUri` 中指定的向量。索引中的其他現有嵌入會保持不變。

### gcloud

1. [更新索引中繼資料檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)，設定 `contentsDeltaUri`。
2. 使用 [`gcloud ai indexes update` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update.md.txt)。

<br />


使用下列任何指令資料之前，請先進行以下替換：

- <var translate="no">LOCAL_PATH_TO_METADATA_FILE</var>：中繼資料檔案的本機路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


Execute the

following

command:

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用任何請求資料之前，請先進行以下替換：

- <var translate="no">INPUT_DIR</var>：索引內容的 Cloud Storage 目錄路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法和 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```


請求 JSON 主體：

```
{
 "metadata": {
   "contentsDeltaUri": "INPUT_DIR",
   "isCompleteOverwrite": false
 }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI；或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

呼叫下列方法時，將 `is_complete_overwrite=False`。

    def vector_search_update_index_embeddings(
        project: str,
        location: str,
        index_name: str,
        gcs_uri: str,
        is_complete_overwrite: Optional[bool] = None,
    ) -> None:
        """Update a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            gcs_uri (str): Required. The Google Cloud Storage uri for index content
            is_complete_overwrite (bool): Optional. If true, the index content will
              be overwritten wth the contents at gcs_uri.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        index.update_embeddings(
            contents_delta_uri=gcs_uri, is_complete_overwrite=is_complete_overwrite
        )

### Console


請使用這些操作說明更新批次索引內容。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要更新的索引。**Index info** 頁面隨即開啟。
3. 選取 **Edit Index**。編輯索引窗格隨即開啟。
4. 在 Cloud Storage 欄位中，搜尋並選取儲存向量資料的 Cloud Storage 資料夾。
5. 確認完全覆寫方塊未勾選。
6. 按一下 **Update**
7. 按一下 **Done** 關閉窗格。

如果 `Index` 有任何相關聯的部署（請參閱 `Index.deployed_indexes` 欄位），那麼當原始 `Index` 發生某些變更時，`DeployedIndex` 會在背景自動以非同步方式更新，以反映這些變更。

如要檢查變更是否已傳播，請比較更新索引作業的完成時間與 `DeployedIndex.index_sync_time`。

> [!NOTE]
> **注意：** 對於批次索引，資料點刪除會延遲到[壓實](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#index-compaction)發生時才執行。此外，在壓實發生之前，批次索引的資料點更新會暫時增加嵌入數量。

## 部分更新串流索引

透過串流更新，您可以在幾秒內更新並查詢索引。目前，您無法對現有的批次更新索引使用串流更新，必須建立新索引。詳情請參閱[建立用於串流更新的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)。

串流更新依使用量收費，每 GB 0.45 美元。如要進一步瞭解定價，請參閱 [Agent Platform 定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。串流更新會直接套用到記憶體中已部署的索引，並在短暫延遲後反映在查詢結果中。

> [!NOTE]
> **注意：** 為串流更新建立索引後，您就無法對這個索引執行批次更新。您可以執行完全覆寫來使用這個索引，也可以建立一個為批次更新準備的新索引。詳情請參閱[建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-index)。

### 更新插入資料點

請使用這些範例瞭解如何更新插入資料點。請注意，`upsert-datapoints` 只接受陣列格式的 JSON。

### Python

### Python

    def vector_search_upsert_datapoints(
        project: str,
        location: str,
        index_name: str,
        datapoints: Sequence[aiplatform.compat.types.index_v1beta1.IndexDatapoint],
    ) -> None:
        """Upsert datapoints to the index.

        Args:
          project (str): Required. The Project ID
          location (str): Required. The region name, e.g. "us-central1"
          index_name (str): Required. The index to update. A fully-qualified index
            resource name or a index ID.  Example:
            "projects/123/locations/us-central1/indexes/my_index_id" or
            "my_index_id".
          datapoints: Sequence[IndexDatapoint]: Required. The datapoints to be
            updated. For example:
            [IndexDatapoint(datapoint_id="1", feature_vector=[1.0, 2.0, 3.0]),
            IndexDatapoint(datapoint_id="2", feature_vector=[4.0, 5.0, 6.0])]
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index with stream_update
        # enabled
        my_index = aiplatform.MatchingEngineIndex(index_name=index_name)

        # Upsert the datapoints to the index
        my_index.upsert_datapoints(datapoints=datapoints)

### Curl


輸送量配額限制與 upsert 中包含的資料量有關。如果資料點 ID 已存在於索引中，系統會更新嵌入，否則會新增嵌入。

      
      DATAPOINT_ID_1=
      DATAPOINT_ID_2=
      curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
      -d '{datapoints: [{datapoint_id: "'${DATAPOINT_ID_1}'", feature_vector: [...]},
      {datapoint_id: "'${DATAPOINT_ID_2}'", feature_vector: [...]}]}'
      
      
透過混合搜尋，資料點同時支援稀疏和密集嵌入表示法。在 upsert 操作中，省略密集嵌入會刪除密集表示法，省略稀疏嵌入則會刪除稀疏表示法。

這個範例同時更新密集嵌入和稀疏嵌入。

      
        curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111", feature_vector: [0.111, 0.111], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}}]}'
      
      
這個範例更新密集嵌入並移除稀疏嵌入。

        
          curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111", feature_vector: [0.111, 0.111]}]}'
        
      
這個範例更新稀疏嵌入並移除密集嵌入。

        
          curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints -d '{datapoints: [{datapoint_id: "111",  "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}}]}'
        
      
### Console

### Console

請使用這些操作說明，將內容更新至串流索引。

<br />

1. 在 Google Cloud 控制台中，前往 **Vector Search** 頁面。

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要更新的索引。**Index info** 頁面隨即開啟。
3. 按一下 **Edit Index**。編輯索引窗格隨即開啟。
4. 在窗格中，選取 **Upsert data point** 分頁標籤以加入內容。
5. 輸入資料點 ID。
6. 至少輸入一種類型的嵌入：
   - **Dense embedding**：輸入以逗號分隔的浮點值陣列。值的數量必須與[索引的維度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)相符。
   - **Sparse embedding**：
     1. 輸入稀疏嵌入維度，格式為以逗號分隔的整數陣列。值的數量不需要與索引的維度相符。
     2. 輸入值，格式為以逗號分隔的浮點值陣列。值的數量必須與稀疏嵌入維度的數量相符。
7. 選用：如要讓這個資料點能依 token restrict 篩選，請按一下 **Add token restrict**，然後輸入命名空間和以逗號分隔的字串作為 token。
8. 選用：如要讓這個資料點能依數字 restrict 篩選，請按一下 **Add numeric restrict**，輸入命名空間，選取數字類型，然後輸入值。
9. 選用：為協助避免出現大量相似結果，請輸入 crowding 標籤字串。
10. 按一下 **Upsert**。
11. 按一下 **Done** 關閉窗格。

輸送量配額限制與 upsert 中包含的資料量有關。如果資料點 ID 已存在於索引中，系統會更新嵌入，否則會新增嵌入。

### 更新嵌入中繼資料

您可能基於許多原因需要更新串流 restrict 或數字 restrict。例如，在處理大量、快速變動的資料時，您可能想要優先處理某些資料串流。直接更新 restrict 或數字 restrict，可讓您即時精確調整焦點，確保最重要的資料立即被處理或突顯。

您可以直接更新串流索引中的資料點 restrict 和數字 restrict，無需負擔完整更新的壓實成本。

如要執行這類僅更新中繼資料的操作，您需要在請求中加入 `update_mask` 欄位。`update_mask` 的值必須設為 `all_restricts`。資料點中設定的 restrict 和數字 restrict 值，應該是您要在更新中套用的新值。

下列範例示範如何為兩個現有資料點加入 restrict。

```json
DATAPOINT_ID_1=
DATAPOINT_ID_2=

curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
-d '{datapoints:
[{datapoint_id: "'${DATAPOINT_ID_1}'", feature_vector: [...],  restricts:[{namespace: "color", allow_list: ["red"]}]},
{datapoint_id: "'${DATAPOINT_ID_2}'", feature_vector: [...],  restricts:[{namespace: "color", allow_list: ["red"]}]}
], update_mask: "all_restricts"}'
```

### 移除資料點

您可能需要從串流索引中移除資料點。您可以使用 curl 或 Google Cloud 控制台執行這項操作。

從索引中刪除資料點的一個重要用途，是維持索引與其真實世界來源之間的一致性。以書商為例，他們使用向量嵌入來表示書籍庫存，用於搜尋和推薦。當一本書售完或下架時，從索引中刪除其對應的資料點，可確保搜尋結果和推薦保持正確且為最新狀態。

### Curl


    curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{REGION}/indexes/{INDEX_ID}:removeDatapoints -d '{datapoint_ids: ["'{DATAPOINT_ID_1}'", "'{DATAPOINT_ID_2}'"]}'

### Console

### Console

請使用這些操作說明，從串流索引中刪除資料點。

<br />

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要更新的串流索引。**Index info** 頁面隨即開啟。
3. 選取 **Edit Index**。編輯索引窗格隨即開啟。
4. 在窗格中，選取 **Remove data points** 分頁標籤。
5. 提供以逗號分隔的資料點 ID 清單，加入最多 20 個資料點
6. 按一下 **Remove**。
7. 按一下 **Done** 關閉窗格。

### Python

### Python

    def vector_search_remove_datapoints(
        project: str,
        location: str,
        index_name: str,
        datapoint_ids: Sequence[str],
    ) -> None:
        """Remove datapoints from a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            datapoint_ids (Sequence[str]): Required. The datapoint IDs to remove.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        index.remove_datapoints(datapoint_ids=datapoint_ids)

## 更新索引中繼資料

`IndexService.UpdateIndex` 也可以用來更新批次和串流索引的中繼資料欄位 `display_name`、`description` 和 `labels`。請注意，單次 `UpdateIndex` 呼叫可以更新索引嵌入*或*這些中繼資料欄位，但不能同時更新兩者。

### gcloud

1. [更新索引中繼資料檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)。
2. 使用 [`gcloud ai indexes update` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/indexes/update.md.txt)。

<br />


使用下列任何指令資料之前，請先進行以下替換：

- <var translate="no">LOCAL_PATH_TO_METADATA_FILE</var>：中繼資料檔案的本機路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


Execute the

following

command:

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 完成 Google Cloud CLI 的驗證與專案初始化；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai indexes update INDEX_ID ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用任何請求資料之前，請先進行以下替換：

- <var translate="no">INPUT_DIR</var>：索引內容的 Cloud Storage 目錄路徑。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法和 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID
```


請求 JSON 主體：

```
{
 "metadata": {
   "description": "Updated description",
   "display_name": "Updated display name"
 }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI；或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-12T23:56:14.480948Z",
     "updateTime": "2022-01-12T23:56:14.480948Z"
   }
 }
}
```

### Python

    def vector_search_update_index_metadata(
        project: str,
        location: str,
        index_name: str,
        display_name: Optional[str] = None,
        description: Optional[str] = None,
        labels: Optional[Dict[str, str]] = None,
    ) -> None:
        """Update a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            display_name (str): Optional. The display name of the Index. The name
              can be up to 128 characters long and can be consist of any UTF-8
              characters.
            description (str): Optional. The description of the Index.
            labels (Dict[str, str]): Optional. The labels with user-defined
              metadata to organize your Indexs. Label keys and values can be no
              longer than 64 characters (Unicode codepoints), can only contain
              lowercase letters, numeric characters, underscores and dashes.
              International characters are allowed. See https://goo.gl/xmQnxf for
              more information on and examples of labels. No more than 64 user
              labels can be associated with one Index (System labels are excluded).
              System reserved label keys are prefixed with
              "aiplatform.googleapis.com/" and are immutable.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        index.update_metadata(
            display_name=display_name,
            description=description,
            labels=labels,
        )

### Console


請使用這些操作說明更新索引中繼資料（控制台僅限更新 `display_name` 和 `description`）。

<br />

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要更新的索引。**Index info** 頁面隨即開啟。
3. 選取 **Edit Index**。編輯索引窗格隨即開啟。
4. 更新所需的中繼資料欄位。
5. 按一下 **Update**
6. 按一下 **Done** 關閉窗格。

## 壓實

您的索引會定期重建，以納入自上次重建以來的所有新更新。這種重建（即「壓實」）可以提升查詢效能和可靠性。串流更新和批次更新都會進行壓實。

- **串流更新**：Vector Search 使用以啟發法為基礎的指標來判斷何時觸發壓實。如果最舊的未壓實資料已有五天，系統一定會觸發壓實。除了串流更新費用外，您還需要依批次更新的相同費率，支付重建索引的費用。

- **批次更新**：當增量資料集大小 \> 基礎資料集大小的 20% 時發生。

> [!NOTE]
> **注意：** 這些壓實會自動發生，發生時您會在帳戶收件匣中收到電子郵件。如果您使用服務帳戶建立索引，將不會收到壓實通知電子郵件。

## 重建並查詢索引

您可以照常使用 grpc cli、用戶端程式庫或 Agent Platform SDK for Python 傳送比對或批次比對請求。重建查詢後，您預期可以在幾秒內看到更新。如要瞭解如何查詢索引，請參閱[查詢索引以取得最近鄰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint.md.txt)。

## 選用欄位

建立索引時，您可以使用一些選用欄位來微調查詢。

### 使用 restrict 進行 upsert

對索引進行 upsert 並加入 restrict，是一種為資料點加上標籤的方式，讓資料點在查詢時已預先標記好可供篩選。您可能會想加入 restrict 標籤，在查詢傳送之前就限制資料上顯示的結果。例如，客戶想對索引執行查詢，但希望確保在搜尋鞋類時，結果只顯示符合「red」的物品。在下列範例中，索引正在進行 upsert，並篩選納入所有紅色鞋子，但拒絕藍色鞋子。這可確保搜尋在執行之前，就先從龐大且多樣的索引中篩選出最佳的特定選項。

除了 token restrict 之外，這個範例也使用數字 restrict。在這個例子中，資料點關聯的價格為 20、長度為 0.3、寬度為 0.5。在查詢時，您可以使用這些數字 restrict，依價格、長度和寬度的值篩選結果，限制查詢結果。例如，這個資料點會出現在篩選價格 \> 25、長度 \< 1、寬度 \< 1 的查詢中。

如要進一步瞭解篩選，請參閱 [Vector Search for Indexing](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb)。

### Python

```python
# Upsert datapoints
_TEST_DATAPOINT_1 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="3",
    feature_vector=[0.00526886899, -0.0198396724],
    restricts=[
        aiplatform_v1.types.index.IndexDatapoint.Restriction(namespace="Color", allow_list=["red"])
    ],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_int=1,
        )
    ],
)
_TEST_DATAPOINT_2 =  aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="4",
    feature_vector=[0.00526886899, -0.0198396724],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_double=0.1,
        )
    ],
    crowding_tag=aiplatform_v1.types.index.IndexDatapoint.CrowdingTag(crowding_attribute="crowding"),
)
_TEST_DATAPOINT_3 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="5",
    feature_vector=[0.00526886899, -0.0198396724],
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_float=1.1,
        )
    ],
)

_TEST_DATAPOINTS = [_TEST_DATAPOINT_1, _TEST_DATAPOINT_2, _TEST_DATAPOINT_3]

my_streaming_index = my_streaming_index.upsert_datapoints(datapoints=_TEST_DATAPOINTS)

# Dynamic metadata update
_TEST_DATAPOINT_4 = aiplatform_v1.types.index.IndexDatapoint(
    datapoint_id="-2",
    numeric_restricts=[
        aiplatform_v1.types.index.IndexDatapoint.NumericRestriction(
            namespace="cost",
            value_float=1.1,
        )
    ],
)
my_streaming_index = my_streaming_index.upsert_datapoints(datapoints=[_TEST_DATAPOINT4], update_mask=["all_restricts"])
```

### curl

```json
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/us-central1/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints: [
  {
    datapoint_id: "'${DATAPOINT_ID_1}'",
    feature_vector: [...],
    restricts: { namespace: "color", allow_list: ["red"], deny_list: ["blue"]},
    numeric_restricts: [{namespace: "price", value_int: 20}, {namespace: "length", value_float: 0.3}, {namespace: "width", value_double: 0.5}]
  }
]}'
```

### 使用 crowding 進行 upsert

crowding 標籤透過提升結果多樣性來限制相似結果。Crowding 是對最近鄰搜尋產生的鄰近項清單所施加的限制，要求一組結果中傳回相同 `crowding_attribute` 值的數量不得超過某個值。舉例來說，假設您又在線上買鞋。您想在結果中看到各種顏色，但可能希望它們都是同一種款式，例如足球鞋釘鞋。您可以要求傳回相同顏色的鞋子不超過 3 雙，方法是在查詢中設定 `per_crowding_attribute_num_neighbors` = 3，前提是您在插入資料點時已將 crowding_attribute 設為鞋子的顏色。

這個欄位代表具有相同 crowding 標籤的比對結果允許數量上限。

```json
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/us-central1/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints: [
  {
    datapoint_id: "'${DATAPOINT_ID_1}'",
    feature_vector: [...],
    restricts: { namespace: "type", allow_list: ["cleats"]}
    crowding_tag: { crowding_attribute: "red-shoe"},
  }
]}'
```

## 後續步驟

- 瞭解[索引設定參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)。
- 瞭解如何[監控索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)。
