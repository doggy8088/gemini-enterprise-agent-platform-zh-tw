---
title: "RAG API"
original_title: "RAG API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api"
lastmod: "2026-11-20T00:25:09+00:00"
---

RAG Engine 是 Gemini Enterprise Agent Platform 平台的元件，可促進檢索增強生成（RAG）。RAG Engine 可讓大型語言模型（LLM）存取並納入來自外部知識來源（例如文件和資料庫）的資料。透過使用 RAG，LLM 可以產生更準確且資訊更豐富的 LLM 回應。

## 參數清單

本節列出下列項目：

| 參數 | 範例 |
|---|---|
| 請參閱 [語料庫管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#corpus-management-params-api). | 請參閱 [語料庫管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#corpus-management-examples-api). |
| 請參閱 [檔案管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#file-management-params-api). | 請參閱 [檔案管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#file-management-examples-api). |
| 請參閱 [擷取與預測參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#retrieval-and-prediction-params-api). | 請參閱 [擷取查詢範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#retrieval-query-api). |
| 請參閱 [專案管理參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#project-management-params-api). | 請參閱 [專案管理範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#project-management-params-api). |

### 語料庫管理參數

如需 RAG 語料庫的相關資訊，請參閱 [語料庫管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt#corpus-management).

#### 建立 RAG 語料庫

此表列出用來建立 RAG 語料庫的參數。

##### 請求主體

| **參數** |   |
|---|---|
| `corpus_type_config` | 選填：不可變更。 `RagCorpus.CorpusTypeConfig` 用於指定語料庫類型的設定。 |
| `display_name` | 必填： `string` RAG 語料庫的顯示名稱。 |
| `description` | 選填： `string` RAG 語料庫的說明。 |
| `encryption_spec` | 選填：不可變更： `string` CMEK 金鑰名稱用於加密與 RAG 語料庫相關的靜態資料。此金鑰名稱僅適用於 `RagManaged` 向量資料庫的選項。建立語料庫時，可以設定此欄位，且無法更新或刪除。格式： `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{key_name}` |
| `vector_db_config` | 選填：不可變更： `RagVectorDbConfig` 向量資料庫的設定。 |
| `vertex_ai_search_config.serving_config` | 選填： `string` Agent Search 的設定。格式： `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` 或 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}` |

##### `CorpusTypeConfig`

| **參數** |   |
|---|---|
| `document_corpus` | `oneof` `RagCorpus.CorpusTypeConfig.DocumentCorpus`  `corpus_type_config`的預設值，代表傳統以文件為基礎的 RAG 語料庫。 |
| `memory_corpus` | `oneof` `RagCorpus.CorpusTypeConfig.MemoryCorpus` 如果您設定此類型，RAG 語料庫就是一個 `MemoryCorpus` 可搭配 Gemini Live API 作為記憶體存放區使用。如需詳細資訊，請參閱 [使用 RAG Engine 作為記憶體存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-in-live-api.md.txt#use-rag-memory-store). |
| `memory_corpus.llm_parser` | `oneof` `RagFileParsingConfig.LlmParser` 用來剖析並儲存來自 Gemini Live API 的工作階段上下文之 LLM 剖析器。您可以建立記憶以供建立索引。 |

##### `RagVectorDbConfig`

| **參數** |   |
|---|---|
| `rag_managed_db` | `oneof` `vector_db`: `RagVectorDbConfig.RagManagedDb` 若未指定向量資料庫， `rag_managed_db` 是預設向量資料庫。 |
| `rag_managed_db.knn` | `oneof` `retrieval_strategy`: `KNN` 預設。藉由比較 RAG 語料庫中的所有資料點，找出確切的最近鄰居。如果您在建立 RAG 語料庫時未指定策略，KNN 是所使用的預設檢索策略。 |
| `rag_managed_db.ann` | `oneof` `retrieval_strategy`: `ANN` `tree_depth` 決定樹中的層數或層級數。如果您的 RAG 語料庫中有 `O(10K)` 個 RAG 檔案，請將 thi 值設為 2。- 如果需要更多層級，請將此值設為 3。- 如果未指定層級數，RAG Engine 會為這個參數指派預設值 2。 `leaf_count` 決定樹狀結構中的葉節點數。- 建議值為 `10 * sqrt(num of RAG files in your RAG corpus)`。- 如果未指定，RAG Engine 會為此參數指派 *預設值 500* 。 `rebuild_ann_index` - RAG Engine 會重建您的 ANN 索引。- 設為 `true` ，用於您的 `ImportRagFiles` API 請求。- 查詢 RAG 語料庫前，必須先重建 ANN 索引一次。- 每個位置中的專案僅支援一個並行索引重建。 |
| `weaviate` | `oneof` `vector_db`: `RagVectorDbConfig.Weaviate` 指定您的 Weaviate 執行個體。 |
| `weaviate.http_endpoint` | `string` Weaviate 執行個體的 HTTP 端點。此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `weaviate.collection_name` | `string` RAG 語料庫所對應的 Weaviate 集合。此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `pinecone` | `oneof` `vector_db`: `RagVectorDbConfig.Pinecone` 指定您的 Pinecone 執行個體。 |
| `pinecone.index_name` | `string` 這是用來建立搭配 RAG 語料庫使用之 Pinecone 索引的名稱。此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `vertex_feature_store` | `oneof` `vector_db`: `RagVectorDbConfig.VertexFeatureStore` 指定您在 Gemini Enterprise Agent Platform 執行個體上的 Feature Store。 |
| `vertex_feature_store.feature_view_resource_name` | `string` Agent Platform Feature Store `FeatureView` RAG 語料庫所對應的。格式： `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` 此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `vertex_vector_search` | `oneof` `vector_db`: `RagVectorDbConfig.VertexVectorSearch` 指定您在 Gemini Enterprise Agent Platform 上的 Vector Search 執行個體。 |
| `vertex_vector_search.index` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` 此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `vertex_vector_search.index_endpoint` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引端點資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` 此值設定後即無法變更。您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `api_auth.api_key_config.api_key_secret_version` | `string` 這是儲存在 Secret Manager 中、包含您的 Weaviate 或 Pinecone API 金鑰（取決於您選擇的向量資料庫）的密鑰完整資源名稱。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` 您可以在 `CreateRagCorpus` API 呼叫中將它留空，並以非空值將它設定於後續的 `UpdateRagCorpus` API 呼叫。 |
| `rag_embedding_model_config.vertex_prediction_endpoint.endpoint` | 選填：不可變更： `string` 要用於 RAG 語料庫的嵌入模型。此值設定後即無法變更。若您留空，我們會使用 [text-embedding-005](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt) 作為嵌入模型。 |

#### 更新 RAG 語料庫

此表列出用來更新 RAG 語料庫的參數。

##### 請求主體

| **參數** |   |
|---|---|
| `display_name` | 選填： `string` RAG 語料庫的顯示名稱。 |
| `description` | 選填： `string` RAG 語料庫的說明。 |
| `rag_vector_db.weaviate.http_endpoint` | `string` Weaviate 執行個體的 HTTP 端點。如果您的 `RagCorpus` 建立時使用 `Weaviate` 設定建立，且此欄位先前從未設定過，則您可以更新 Weaviate 執行個體的 HTTP 端點。 |
| `rag_vector_db.weaviate.collection_name` | `string` RAG 語料庫所對應的 Weaviate 集合。如果您的 `RagCorpus` 建立時使用 `Weaviate` 設定建立，且此欄位先前從未設定過，則您可以更新 Weaviate 執行個體的集合名稱。 |
| `rag_vector_db.pinecone.index_name` | `string` 這是用來建立搭配 RAG 語料庫使用之 Pinecone 索引的名稱。如果您的 `RagCorpus` 建立時使用 `Pinecone` 設定，且此欄位先前從未設定過，則您可以更新 Pinecone 執行個體的索引名稱。 |
| `rag_vector_db.vertex_feature_store.feature_view_resource_name` | `string` Agent Platform Feature Store `FeatureView` RAG 語料庫所對應的。格式： `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` 如果您的 `RagCorpus` 是使用 Agent Platform Feature Store 設定建立，且此欄位先前從未設定過，則您可以更新它。 |
| `rag_vector_db.vertex_vector_search.index` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引資源名稱。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` 如果您的 `RagCorpus` 建立時使用 `Vector Search` 設定，且此欄位先前從未設定過，則您可以更新它。 |
| `rag_vector_db.vertex_vector_search.index_endpoint` | `string` 這是與 RAG 語料庫搭配使用的 Vector Search 索引端點資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` 如果您的 `RagCorpus` 建立時使用 `Vector Search` 設定，且此欄位先前從未設定過，則您可以更新它。 |
| `rag_vector_db.api_auth.api_key_config.api_key_secret_version` | `string` 儲存在 Secret Manager 中、包含您的 Weaviate 或 Pinecone API 金鑰的密鑰完整資源名稱，取決於您選擇的向量資料庫。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |

#### 列出 RAG 語料庫

此表列出用來列出 RAG 語料庫的參數。

| **參數** |   |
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

| **參數** |   |
|---|---|
| `name` | `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |

#### 批次建立中繼資料結構描述

此表列出用於批次建立 RAG 語料庫中繼資料結構定義的參數。

##### 請求主體

| **參數** |   |
|---|---|
| `requests` | 必填： `CreateRagDataSchemaRequest` ……的請求訊息 `CreateRagDataSchema`. |

##### `CreateRagDataSchemaRequest`

| **參數** |   |
|---|---|
| `rag_data_schema` | 必填： `RagDataSchema` 要建立的中繼資料結構定義。 |

##### `RagDataSchema`

| **參數** |   |
|---|---|
| `key` | 必填： `string` 中繼資料結構定義的鍵。 |
| `schema_details` | `RagMetadataSchemaDetails` 中繼資料結構定義的詳細資料。 |

##### `RagMetadataSchemaDetails`

| **參數** |   |
|---|---|
| `type` | `DataType` 中繼資料結構定義的資料類型。選項： `INTEGER`, `FLOAT`, `STRING`, `DATETIME`, `BOOLEAN`, `LIST`. |

#### 列出中繼資料結構描述

此表列出用於列出中繼資料結構定義的參數。

| **參數** | **說明** |
|---|---|
| `parent` | 必填： `string` ……的資源名稱 `RagCorpus`。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |

#### 批次刪除中繼資料結構描述

此表列出用於批次刪除中繼資料結構定義的參數。

| **參數** |   |
|---|---|
| `names` | 必填： `string` ……的資源名稱 `RagDataSchema` 要刪除的。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}/ragDataSchemas/{rag_data_schema_id}` |

### 檔案管理參數

如需 RAG 檔案及其中繼資料的相關資訊，請參閱 [檔案管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt#file-management).

#### 上傳 RAG 檔案

此表列出用來上傳 RAG 檔案的參數。

##### 請求主體

| **參數** |   |
|---|---|
| `parent` | `string`  `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}` |
| `rag_file` | 必填： `RagFile` 要上傳的檔案。 |
| `upload_rag_file_config` | 必填： `UploadRagFileConfig` 以下項目的設定 `RagFile` 要上傳至 `RagCorpus`. |

| `RagFile` | **說明** |
|---|---|
| `display_name` | 必填： `string` RAG 檔案的顯示名稱。 |
| `description` | 選填： `string` RAG 檔案的說明。 |

| `UploadRagFileConfig` | **說明** |
|---|---|
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_size` | `int32` 每個區塊的 token 數。 |
| `rag_file_transformation_config.rag_file_chunking_config.fixed_length_chunking.chunk_overlap` | `int32` 區塊之間的重疊。 |

#### 匯入 RAG 檔案

此表列出用來匯入 RAG 檔案的參數。

| **參數** |   |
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

| `GoogleDriveSource` |   |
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

| `JiraSource` |   |
|---|---|
| `jira_queries.projects` | 重複： `string` 要完整匯入的 Jira 專案清單。 |
| `jira_queries.custom_queries` | 重複： `string` 要匯入的自訂 Jira 查詢清單。如需 JQL（Jira Query Language）的相關資訊，請參閱 [Jira 支援](https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/) |
| `jira_queries.email` | 必填： `string` Jira 電子郵件地址。 |
| `jira_queries.server_uri` | 必填： `string` Jira 伺服器 URI。 |
| `jira_queries.api_key_config.api_key_secret_version` | 必填： `string` 儲存在 Secret Manager 中的密鑰完整資源名稱，其中包含可存取 Slack 頻道 ID 的 Jira API 金鑰。請參閱： https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/ 格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |

| `SharePointSources` |   |
|---|---|
| `share_point_sources.sharepoint_folder_path` | `oneof` ，其所屬的 `folder_source`: `string` 要從中下載的 SharePoint 資料夾路徑。 |
| `share_point_sources.sharepoint_folder_id` | `oneof` ，其所屬的 `folder_source`: `string` 要從中下載的 SharePoint 資料夾 ID。 |
| `share_point_sources.drive_name` | `oneof` ，其所屬的 `drive_source`: `string` 要從中下載的 Drive 名稱。 |
| `share_point_sources.drive_id` | `oneof` ，其所屬的 `drive_source`: `string` 要從中下載的磁碟機 ID。 |
| `share_point_sources.client_id` | `string` 在 Microsoft Azure Portal 註冊之應用程式的 Application ID。該應用程式也必須設定 MS Graph 權限「Files.ReadAll」、「Sites.ReadAll」和 BrowserSiteLists.Read.All。 |
| `share_point_sources.client_secret.api_key_secret_version` | 必填： `string` 儲存在 Secret Manager 中的密鑰完整資源名稱，其中包含在 Azure 註冊之應用程式的應用程式密鑰。格式： `projects/{PROJECT_NUMBER}/secrets/{SECRET_ID}/versions/{VERSION_ID}` |
| `share_point_sources.tenant_id` | `string` Azure Active Directory 執行個體的唯一識別碼。 |
| `share_point_sources.sharepoint_site_name` | `string` 要從中下載的 SharePoint 網站名稱。這可以是網站名稱或網站 ID。 |

| `RagFileParsingConfig` |   |
|---|---|
| `layout_parser` | `oneof` `parser`: `RagFileParsingConfig.LayoutParser` 要用於 `RagFile`的版面解析器。 |
| `layout_parser.processor_name` | `string` Document AI 處理器或處理器版本的完整資源名稱。格式： `projects/{project_id}/locations/{location}/processors/{processor_id}` `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |
| `layout_parser.max_parsing_requests_per_min` | `string` 此作業每分鐘允許對 Document AI 處理器發出的請求數上限。請參閱 https://cloud.google.com/document-ai/quotas 以及您專案的配額頁面，以在此設定適當的值。如果未指定，會使用預設值 120 QPM。 |
| `llm_parser` | `oneof` `parser`: `RagFileParsingConfig.LlmParser` 要用於 `RagFile`的 LLM 解析器。 |
| `llm_parser.model_name` | `string` LLM 模型的資源名稱。格式： `{publisher}/models/{model}` |
| `llm_parser.max_parsing_requests_per_min` | `string` 此作業每分鐘允許對 LLM 模型發出的請求數上限。若要為您的專案設定適當的值，請參閱 [模型配額章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#quota_system_by_model) 以及專案的 Quota 頁面，以在此設定適當的值。若未指定，預設值為 5000 QPM。 |

#### 取得 RAG 檔案

此表列出用來取得 RAG 檔案的參數。

| **參數** |   |
|---|---|
| `name` | `string`  `RagFile` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_file_id}` |

#### 刪除 RAG 檔案

此表列出用來刪除 RAG 檔案的參數。

| 參數 ||
|---|---|
| `name` | `string`  `RagFile` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_file_id}` |

#### 批次建立中繼資料

此表列出用於批次建立 RAG 檔案中繼資料的參數。

##### 請求主體

| **參數** |   |
|---|---|
| `requests` | 必填： `CreateRagMetadataRequest` ……的請求訊息 `CreateRagMetadata`. |

##### `CreateRagMetadataRequest`

| **參數** |   |
|---|---|
| `rag_metadata` | 必填： `RagMetadata` 要建立的中繼資料。 |
| `rag_metadata_id` | 選填： `string` 要用於中繼資料的 ID，它會成為中繼資料資源名稱的最後一個元件。 |

##### `RagMetadata`

| **參數** |   |
|---|---|
| `user_specified_metadata` | `UserSpecifiedMetadata` 使用者提供的中繼資料。 |

##### `UserSpecifiedMetadata`

| **參數** |   |
|---|---|
| `key` | 必填： `string` 中繼資料的鍵。該鍵必須對應至 `RagDataSchema`. |
| `value` | `MetadataValue` 中繼資料的值。 |

##### `MetadataValue`

| **參數** |   |
|---|---|
| `int_value` | `oneof value`: `int64` |
| `float_value` | `oneof value`: `float` |
| `str_value` | `oneof value`: `string` |
| `datetime_value` | `oneof value`: `string` |
| `bool_value` | `oneof value`: `boolean` |
| `list_value` | `oneof value`: `MetadataList` |

#### 列出中繼資料

此表列出用於列出 RAG 檔案中繼資料的參數。

| **參數** |   |
|---|---|
| `parent` | 必填： `string` ……的資源名稱 `RagFile`。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}` |

#### 更新中繼資料

下表列出用於更新中繼資料的參數。

| **參數** |   |
|---|---|
| `rag_metadata` | 必填： `RagMetadata`  `RagMetadata` 這會取代伺服器上的資源。 |

#### 批次刪除中繼資料

此表列出用於批次刪除中繼資料的參數。

| **參數** |   |
|---|---|
| `names` | 必填： `string` ……的資源名稱 `RagMetadata` 要刪除的。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus_id}/ragFiles/{rag_file_id}/ragMetadata/{rag_metadata_id}` |

### 擷取與預測參數

本節列出擷取與預測參數。

#### 擷取參數

下表列出 `retrieveContexts` API 的參數。

| **參數** |   |
|---|---|
| `parent` | 必填： `string` 要執行擷取的位置資源名稱。使用者必須有權在專案中進行呼叫。格式： `projects/{project}/locations/{location}` |
| `vertex_rag_store` | `VertexRagStore` RagStore 的資料來源。 |
| `query` | 必填： `RagQuery` 單一 RAG 擷取查詢。 |

##### `VertexRagStore`

| `VertexRagStore` |   |
|---|---|
| `rag_resources` | 清單： `RagResource` RAG 來源的表示法。可用於僅指定語料庫，或 `RagFile`s. 僅支援一個語料庫或來自同一個語料庫的多個檔案。 |
| `rag_resources.rag_corpus` | 選填： `string` `RagCorpora` 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `rag_resources.rag_file_ids` | 清單： `string` 一組 `RagFile` 資源。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |

| `RagQuery` ||
|---|---|
| `text` | `string` 以文字格式表示、用於取得相關上下文的查詢。 |
| `rag_retrieval_config` | 選填： `RagRetrievalConfig` 查詢的檢索設定。 |

| `RagRetrievalConfig` |   |
|---|---|
| `top_k` | 選填： `int32` 要擷取的上下文數量。 |
| `hybrid_search.alpha` | 選填： `float` Alpha 值控制密集與稀疏向量搜尋結果之間的權重。範圍是 \[0, 1\]，其中 0 表示僅進行稀疏向量搜尋，1 表示僅進行密集向量搜尋。預設值為 0.5，可平均平衡稀疏與密集向量搜尋。Hybrid Search 僅適用於 Weaviate。 |
| `filter.vector_distance_threshold` | `oneof vector_db_threshold`: `double` 只傳回向量距離小於閾值的上下文。 |
| `filter.metadata_filter` | 選填： `string` 在擷取期間套用的中繼資料篩選條件，使用 Common Expression Language (CEL)。如需詳細資訊，請參閱 \[中繼資料搜尋\](/gemini-enterprise-agent-platform/build/rag-engine/use-metadata-search)。範例： `author == "Shakespeare" && page_number == 42` |
| `filter.vector_similarity_threshold` | `oneof vector_db_threshold`: `double` 只傳回向量相似度高於閾值的上下文。 |
| `ranking.rank_service.model_name` | 選填： `string` 排名服務的模型名稱。範例： `semantic-ranker-512@latest` |
| `ranking.llm_ranker.model_name` | 選填： `string` 用於排名的模型名稱。範例： `gemini-3.5-flash` |

#### 非同步擷取參數

下表列出 `asyncRetrieveContexts` API 的參數。

| **參數** |   |
|---|---|
| `parent` | 必填： `string` 要擷取的 Location 資源名稱 `RagContexts`。使用者必須具備在專案中進行呼叫的權限。格式： `projects/{project}/locations/{location}` |
| `query` | 必填： `RagQuery` 單一 RAG 擷取查詢。 |
| `tools` | 選填： `Tool` 要用於檢索的工具。支援的工具包括 `retrieval` 其指定 `vertex_rag_store`. |

#### 詢問情境參數

下表列出 `askContexts` API 的參數。

| **參數** |   |
|---|---|
| `parent` | 必填： `string` 要擷取的 Location 資源名稱 `RagContexts`。使用者必須具備在專案中進行呼叫的權限。格式： `projects/{project}/locations/{location}` |
| `query` | 必填： `RagQuery` 單一 RAG 擷取查詢。 |
| `tools` | 選填： `Tool` 要用於檢索的工具。支援的工具包括 `retrieval` 其指定 `vertex_rag_store`. |

#### 預測參數

此表列出預測參數。

| `GenerateContentRequest` |   |
|---|---|
| `tools.retrieval.vertex_rag_store` | `VertexRagStore` 設定為使用由 Agent Platform RAG 存放區提供的資料來源。 |

請參閱 [VertexRagStore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#ragStore) 以取得詳細資料。

### 專案管理參數

此表列出專案層級參數。

##### `RagEngineConfig`

| **參數** |   |
|---|---|
| `RagManagedDbConfig.serverless` | 將部署模式設定/切換為 Serverless，提供全代管且高度可擴充的資料庫來支援您的 RAG Engine 資源。 |
| `RagManagedDbConfig.spanner` | 將部署模式設定/切換為 Spanner，並由可供正式環境使用的 Spanner 執行個體作為後盾。 |
| `RagManagedDbConfig.spanner.scaled` | 此層級在 Spanner 模式下提供生產規模的效能以及自動調度功能。 |
| `RagManagedDbConfig.spanner.basic` | 此層級在 Spanner 模式下提供符合成本效益且低運算的層級。 |
| `RagManagedDbConfig.spanner.unprovisioned` | 此層級會刪除 `RagManagedDb` 及其底層的 Spanner 執行個體。 |

## 語料庫管理範例

本節提供如何使用 API 管理 RAG 語料庫的範例。

### 建立 RAG 語料庫範例

此程式碼範例示範如何建立 RAG 語料庫。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="CORPUS_DISPLAY_NAME" translate="no">CORPUS_DISPLAY_NAME</var>: 其顯示名稱 `RagCorpus`.
- <var class="edit" scope="CORPUS_DESCRIPTION" translate="no">CORPUS_DESCRIPTION</var>: 其說明 `RagCorpus`.


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora
```


請求 JSON 主體：

```
{
  "display_name" : "CORPUS_DISPLAY_NAME",
  "description": "CORPUS_DESCRIPTION",
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

以下範例示範如何使用 REST API 建立 RAG 語料庫。

```bash
  PROJECT_ID: Your project ID.
  LOCATION: The region to process the request.
  CORPUS_DISPLAY_NAME: The display name of the <code>RagCorpus</code>.
```

```bash
    // CreateRagCorpus
    // Input: LOCATION, PROJECT_ID, CORPUS_DISPLAY_NAME
    // Output: CreateRagCorpusOperationMetadata
    curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora \
    -d '{
          "display_name" : "CORPUS_DISPLAY_NAME"
      }'
```

<br />

### 更新 RAG 語料庫範例

您可以使用新的顯示名稱、說明和向量資料庫設定來更新 RAG 語料庫。不過，您無法變更下列 [參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-api.md.txt#update-a-rag-corpus-params-api) 在您的 RAG 語料庫中：

- 向量資料庫類型。例如，您無法將向量資料庫從 Weaviate 變更為 Agent Platform Feature Store。
- 如果您使用受管理資料庫選項，就無法更新向量資料庫設定。

這些範例示範如何更新 RAG 語料庫。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="CORPUS_ID" translate="no">CORPUS_ID</var>：您的 RAG 語料庫 ID。
- <var class="edit" scope="CORPUS_DISPLAY_NAME" translate="no">CORPUS_DISPLAY_NAME</var>: 其顯示名稱 `RagCorpus`.
- <var class="edit" scope="CORPUS_DESCRIPTION" translate="no">CORPUS_DESCRIPTION</var>: 其說明 `RagCorpus`.
- <var class="edit" scope="INDEX_NAME" translate="no">INDEX_NAME</var>: 其資源名稱 `Vector Search Index`。格式： `projects/{project}/locations/{location}/indexes/{index}`
- <var class="edit" scope="INDEX_ENDPOINT_NAME" translate="no">INDEX_ENDPOINT_NAME</var>: 其資源名稱 `Vector Search Index Endpoint`。格式： `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}`


HTTP 方法與網址：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID
```


請求 JSON 主體：

```
{
  "display_name" : "CORPUS_DISPLAY_NAME",
  "description": "CORPUS_DESCRIPTION",
  "rag_vector_db_config": {
     "vertex_vector_search": {
         "index": "INDEX_NAME",
         "index_endpoint": "INDEX_ENDPOINT_NAME",
     }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

### 列出 RAG 語料庫範例

此程式碼範例示範如何列出所有 RAG 語料庫。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="PAGE_SIZE" translate="no">PAGE_SIZE</var>：標準清單分頁大小。您可以調整 `RagCorpora` 每頁要傳回的數量，透過更新 `page_size` 參數。
- <var class="edit" scope="PAGE_TOKEN" translate="no">PAGE_TOKEN</var>: 標準清單頁面 token。通常使用 `ListRagCorporaResponse.next_page_token` ，該值來自前一次 `VertexRagDataService.ListRagCorpora` 呼叫。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```
您應會收到成功的狀態碼 (\`2xx\`) 以及一份 `RagCorpora` 在指定的 `PROJECT_ID`.

<br />

### 取得 RAG 語料庫範例

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID" | Select-Object -Expand Content
```
成功的回應會傳回 `RagCorpus` 資源。

`get` 和 `list` 命令用於範例中，以示範如何 `RagCorpus` 使用 `rag_embedding_model_config` 欄位，該欄位位於 `vector_db_config`，其指向您所選的嵌入模型。

```bash
  PROJECT_ID: Your project ID.
  LOCATION: The region to process the request.
  RAG_CORPUS_ID: The corpus ID of your RAG corpus.
```

```bash
// GetRagCorpus
// Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID
// Output: RagCorpus
curl -X GET \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID

// ListRagCorpora
curl -sS -X GET \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/
```

<br />

### 刪除 RAG 語料庫範例

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。


HTTP 方法與網址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID" | Select-Object -Expand Content
```
成功的回應會傳回 `DeleteOperationMetadata`.

<br />

### 批次建立中繼資料結構描述範例

此程式碼範例示範如何批次建立 RAG 語料庫的中繼資料結構定義。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="SCHEMA_KEY_1" translate="no">SCHEMA_KEY_1</var>：第一個中繼資料結構定義的鍵。
- <var class="edit" scope="SCHEMA_TYPE_1" translate="no">SCHEMA_TYPE_1</var>：第一個中繼資料結構定義的資料類型（例如 `INTEGER`).
- <var class="edit" scope="SCHEMA_KEY_2" translate="no">SCHEMA_KEY_2</var>：第二個中繼資料結構定義的鍵。
- <var class="edit" scope="SCHEMA_TYPE_2" translate="no">SCHEMA_TYPE_2</var>：第二個中繼資料結構定義的資料類型（例如 `STRING`).


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchCreate
```


請求 JSON 主體：

```
{
  "requests": [
    {
      "rag_data_schema": {
        "key": "SCHEMA_KEY_1",
        "schema_details": {"type": "SCHEMA_TYPE_1"}
      }
    },
    {
      "rag_data_schema": {
        "key": "SCHEMA_KEY_2",
        "schema_details": {"type": "SCHEMA_TYPE_2"}
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchCreate"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchCreate" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

### 列出中繼資料結構描述範例

此程式碼範例示範如何列出 RAG 語料庫的中繼資料結構定義。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas" | Select-Object -Expand Content
```
成功的回應會傳回一份清單，列出 `RagDataSchema` 資源。

<br />

### 批次刪除中繼資料結構描述範例

此程式碼範例示範如何批次刪除中繼資料結構定義。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="SCHEMA_ID_1" translate="no">SCHEMA_ID_1</var>：要刪除的第一個中繼資料結構定義的 ID。
- <var class="edit" scope="SCHEMA_ID_2" translate="no">SCHEMA_ID_2</var>：要刪除的第二個中繼資料結構定義的 ID。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchDelete
```


請求 JSON 主體：

```
{
  "names": [
    "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas/SCHEMA_ID_1",
    "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas/SCHEMA_ID_2"
  ]
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchDelete"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragDataSchemas:batchDelete" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

## 檔案管理範例

本節提供如何使用 API 管理 RAG 檔案的範例。

### 上傳 RAG 檔案範例

### REST

使用任何請求資料之前，請先完成下列替換：

<br />

```bash
  PROJECT_ID: Your project ID.
  LOCATION: The region to process the request.
  RAG_CORPUS_ID: The corpus ID of your RAG corpus.
  LOCAL_FILE_PATH: The local path to the file to be uploaded.
  DISPLAY_NAME: The display name of the RAG file.
  DESCRIPTION: The description of the RAG file.
```

若要傳送請求，請使用下列指令：

```bash
  curl -X POST \
    -H "X-Goog-Upload-Protocol: multipart" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -F metadata="{'rag_file': {'display_name':' DISPLAY_NAME', 'description':'DESCRIPTION'}}" \
    -F file=@LOCAL_FILE_PATH \
    "https://LOCATION-aiplatform.googleapis.com/upload/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:upload"
```

<br />

### 匯入 RAG 檔案範例

檔案和資料夾可以從 Drive 或 Cloud Storage 匯入。

`response.skipped_rag_files_count` 是指匯入期間略過的檔案數。符合下列條件時，檔案會遭到略過：

1. 檔案已匯入。
2. 檔案未變更。
3. 檔案的分塊設定並未變更。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="GCS_URIS" translate="no">GCS_URIS</var>: Cloud Storage 位置清單。範例： `gs://my-bucket1, gs://my-bucket2`.
- <var class="edit" scope="CHUNK_SIZE" translate="no">CHUNK_SIZE</var>：選填：每個區塊應有的 token 數量。
- <var class="edit" scope="CHUNK_OVERLAP" translate="no">CHUNK_OVERLAP</var>：選填：區塊之間的 token 重疊數量。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```


請求 JSON 主體：

```
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": "GCS_URIS"
    },
    "rag_file_chunking_config": {
      "chunk_size": CHUNK_SIZE,
      "chunk_overlap": CHUNK_OVERLAP
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```
成功的回應會傳回 `ImportRagFilesOperationMetadata` 資源。

以下範例示範如何從 Cloud Storage 匯入檔案。請使用 `max_embedding_requests_per_min` 控制欄位，以限制 RAG Engine 在呼叫嵌入模型期間的速率，於 `ImportRagFiles` 索引程序。此欄位的預設值為 `1000` 每分鐘呼叫次數。

```bash
  PROJECT_ID: Your project ID.
  LOCATION: The region to process the request.
  RAG_CORPUS_ID: The corpus ID of your RAG corpus.
  GCS_URIS: A list of Cloud Storage locations. Example: gs://my-bucket1.
  CHUNK_SIZE: Number of tokens each chunk should have.
  CHUNK_OVERLAP: Number of tokens overlap between chunks.
  EMBEDDING_MODEL_QPM_RATE: The QPM rate to limit RAGs access to your embedding model. Example: 1000.
```

```bash
// ImportRagFiles
// Import a single Cloud Storage file or all files in a Cloud Storage bucket.
// Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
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

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID: The operation ID you get from the response of the previous command.
poll_op_wait OPERATION_ID
```

以下範例示範如何從 Drive 匯入檔案。請使用 `max_embedding_requests_per_min` 控制欄位，以限制 RAG Engine 在呼叫嵌入模型期間的速率，於 `ImportRagFiles` 索引程序。此欄位的預設值為 `1000` 每分鐘呼叫次數。

```bash
  PROJECT_ID: Your project ID.
  LOCATION: The region to process the request.
  RAG_CORPUS_ID: The corpus ID of your RAG corpus.
  FOLDER_RESOURCE_ID: The resource ID of your Google Drive folder.
  CHUNK_SIZE: Number of tokens each chunk should have.
  CHUNK_OVERLAP: Number of tokens overlap between chunks.
  EMBEDDING_MODEL_QPM_RATE: The QPM rate to limit RAGs access to your embedding model. Example: 1000.
```

```bash
// ImportRagFiles
// Import all files in a Google Drive folder.
// Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, FOLDER_RESOURCE_ID
// Output: ImportRagFilesOperationMetadataNumber
// Use ListRagFiles to find the server-generated rag_file_id.
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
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

// Poll the operation status.
// The response contains the number of files imported.
OPERATION_ID: The operation ID you get from the response of the previous command.
poll_op_wait OPERATION_ID
```

<br />

### 列出 RAG 檔案範例

此程式碼範例示範如何列出 RAG 檔案。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="PAGE_SIZE" translate="no">PAGE_SIZE</var>：標準清單分頁大小。您可以調整 `RagFiles` 每頁要傳回的數量，透過更新 `page_size` 參數。
- <var class="edit" scope="PAGE_TOKEN" translate="no">PAGE_TOKEN</var>: 標準清單頁面 token。通常使用 `ListRagFilesResponse.next_page_token` ，該值來自前一次 `VertexRagDataService.ListRagFiles` 呼叫。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" | Select-Object -Expand Content
```
您應該會收到成功的狀態碼 (2xx) 以及一份 `RagFiles` 在指定的 `RAG_CORPUS_ID`.

<br />

### 取得 RAG 檔案範例

此程式碼範例示範如何取得 RAG 檔案。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```
成功的回應會傳回 `RagFile` 資源。

<br />

### 刪除 RAG 檔案範例

此程式碼範例示範如何刪除 RAG 檔案。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file_id}`.


HTTP 方法與網址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID" | Select-Object -Expand Content
```
成功的回應會傳回 `DeleteOperationMetadata` 資源。

### 批次建立中繼資料範例

此程式碼範例示範如何批次建立 RAG 檔案的中繼資料。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。
- <var class="edit" scope="METADATA_KEY_1" translate="no">METADATA_KEY_1</var>：第一個中繼資料項目的鍵。
- <var class="edit" scope="VALUE_TYPE_1" translate="no">VALUE_TYPE_1</var>：第一個中繼資料項目的值類型欄位（例如， `int_value`).
- <var class="edit" scope="METADATA_VALUE_1" translate="no">METADATA_VALUE_1</var>：第一個中繼資料項目的值。
- <var class="edit" scope="METADATA_KEY_2" translate="no">METADATA_KEY_2</var>：第二個中繼資料項目的鍵。
- <var class="edit" scope="VALUE_TYPE_2" translate="no">VALUE_TYPE_2</var>：第二個中繼資料項目的值類型欄位（例如， `str_value`).
- <var class="edit" scope="METADATA_VALUE_2" translate="no">METADATA_VALUE_2</var>：第二個中繼資料項目的值。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchCreate
```


請求 JSON 主體：

```
{
  "requests": [
    {
      "rag_metadata": {
        "user_specified_metadata": {
          "key": "METADATA_KEY_1",
          "value": { "VALUE_TYPE_1": METADATA_VALUE_1 }
        }
      }
    },
    {
      "rag_metadata": {
        "user_specified_metadata": {
          "key": "METADATA_KEY_2",
          "value": { "VALUE_TYPE_2": "METADATA_VALUE_2" }
        }
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchCreate"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchCreate" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

### 列出中繼資料範例

此程式碼範例示範如何列出 RAG 檔案的中繼資料。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata" | Select-Object -Expand Content
```
成功的回應會傳回一份清單，列出 `RagMetadata` 資源。

<br />

### 更新中繼資料範例

此程式碼範例示範如何更新 RAG 檔案的中繼資料。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。
- <var class="edit" scope="METADATA_ID" translate="no">METADATA_ID</var>：要更新的中繼資料項目的 ID。
- <var class="edit" scope="METADATA_KEY" translate="no">METADATA_KEY</var>：中繼資料項目的鍵。
- <var class="edit" scope="VALUE_TYPE" translate="no">VALUE_TYPE</var>：值類型欄位（例如， `int_value`).
- <var class="edit" scope="METADATA_VALUE" translate="no">METADATA_VALUE</var>：中繼資料項目的新值。


HTTP 方法與網址：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata/METADATA_ID
```


請求 JSON 主體：

```
{
  "user_specified_metadata": {
    "key": "METADATA_KEY",
    "value": { "VALUE_TYPE": METADATA_VALUE }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata/METADATA_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata/METADATA_ID" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

### 批次刪除中繼資料範例

此程式碼範例示範如何批次刪除 RAG 檔案的中繼資料項目。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="RAG_CORPUS_ID" translate="no">RAG_CORPUS_ID</var>： `RagCorpus` 資源的 ID。
- <var class="edit" scope="RAG_FILE_ID" translate="no">RAG_FILE_ID</var>： `RagFile` 資源的 ID。
- <var class="edit" scope="METADATA_ID_1" translate="no">METADATA_ID_1</var>：要刪除的第一個中繼資料項目的 ID。
- <var class="edit" scope="METADATA_ID_2" translate="no">METADATA_ID_2</var>：要刪除的第二個中繼資料項目的 ID。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchDelete
```


請求 JSON 主體：

```
{
  "names": [
    "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata/METADATA_ID_1",
    "projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata/METADATA_ID_2"
  ]
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchDelete"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles/RAG_FILE_ID/ragMetadata:batchDelete" | Select-Object -Expand Content
```
您應該會收到成功狀態碼 (2xx)。

<br />

### 擷取查詢範例

當使用者提出問題或提供提示詞時，RAG 中的檢索元件會搜尋其知識庫，以找出與查詢相關的資訊。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="RAG_CORPUS_RESOURCE" translate="no">RAG_CORPUS_RESOURCE</var>： `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`.
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>: 要擷取的前幾筆上下文數量。
- <var class="edit" scope="VECTOR_DISTANCE_THRESHOLD" translate="no">VECTOR_DISTANCE_THRESHOLD</var>: 只會傳回向量距離小於閾值的上下文。
- <var class="edit" scope="METADATA_FILTER" translate="no">METADATA_FILTER</var>: 選填：擷取期間要套用的中繼資料篩選器。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>: 用來取得相關上下文的查詢文字。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts
```


請求 JSON 主體：

```
{
  "vertex_rag_store": {
    "rag_resources": [
      {
        "rag_corpus": "RAG_CORPUS_RESOURCE"
      }
    ]
  },
  "query": {
    "text": "TEXT",
    "rag_retrieval_config": {
      "top_k": TOP_K,
      "filter": {
        "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD,
        "metadata_filter": "METADATA_FILTER"
      }
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts" | Select-Object -Expand Content
```
您應該會收到成功的狀態碼 (2xx) 以及一份相關的 `RagFiles`.

### 生成範例

LLM 會使用擷取到的上下文產生接地回應。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：要處理請求的區域。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 用於內容生成的 LLM 模型。範例： `gemini-3.5-flash`
- <var class="edit" scope="GENERATION_METHOD" translate="no">GENERATION_METHOD</var>: 用於內容生成的 LLM 方法。選項： `generateContent`, `streamGenerateContent`
- <var class="edit" scope="INPUT_PROMPT" translate="no">INPUT_PROMPT</var>: 傳送給 LLM 以生成內容的文字。請嘗試使用與上傳的 rag 檔案相關的提示詞。
- <var class="edit" scope="RAG_CORPUS_RESOURCE" translate="no">RAG_CORPUS_RESOURCE</var>： `RagCorpus` 資源的名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`.
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>: 選填：要擷取的前幾筆上下文數量。
- <var class="edit" scope="VECTOR_DISTANCE_THRESHOLD" translate="no">VECTOR_DISTANCE_THRESHOLD</var>: 選填：會傳回向量距離小於閾值的上下文。
- <var class="edit" scope="METADATA_FILTER" translate="no">METADATA_FILTER</var>: 選填：擷取期間要套用的中繼資料篩選器。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD
```


請求 JSON 主體：

```
{
  "contents": {
    "role": "user",
    "parts": {
      "text": "INPUT_PROMPT"
    }
  },
  "tools": {
    "retrieval": {
      "disable_attribution": false,
      "vertex_rag_store": {
        "rag_resources": [
          {
            "rag_corpus": "RAG_CORPUS_RESOURCE"
          }
        ],
        "rag_retrieval_config": {
          "top_k": TOP_K,
          "filter": {
            "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD,
            "metadata_filter": "METADATA_FILTER"
          }
        }
      }
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD" | Select-Object -Expand Content
```
成功的回應會傳回含有引用來源的生成內容。

## 專案管理範例

部署模式和層級是專案層級的設定，可在 `RagEngineConfig` 資源，並影響使用 `RagManagedDb`。如要取得目前設定，請使用 `GetRagEngineConfig`。如要更新設定，請使用 `UpdateRagEngineConfig`.

如需管理模式與級別設定的詳細資訊，請參閱 [RAG Engine 中的部署模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes.md.txt).

### 讀取目前的 RagEngineConfig

以下程式碼範例示範如何讀取您的 `RagEngineConfig` 查看目前選擇的模式和層級：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。您的 RAG 語料庫清單已更新。
3. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格隨即顯示。您可以看到為您的 RAG Engine 選取的層級。
4. 按一下 **取消**.

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X GET \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig
```

### Python

```python
from vertexai.preview import rag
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

### 切換至 Serverless 模式

以下程式碼範例示範如何將您的 `RagEngineConfig` 切換為 Serverless 模式：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 按一下 **切換至 Serverless** 按鈕。如果您已處於 Serverless 模式，可能不會看到此按鈕。您可以從頁面右上區塊的模式標籤確認目前模式。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'serverless': {}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Serverless()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 切換至 Spanner 模式

以下程式碼範例示範如何將您的 `RagEngineConfig` 切換為 Spanner 模式。如果您先前使用過 Spanner 模式，且已選擇層級，切換時就不需要再明確提供該層級。若否，請參閱下方的程式碼範例，了解如何在切換為 Spanner 模式時提供層級。

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 按一下 **切換至 Spanner** 按鈕。如果您已處於 Spanner 模式，可能不會看到此按鈕。您可以從頁面右上區塊的模式標籤確認目前模式。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 更新您的 `RagEngineConfig` 至 Spanner 模式的 Scaled 層級

下列程式碼範例示範如何設定 `RagEngineConfig` 設為 Spanner 模式並使用 Scaled 層級：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 按一下 **切換至 Spanner** 按鈕（若尚未處於 Spanner 模式）。
4. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格會出現。
5. 選取您要用來執行 RAG Engine 的級別。
6. 按一下 **儲存**.

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'scaled': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Scaled())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 更新您的 `RagEngineConfig` 至使用 Basic 層級的 Spanner 模式

下列程式碼範例示範如何設定 `RagEngineConfig` 設為 Spanner 模式並使用 Basic 層級：

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 按一下 **切換至 Spanner** 按鈕（若尚未處於 Spanner 模式）。
4. 按一下 **設定 RAG Engine** 。 **設定 RAG Engine** 窗格會出現。
5. 選取您要用來執行 RAG Engine 的級別。
6. 按一下 **儲存**.

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'basic': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Basic())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 更新您的 `RagEngineConfig` 至 Unprovisioned 層級

下列程式碼範例示範如何設定 `RagEngineConfig` 設為 Spanner 模式並使用 Unprovisioned 層級。這會永久刪除 Spanner 部署模式中的所有資料，並停止因此產生的計費費用。

### 主控台

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 按一下 **切換至 Spanner** 按鈕（若尚未處於 Spanner 模式）。
4. 按一下 **刪除 RAG Engine**。確認對話框隨即出現。
5. 確認您即將刪除 RAG Engine 中的資料，請輸入 delete，然後按一下 **確認**.
6. 按一下 **儲存**.

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'unprovisioned': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Unprovisioned())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

## 後續步驟

- 如要進一步瞭解支援的生成模型，請參閱 [支援 RAG 的生成式 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models.md.txt).
- 如要進一步瞭解支援的嵌入模型，請參閱 [嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt#supported-embedding-models).
- 如要進一步瞭解開放模型，請參閱 [開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt#use-oss-embedding-models).
- 如要進一步瞭解 RAG Engine，請參閱 [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt).