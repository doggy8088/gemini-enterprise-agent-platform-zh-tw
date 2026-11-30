---
title: "RAG API v1"
original_title: "RAG API v1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1"
lastmod: "2026-11-20T00:25:09+00:00"
---

RAG Engine 是 Gemini Enterprise Agent Platform 平台的元件，可促進檢索增強生成（RAG）。RAG Engine 可讓大型語言模型（LLM）存取並納入來自外部知識來源（例如文件和資料庫）的資料。透過使用 RAG，LLM 可以產生更準確且資訊更豐富的 LLM 回應。

## 參數清單

本節列出下列項目：

| 參數 | 範例 |
|---|---|
| 請參閱 [語料庫管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#corpus-management-params-api). | 請參閱 [語料庫管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#corpus-management-examples-api). |
| 請參閱 [檔案管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#file-management-params-api). | 請參閱 [檔案管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#file-management-examples-api). |
| 請參閱 [專案管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#project-management-params-api). | 請參閱 [專案管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#project-management-examples-api). |

### 語料庫管理參數

如需 RAG 語料庫的相關資訊，請參閱 [語料庫管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt#corpus-management).

#### 建立 RAG 語料庫

此表列出用來建立 RAG 語料庫的參數。

##### 請求主體

| 參數 ||
|---|---|
| `display_name` | 必填： `string` RAG 語料庫的顯示名稱。 |
| `description` | 選填： `string` RAG 語料庫的說明。 |
| `encryption_spec` | 選填：不可變更： `string` CMEK 金鑰名稱用於加密與 RAG 語料庫相關的靜態資料。此金鑰名稱僅適用於 `RagManaged` 向量資料庫的選項。建立語料庫時，可以設定此欄位，且無法更新或刪除。格式： `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{key_name}` |
| `vector_db_config` | 選填：不可變更： `vectorDbConfig` 向量資料庫的設定。 |
| `vertex_ai_search_config.serving_config` | 選填： `string` Agent Search 的設定。格式： `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` 或 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}` |

##### `vectorDbConfig`

| 參數 ||
|---|---|
| `rag_managed_db` | `oneof` `vector_db`: `vectorDbConfig.RagManagedDb` 若未指定向量資料庫， `rag_managed_db` 是預設向量資料庫。 |
| `pinecone` | `oneof` `vector_db`: `vectorDbConfig.Pinecone` 指定您的 Pinecone 執行個體。 |
| `pinecone.index_name` | `string` 這是用來建立搭配 RAG 語料庫使用之 Pinecone 索引的名稱。此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `vertex_vector_search` | `oneof` `vector_db`: `vectorDbConfig.VertexVectorSearch` 指定您在 Gemini Enterprise Agent Platform 上的 Vector Search 執行個體。 |
| `vertex_vector_search.index` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` 此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `vertex_vector_search.index_endpoint` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引端點資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` 此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `api_auth.api_key_config.api_key_secret_version` | `string` 這是儲存在 Secret Manager 中、包含您 Pinecone API 金鑰的密鑰完整資源名稱。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` 您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `rag_embedding_model_config.vertex_prediction_endpoint.endpoint` | 選填：不可變更： `string` 要用於 RAG 語料庫的嵌入模型。此值設定後即無法變更。若您留空，我們會使用 [text-embedding-005](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt) 作為嵌入模型。 |

#### 更新 RAG 語料庫

此表列出用來更新 RAG 語料庫的參數。

##### 請求主體

| 參數 ||
|---|---|
| `display_name` | 選填： `string` RAG 語料庫的顯示名稱。 |
| `description` | 選填： `string` RAG 語料庫的說明。 |
| `rag_vector_db.pinecone.index_name` | `string` 這是用來建立搭配 RAG 語料庫使用之 Pinecone 索引的名稱。如果您的 `RagCorpus` 建立時使用 `Pinecone` 設定，且此欄位先前從未設定過，則您可以更新 Pinecone 執行個體的索引名稱。 |
| `rag_vector_db.vertex_vector_search.index` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` 如果您的 `RagCorpus` 是以 Vector Search 設定建立，且此欄位先前從未設定過，則您可以更新它。 |
| `rag_vector_db.vertex_vector_search.index_endpoint` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引端點資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` 如果您的 `RagCorpus` 是以 Vector Search 設定建立，且此欄位先前從未設定過，則您可以更新它。 |
| `rag_vector_db.api_auth.api_key_config.api_key_secret_version` | `string` 儲存在 Secret Manager 中、包含您 Pinecone API 金鑰的密鑰完整資源名稱。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |

#### 列出 RAG 語料庫

此表列出用來列出 RAG 語料庫的參數。

| 參數 ||
|---|---|
| `page_size` | 選填： `int` 標準清單分頁大小。 |
| `page_token` | 選填： `string` 標準清單頁面 token。通常取得自 `[ListRagCorporaResponse.next_page_token][]` ，該值來自前一次 `[VertexRagDataService.ListRagCorpora][]` 呼叫。 |

#### 取得 RAG 語料庫

此表列出用來取得 RAG 語料庫的參數。

| 參數 ||
|---|---|
| `name` | `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |

#### 刪除 RAG 語料庫

此表列出用來刪除 RAG 語料庫的參數。

| 參數 ||
|---|---|
| `name` | `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |

### 檔案管理參數

如需 RAG 檔案的相關資訊，請參閱 [檔案管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt#file-management).

#### 上傳 RAG 檔案

此表列出用來上傳 RAG 檔案的參數。

##### 請求主體

| 參數 ||
|---|---|
| `parent` | `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |
| `rag_file` | 必填： `RagFile` 要上傳的檔案。 |
| `upload_rag_file_config` | 必填： `UploadRagFileConfig` 以下項目的設定 `RagFile` 要上傳至 `RagCorpus`. |

| `RagFile` ||
|---|---|
| `display_name` | 必填： `string` RAG 檔案的顯示名稱。 |
| `description` | 選填： `string` RAG 檔案的說明。 |

| `UploadRagFileConfig` ||
|---|---|
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_size` | `int32` 每個區塊的 token 數。 |
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_overlap` | `int32` 區塊之間的重疊。 |

#### 匯入 RAG 檔案

此表列出用來匯入 RAG 檔案的參數。

| 參數 ||
|---|---|
| `parent` | 必填： `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |
| `gcs_source` | `oneof` `import_source`: `GcsSource` Cloud Storage 位置。支援匯入個別檔案以及整個 Cloud Storage 目錄。 |
| `gcs_source.uris` | `string` 清單：包含上傳檔案的 Cloud Storage URI。|
| `google_drive_source` | `oneof` `import_source`: `GoogleDriveSource` Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。 |
| `slack_source` | `oneof` `import_source`: `SlackSource` 檔案上傳所在的 Slack 頻道。 |
| `jira_source` | `oneof` `import_source`: `JiraSource` 檔案上傳所在的 Jira 查詢。 |
| `share_point_sources` | `oneof` `import_source`: `SharePointSources` 檔案上傳所在的 SharePoint 來源。 |
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_size` | `int32` 每個區塊的 token 數。 |
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_overlap` | `int32` 區塊之間的重疊。 |
| `rag_file_parsing_config` | 選填： `RagFileParsingConfig` 指定以下項目的剖析設定 `RagFiles`。若未設定此欄位，RAG 會使用預設剖析器。 |
| `max_embedding_requests_per_min` | 選填： `int32` 此作業每分鐘允許對語料庫上指定的嵌入模型發出的查詢數上限。此值僅適用於此作業，不會與其他匯入作業共用。請參閱專案中的配額頁面以設定適當的值。若未指定，則使用預設值 1,000 QPM。 |

| `GoogleDriveSource` ||
|---|---|
| `resource_ids.resource_id` | 必填： `string` Google Drive 資源的 ID。 |
| `resource_ids.resource_type` | 必填： `string` Google Drive 資源的類型。 |

| `SlackSource` ||
|---|---|
| `channels.channels` | 重複： `SlackSource.SlackChannels.SlackChannel` Slack 頻道資訊，包含要匯入的 ID 和時間範圍。 |
| `channels.channels.channel_id` | 必填： `string` Slack 頻道 ID。 |
| `channels.channels.start_time` | 選填： `google.protobuf.Timestamp` 要匯入訊息的起始時間戳記。 |
| `channels.channels.end_time` | 選填： `google.protobuf.Timestamp` 要匯入訊息的結束時間戳記。 |
| `channels.api_key_config.api_key_secret_version` | 必填： `string` 儲存在 Secret Manager 中的密鑰完整資源名稱，其中包含可存取 Slack 頻道 ID 的 Slack 頻道存取 token。請參閱： https://api.slack.com/tutorials/tracks/getting-a-token. 格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |

| `JiraSource` ||
|---|---|
| `jira_queries.projects` | 重複： `string` 要完整匯入的 Jira 專案清單。 |
| `jira_queries.custom_queries` | 重複： `string` 要匯入的自訂 Jira 查詢清單。如需 JQL（Jira Query Language）的相關資訊，請參閱 [Jira 支援](https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/) |
| `jira_queries.email` | 必填： `string` Jira 電子郵件地址。 |
| `jira_queries.server_uri` | 必填： `string` Jira 伺服器 URI。 |
| `jira_queries.api_key_config.api_key_secret_version` | 必填： `string` 儲存在 Secret Manager 中的密鑰完整資源名稱，其中包含可存取 Slack 頻道 ID 的 Jira API 金鑰。請參閱： https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/ 格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |

| `SharePointSources` ||
|---|---|
| `share_point_sources.sharepoint_folder_path` | `oneof` ，其所屬的 `folder_source`: `string` 要從中下載的 SharePoint 資料夾路徑。 |
| `share_point_sources.sharepoint_folder_id` | `oneof` ，其所屬的 `folder_source`: `string` 要從中下載的 SharePoint 資料夾 ID。 |
| `share_point_sources.drive_name` | `oneof` ，其所屬的 `drive_source`: `string` 要從中下載的 Drive 名稱。 |
| `share_point_sources.drive_id` | `oneof` ，其所屬的 `drive_source`: `string` 要從中下載的磁碟機 ID。 |
| `share_point_sources.client_id` | `string` 在 Microsoft Azure Portal 註冊之應用程式的 Application ID。該應用程式也必須設定 MS Graph 權限「Files.ReadAll」、「Sites.ReadAll」和 BrowserSiteLists.Read.All。 |
| `share_point_sources.client_secret.api_key_secret_version` | 必填： `string` 儲存在 Secret Manager 中的密鑰完整資源名稱，其中包含在 Azure 註冊之應用程式的應用程式密鑰。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |
| `share_point_sources.tenant_id` | `string` Azure Active Directory 執行個體的唯一識別碼。 |
| `share_point_sources.sharepoint_site_name` | `string` 要從中下載的 SharePoint 網站名稱。這可以是網站名稱或網站 ID。 |

| `RagFileParsingConfig` ||
|---|---|
| `layout_parser` | `oneof` `parser`: `RagFileParsingConfig.LayoutParser` 要用於 `RagFile`的版面解析器。 |
| `layout_parser.processor_name` | `string` Document AI 處理器或處理器版本的完整資源名稱。格式： `projects/{project_id}/locations/{location}/processors/{processor_id}` `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |
| `layout_parser.max_parsing_requests_per_min` | `string` 此作業每分鐘允許對 Document AI 處理器發出的請求數上限。請參閱 [Document AI 配額](https://docs.cloud.google.com/document-ai/quotas.md.txt) 以及您專案的配額頁面，以在此設定適當的值。如果未指定，會使用預設值 120 QPM。 |
| `llm_parser` | `oneof` `parser`: `RagFileParsingConfig.LlmParser` 要用於 `RagFile`的 LLM 解析器。 |
| `llm_parser.model_name` | `string` LLM 模型的資源名稱。格式： `{publisher}/models/{model}` |
| `llm_parser.max_parsing_requests_per_min` | `string` 此作業每分鐘允許對 LLM 模型發出的請求數上限。若要為您的專案設定適當的值，請參閱 [模型配額章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#quota_system_by_model) 以及專案的 Quota 頁面，以在此設定適當的值。若未指定，預設值為 5000 QPM。 |

#### 取得 RAG 檔案

此表列出用來取得 RAG 檔案的參數。

| 參數 ||
|---|---|
| `name` | `string`  `RagFile` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_file_id}` |

#### 刪除 RAG 檔案

此表列出用來刪除 RAG 檔案的參數。

| 參數 ||
|---|---|
| `name` | `string`  `RagFile` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_file_id}` |

### 擷取與預測參數

本節列出擷取與預測參數。

#### 擷取參數

下表列出 `retrieveContexts` API 的參數。

| 參數 ||
|---|---|
| `parent` | 必填： `string` 要擷取的 Location 資源名稱 `RagContexts`。使用者必須具備在專案中進行呼叫的權限。格式： `projects/{project}/locations/{location}` |
| `vertex_rag_store` | `VertexRagStore` RagStore 的資料來源。 |
| `query` | 必填： `RagQuery` 單一 RAG 擷取查詢。 |

##### `VertexRagStore`

| `VertexRagStore` ||
|---|---|
| `rag_resources` | 清單： `RagResource` RAG 來源的表示法。可用於僅指定語料庫，或 `RagFile`s. 僅支援一個語料庫或來自同一個語料庫的多個檔案。 |
| `rag_resources.rag_corpus` | 選填： `string` `RagCorpora` 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `rag_resources.rag_file_ids` | 清單： `string` 一組 `RagFile` 資源。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |

| `RagQuery` ||
|---|---|
| `text` | `string` 以文字格式表示、用於取得相關上下文的查詢。 |
| `rag_retrieval_config` | 選填： `RagRetrievalConfig` 查詢的檢索設定。 |

| `RagRetrievalConfig` ||
|---|---|
| `top_k` | 選填： `int32` 要擷取的上下文數量。 |
| `filter.vector_distance_threshold` | `oneof vector_db_threshold`: `double` 只傳回向量距離小於閾值的上下文。 |
| `filter.vector_similarity_threshold` | `oneof vector_db_threshold`: `double` 只傳回向量相似度高於閾值的上下文。 |
| `ranking.rank_service.model_name` | 選填： `string` 排名服務的模型名稱。範例： `semantic-ranker-512@latest` |
| `ranking.llm_ranker.model_name` | 選填： `string` 用於排名的模型名稱。範例： `gemini-3.5-flash` |

#### 預測參數

此表列出預測參數。

| `GenerateContentRequest` ||
|---|---|
| `tools.retrieval.vertex_rag_store` | `VertexRagStore` 設定為使用由 Agent Platform RAG 存放區提供的資料來源。 |

請參閱 [VertexRagStore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#ragStore) 以取得詳細資料。

### 專案管理參數

此表列出專案層級參數。

##### `RagEngineConfig`

| **參數** |   |
|---|---|
| `RagManagedDbConfig.scaled` | 此層級提供生產規模的效能以及自動調度功能。 |
| `RagManagedDbConfig.basic` | 此層級提供符合成本效益且低運算的層級。 |
| `RagManagedDbConfig.unprovisioned` | 此層級會刪除 `RagManagedDb` 及其底層的 Spanner 執行個體。 |

## 語料庫管理範例

本節提供如何使用 API 管理 RAG 語料庫的範例。

### 建立 RAG 語料庫範例

這些程式碼範例示範如何建立 RAG 語料庫。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">CORPUS_DISPLAY_NAME</var>**: RAG 語料庫的顯示名稱。
- **<var translate="no">CORPUS_DESCRIPTION</var>**: RAG 語料庫的說明。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora
```

請求 JSON 主體：

```json
{
  "display_name" : "CORPUS_DISPLAY_NAME",
  "description": "CORPUS_DESCRIPTION",
}
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
  $cred = gcloud auth print-access-token
  $headers = @{ "Authorization" = "Bearer $cred" }

  Invoke-WebRequest `
      -Method POST `
      -Headers $headers `
      -ContentType: "application/json; charset=utf-8" `
      -InFile request.json `
      -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx)。

以下範例示範如何使用 REST API 建立 RAG 語料庫。

```bash
  // CreateRagCorpus
  // Input: LOCATION, PROJECT_ID, CORPUS_DISPLAY_NAME
  // Output: CreateRagCorpusOperationMetadata
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora \
  -d '{
        "display_name" : "CORPUS_DISPLAY_NAME"
    }'
```

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform
    from agentplatform import types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # display_name = "test_corpus"
    # description = "Corpus Description"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    # Configure project-level config
    backend_config = types.RagVectorDbConfig(
        rag_embedding_model_config=types.RagEmbeddingModelConfig(
            vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
                endpoint="publishers/google/models/text-embedding-005"
            )
        )
    )

    # Create a corpus
    corpus = client.rag.create_corpus(
        rag_corpus=types.RagCorpus(
            display_name=display_name,
            description=description,
            rag_vector_db_config=backend_config,
        )
    )
    print(corpus)
    # Example response:
    # RagCorpus(name='projects/1234567890/locations/us-central1/ragCorpora/1234567890',
    # display_name='test_corpus', description='Corpus Description', embedding_model_config=...
    # ...

<br />

### 更新 RAG 語料庫範例

您可以使用新的顯示名稱、說明和向量資料庫設定來更新 RAG 語料庫。不過，您無法變更下列 [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api-v1.md.txt#update-a-rag-corpus-params-api) 在您的 RAG 語料庫中：

- 向量資料庫類型。例如，您無法將向量資料庫從 Weaviate 變更為 Gemini Enterprise Agent Platform 上的 Feature Store。
- 如果您使用受管理資料庫選項，就無法更新向量資料庫設定。

這些範例示範如何更新 RAG 語料庫。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">CORPUS_ID</var>**：您的 RAG 語料庫 ID。
- **<var translate="no">CORPUS_DISPLAY_NAME</var>**: RAG 語料庫的顯示名稱。
- **<var translate="no">CORPUS_DESCRIPTION</var>**: RAG 語料庫的說明。
- **<var translate="no">INDEX_NAME</var>** ：Vector Search Index 的資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}`.
- **<var translate="no">INDEX_ENDPOINT_NAME</var>** ：Vector Search 索引端點的資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}`.

HTTP 方法與網址：

```bash
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID
```

請求 JSON 主體：

```json
{
  "display_name" : "CORPUS_DISPLAY_NAME",
  "description": "CORPUS_DESCRIPTION",
  "vector_db_config": {
    "vertex_vector_search": {
        "index": "INDEX_NAME",
        "index_endpoint": "INDEX_ENDPOINT_NAME",
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```powershell
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx)。

### 列出 RAG 語料庫範例

這些程式碼範例示範如何列出所有 RAG 語料庫。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">PAGE_SIZE</var>** ：標準清單分頁大小。您可以調整每頁要傳回的 RAG 語料庫數量，方法是更新 `page_size` 參數。
- **<var translate="no">PAGE_TOKEN</var>** : 標準清單頁面 token。通常使用 `ListRagCorporaResponse.next_page_token` ，該值來自前一次 `VertexRagDataService.ListRagCorpora` 呼叫。

HTTP 方法與網址：

```bash
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```

您應會收到成功的狀態碼（`2xx`）以及指定之下的 RAG 語料庫清單 `PROJECT_ID`.

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    corpora = client.rag.list_corpora()
    print(corpora)
    # Example response:
    # ListRagCorporaPager<rag_corpora {
    #   name: "projects/[PROJECT_ID]/locations/us-central1/ragCorpora/2305843009213693952"
    #   display_name: "test_corpus"
    #   create_time {
    # ...

<br />

### 取得 RAG 語料庫範例

這些程式碼範例示範如何取得 RAG 語料庫。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫資源的 ID。

HTTP 方法與網址：

```bash
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID" | Select-Object -Expand Content
```

成功的回應會傳回 `RagCorpus` 資源。

`get` 和 `list` 命令用於範例中，以示範如何 `RagCorpus` 使用 `rag_embedding_model_config` 欄位，該欄位位於 `vector_db_config`，其指向您所選的嵌入模型。

````bash
    PROJECT_ID: Your project ID.
    LOCATION: The region to process the request.
    RAG_CORPUS_ID: The corpus ID of your RAG corpus.
  ```

```sh
  // GetRagCorpus
  // Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID
  // Output: RagCorpus
  curl -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID

  // ListRagCorpora
  curl -sS -X GET \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/
  ```
````

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    corpus = client.rag.get_corpus(name=corpus_name)
    print(corpus)
    # Example response:
    # RagCorpus(name='projects/[PROJECT_ID]/locations/us-east5/ragCorpora/1234567890',
    # display_name='test_corpus', description='Corpus Description',
    # ...

<br />

### 刪除 RAG 語料庫範例

這些程式碼範例示範如何刪除 RAG 語料庫。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>** ： `RagCorpus` 資源的 ID。

HTTP 方法與網址：

```bash
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X DELETE \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID" | Select-Object -Expand Content
```

成功的回應會傳回 `DeleteOperationMetadata`.

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    client.rag.delete_corpus(name=corpus_name)
    print(f"Corpus {corpus_name} deleted.")
    # Example response:
    # Successfully deleted the RagCorpus.
    # Corpus projects/[PROJECT_ID]/locations/us-east5/ragCorpora/123456789012345 deleted.

<br />

## 檔案管理範例

本節提供如何使用 API 管理 RAG 檔案的範例。

### 上傳 RAG 檔案範例

這些程式碼範例示範如何上傳 RAG 檔案。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：您的 RAG 語料庫 ID。
- **<var translate="no">LOCAL_FILE_PATH</var>**：要上傳之檔案的本機路徑。
- **<var translate="no">DISPLAY_NAME</var>**：RAG 檔案的顯示名稱。
- **<var translate="no">DESCRIPTION</var>**：RAG 檔案的說明。

若要傳送請求，請使用下列指令：

```bash
curl -X POST \
-H "X-Goog-Upload-Protocol: multipart" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-F metadata="{'rag_file': {'display_name':' DISPLAY_NAME', 'description':'DESCRIPTION'}}" \
-F file=@LOCAL_FILE_PATH \
"https://LOCATION-aiplatform.googleapis.com/upload/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:upload"
```

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"
    # path = "path/to/local/file.txt"
    # display_name = "file_display_name"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    rag_file = client.rag.upload_file(
        corpus_name=corpus_name,
        path=path,
        display_name=display_name,
    )
    print(rag_file)
    # RagFile(name='projects/[PROJECT_ID]/locations/us-east5/ragCorpora/1234567890/ragFiles/09876543',
    #  display_name='file_display_name')

<br />

### 匯入 RAG 檔案範例

檔案和資料夾可以從 Drive 或 Cloud Storage 匯入。您可以使用 `response.metadata` 在 SDK 的 `response` 物件。

`response.skipped_rag_files_count` 是指匯入期間略過的檔案數。符合下列條件時，檔案會遭到略過：

1. 檔案已匯入。
2. 檔案未變更。
3. 檔案的分塊設定並未變更。

### Python

```python
from vertexai import rag
import vertexai

# TODO(developer): Update and un-comment below lines
# PROJECT_ID = "your-project-id"
# corpus_name = "projects/{PROJECT_ID}/locations/us-central1/ragCorpora/{rag_corpus_id}"
# paths = ["https://drive.google.com/file/123", "gs://my_bucket/my_files_dir"]  # Supports Cloud Storage and Google Drive Links

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location="us-central1")

response = rag.import_files(
    corpus_name=corpus_name,
    paths=paths,
    transformation_config=rag.TransformationConfig(
        rag.ChunkingConfig(chunk_size=1024, chunk_overlap=256)
    ),
    import_result_sink="gs://sample-existing-folder/sample_import_result_unique.ndjson",  # Optional: This must be an existing Cloud Storage bucket folder, and the filename must be unique (non-existent).
    llm_parser=rag.LlmParserConfig(
      model_name="gemini-2.5-pro-preview-05-06",
      max_parsing_requests_per_min=100,
    ),  # Optional
    max_embedding_requests_per_min=900,  # Optional
)
print(f"Imported {response.imported_rag_files_count} files.")
```

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：您的 RAG 語料庫 ID。
- **<var translate="no">FOLDER_RESOURCE_ID</var>**: 您 Drive 資料夾的資源 ID。
- **<var translate="no">GCS_URIS</var>** : Cloud Storage 位置清單。範例： `gs://my-bucket1`.
- **<var translate="no">CHUNK_SIZE</var>**: 每個區塊應有的 token 數量。
- **<var translate="no">CHUNK_OVERLAP</var>**: 區塊之間重疊的 token 數量。
- **<var translate="no">EMBEDDING_MODEL_QPM_RATE</var>**: 用來限制 RAG 存取您嵌入模型的 QPM 速率。範例：1,000。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```

請求 JSON 主體：

```json
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": "GCS_URIS"
    },
    "rag_file_chunking_config": {
      "chunk_size": "CHUNK_SIZE",
      "chunk_overlap": "CHUNK_OVERLAP"
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```

成功的回應會傳回 `ImportRagFilesOperationMetadata` 資源。

以下範例示範如何從 Cloud Storage 匯入檔案。請使用 `max_embedding_requests_per_min` 控制欄位，以限制 RAG Engine 在呼叫嵌入模型期間的速率，於 `ImportRagFiles` 索引程序。此欄位的預設值為 `1000` 每分鐘呼叫次數。

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：您的 RAG 語料庫 ID。
- **<var translate="no">GCS_URIS</var>** : Cloud Storage 位置清單。範例： `gs://my-bucket1`.
- **<var translate="no">CHUNK_SIZE</var>**: 每個區塊應有的 token 數量。
- **<var translate="no">CHUNK_OVERLAP</var>**: 區塊之間重疊的 token 數量。
- **<var translate="no">EMBEDDING_MODEL_QPM_RATE</var>**：用來限制 RAG 存取您嵌入模型的 QPM 速率。範例：1,000。

```bash
// ImportRagFiles
// Import a single Cloud Storage file or all files in a Cloud Storage bucket.
// Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": "GCS_URIS"
    },
    "rag_file_chunking_config": {
      "chunk_size": CHUNK_SIZE,
      "chunk_overlap": CHUNK_OVERLAP
    },
    "max_embedding_requests_per_min": EMBEDDING_MODEL_QPM_RATE
  }
}'
```

以下範例示範如何從 Drive 匯入檔案。請使用 `max_embedding_requests_per_min` 控制欄位，以限制 RAG Engine 在呼叫嵌入模型期間的速率，於 `ImportRagFiles` 索引程序。此欄位的預設值為 `1000` 每分鐘呼叫次數。

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：您的 RAG 語料庫 ID。
- **<var translate="no">FOLDER_RESOURCE_ID</var>**: 您 Drive 資料夾的資源 ID。
- **<var translate="no">CHUNK_SIZE</var>**: 每個區塊應有的 token 數量。
- **<var translate="no">CHUNK_OVERLAP</var>**: 區塊之間重疊的 token 數量。
- **<var translate="no">EMBEDDING_MODEL_QPM_RATE</var>**: 用來限制 RAG 存取您嵌入模型的 QPM 速率。範例：1,000。

```bash
// ImportRagFiles
// Import all files in a Google Drive folder.
// Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, FOLDER_RESOURCE_ID
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "google_drive_source": {
      "resource_ids": {
        "resource_id": "FOLDER_RESOURCE_ID",
        "resource_type": "RESOURCE_TYPE_FOLDER"
      }
    },
    "max_embedding_requests_per_min": EMBEDDING_MODEL_QPM_RATE
  }
}'
```

### 列出 RAG 檔案範例

這些程式碼範例示範如何列出 RAG 檔案。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>** ： `RagCorpus` 資源的 ID。
- **<var translate="no">PAGE_SIZE</var>** ：標準清單分頁大小。您可以調整 `RagFiles` 每頁要傳回的數量，透過更新 page_size 參數。
- **<var translate="no">PAGE_TOKEN</var>** ：標準清單分頁 token。取得方式為使用 `ListRagFilesResponse.next_page_token` ，該值來自前一次 `VertexRagDataService.ListRagFiles` 呼叫。

HTTP 方法與網址：

```bash
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 以及一份 `RagFiles` 在指定的 `RAG_CORPUS_ID`.

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    files_response = client.rag.list_files(name=corpus_name)
    for file in files_response.rag_files:
        print(file.display_name)
        print(file.name)
    # Example response:
    # g-drive_file.txt
    # projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/222222222222
    # g_cloud_file.txt
    # projects/1234567890/locations/us-east5/ragCorpora/111111111111/ragFiles/333333333333

<br />

### 取得 RAG 檔案範例

這些程式碼範例示範如何取得 RAG 檔案。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>** ： `RagCorpus` 資源的 ID。
- **<var translate="no">RAG_FILE_ID</var>** ： `RagFile` 資源的 ID。

HTTP 方法與網址：

```bash
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```

成功的回應會傳回 `RagFile` 資源。

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    rag_file = client.rag.get_file(name=file_name)
    print(rag_file)
    # Example response:
    # RagFile(name='projects/1234567890/locations/us-east5/ragCorpora/11111111111/ragFiles/22222222222',
    # display_name='file_display_name', description='file description')

<br />

### 刪除 RAG 檔案範例

這些程式碼範例示範如何刪除 RAG 檔案。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**\>: 您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RagCorpus 資源的 ID。
- **<var translate="no">RAG_FILE_ID</var>** ：RagFile 資源的 ID。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file_id}`.

HTTP 方法與網址：

```bash
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
curl -X DELETE \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # file_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    client.rag.delete_file(name=file_name)
    print(f"File {file_name} deleted.")
    # Example response:
    # Successfully deleted the RagFile.
    # File projects/1234567890/locations/us-east5/ragCorpora/1111111111/ragFiles/2222222222 deleted.

<br />

### 擷取查詢範例

當使用者提出問題或提供提示詞時，RAG 中的檢索元件會搜尋其知識庫，以找出與查詢相關的資訊。

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    import agentplatform

    from agentplatform import types
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/[PROJECT_ID]/locations/us-east5/ragCorpora/[rag_corpus_id]"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    response = client.rag.retrieve_contexts(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=corpus_name,
                    # Optional: supply IDs from `rag.list_files()`.
                    # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                )
            ],
        ),
        query=types.RagQuery(
            text="Hello World!",
            rag_retrieval_config=genai_types.RagRetrievalConfig(
                top_k=10,
                filter=genai_types.RagRetrievalConfigFilter(
                    vector_distance_threshold=0.5
                ),
            ),
        )
    )
    print(response)
    # Example response:
    # contexts {
    #   contexts {
    #     source_uri: "gs://your-bucket-name/file.txt"
    #     text: "....
    #   ....

<br />

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">TEXT</var>**: 用來取得相關上下文的查詢文字。
- **<var translate="no">SIMILARITY_TOP_K</var>**: 要擷取的前幾筆上下文數量。
- **<var translate="no">VECTOR_DISTANCE_THRESHOLD</var>**: 只會傳回向量距離小於閾值的上下文。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ： `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`.

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts
```

請求 JSON 主體：

```json
{
  "query": {
    "text": TEXT,
    "ragRetrievalConfig": {
      "topK": SIMILARITY_TOP_K,
      "filter": {
        "vectorDistanceThreshold": VECTOR_DISTANCE_THRESHOLD
      }
    },
    "vertex_rag_store": {
      "rag_resources": {
        "rag_corpus": "RAG_CORPUS_RESOURCE"
      }
    }
  }
}
```

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 以及一份相關的 `RagFiles`.

### 生成範例

LLM 會使用擷取到的上下文產生接地回應。

### REST

使用任何請求資料之前，請先完成下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：要處理請求的區域。
- **<var translate="no">MODEL_ID</var>** : 用於內容生成的 LLM 模型。範例： `gemini-3.5-flash`.
- **<var translate="no">GENERATION_METHOD</var>** : 用於內容生成的 LLM 方法。選項： `generateContent`, `streamGenerateContent`.
- **<var translate="no">INPUT_PROMPT</var>**: 傳送給 LLM 以生成內容的文字。請嘗試使用與上傳的 rag 檔案相關的提示詞。
- **<var translate="no">RAG_CORPUS_RESOURCE</var>** ： `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`.
- **<var translate="no">SIMILARITY_TOP_K</var>**: 選填：要擷取的前幾筆上下文數量。
- **<var translate="no">VECTOR_DISTANCE_THRESHOLD</var>**: 選填：會傳回向量距離小於閾值的上下文。
- **<var translate="no">USER</var>**：您的使用者名稱。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD
```

請求 JSON 主體：

```json
{
"contents": {
  "role": "USER",
  "parts": {
    "text": "INPUT_PROMPT"
  }
},
"tools": {
  "retrieval": {
  "disable_attribution": false,
  "vertex_rag_store": {
    "rag_resources": {
      "rag_corpus": "RAG_CORPUS_RESOURCE"
    },
    "similarity_top_k": "SIMILARITY_TOP_K",
    "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
  }
  }
}
}
```

若要傳送請求，請選擇下列其中一個選項：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 Google Cloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`，或使用 Cloud Shell，其會自動將您登入 gcloud CLI。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 gcloud CLI，方法是執行 gcloud CLI `init` 或 gcloud CLI `auth login`。您可以執行 gcloud CLI `auth list`.

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD" | Select-Object -Expand Content
```

成功的回應會傳回含有引用來源的生成內容。

### Python


如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱 [安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk).

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).


    from google import genai
    from google.genai import types as genai_types

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # corpus_name = "projects/{PROJECT_ID}/locations/us-east5/ragCorpora/{rag_corpus_id}"

    rag_retrieval_tool = genai_types.Tool(
        retrieval=genai_types.Retrieval(
            vertex_rag_store=genai_types.VertexRagStore(
                rag_resources=[
                    genai_types.VertexRagStoreRagResource(
                        rag_corpus=corpus_name
                    )
                ],
                rag_retrieval_config=genai_types.RagRetrievalConfig(
                    top_k=10,
                    filter=genai_types.RagRetrievalConfigFilter(
                        vector_distance_threshold=0.5
                    ),
                ),
            ),
        )
    )

    # Create a GenAI SDK client to make a generate_content request
    genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

    response = genai_client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Why is the sky blue?",
        config=genai_types.GenerateContentConfig(
            tools=[rag_retrieval_tool]
        ),
    )
    print(response.text)
    # Example response:
    #   The sky appears blue due to a phenomenon called Rayleigh scattering.
    #   Sunlight, which contains all colors of the rainbow, is scattered
    #   by the tiny particles in the Earth's atmosphere....
    #   ...

<br />

## 專案管理範例

Tier 是專案層級設定，可在 `RagEngineConfig` 資源，並影響使用 `RagManagedDb`。如要取得級別設定，請使用 `GetRagEngineConfig`。如要更新級別設定，請使用 `UpdateRagEngineConfig`.

如需級別與級別設定的詳細資訊，請參閱 [部署模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes.md.txt).

### 取得專案設定

以下程式碼範例示範如何讀取您的 `RagEngineConfig`:

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。您的 RAG 語料庫清單已更新。
3. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格隨即顯示。您可以看到為您的 RAG Engine 選取的層級。
4. 按一下 **取消**.

### Python

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config = rag.rag_data.get_rag_engine_config(
    name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"
)

print(rag_engine_config)
```

### REST

```bash
curl -X GET \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragEngineConfig
```

### 更新專案設定

本節提供程式碼範例，示範如何將設定變更為 Scaled、Basic 或 Unprovisioned 級別。

#### 更新您的 `RagEngineConfig` 為 Scaled 層級

下列程式碼範例示範如何設定 `RagEngineConfig` 為 Scaled 層級：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。您的 RAG 語料庫清單已更新。
3. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格會出現。
4. 選取您要用來執行 RAG Engine 的級別。
5. 按一下 **儲存**.

### Python

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
name=rag_engine_config_name,
rag_managed_db_config=rag.RagManagedDbConfig(tier=rag.Scaled()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### REST

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragEngineConfig -d "{'ragManagedDbConfig': {'scaled': {}}}"
```

#### 更新您的 `RagEngineConfig` 為 Basic 層級

下列程式碼範例示範如何設定 `RagEngineConfig` 為 Basic 層級：

> [!NOTE]
> **注意：** 如果您有大量資料位於您的 `RagManagedDb` 在您的 RAG 語料庫中，若運算與儲存容量不足，降級至 Basic 層級可能會失敗。

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。您的 RAG 語料庫清單已更新。
3. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格會出現。
4. 選取您要用來執行 RAG Engine 的級別。
5. 按一下 **儲存**.

### Python

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
name=rag_engine_config_name,
rag_managed_db_config=rag.RagManagedDbConfig(tier=rag.Basic()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### REST

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragEngineConfig -d "{'ragManagedDbConfig': {'basic': {}}}"
```

#### 更新您的 `RagEngineConfig` 為 Unprovisioned 層級

下列程式碼範例示範如何設定 `RagEngineConfig` 為 Unprovisioned 層級：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。您的 RAG 語料庫清單已更新。
3. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格會出現。
4. 按一下 **刪除 RAG Engine**。確認對話框隨即出現。
5. 確認您即將刪除 RAG Engine 中的資料，請輸入 *delete*，然後按一下 **確認**.
6. 按一下 **儲存**.

### Python

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
  name=rag_engine_config_name,
  rag_managed_db_config=rag.RagManagedDbConfig(tier=rag.Unprovisioned()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
  rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### REST

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragEngineConfig -d "{'ragManagedDbConfig': {'unprovisioned': {}}}"
```

## 後續步驟

- 如要進一步瞭解支援的生成模型，請參閱 [支援 RAG 的生成式 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models.md.txt).
- 如要進一步瞭解支援的嵌入模型，請參閱 [嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt#supported-embedding-models).
- 如要進一步瞭解開放模型，請參閱 [開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt#use-oss-embedding-models).
- 如要進一步瞭解 RAG Engine，請參閱 [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt).