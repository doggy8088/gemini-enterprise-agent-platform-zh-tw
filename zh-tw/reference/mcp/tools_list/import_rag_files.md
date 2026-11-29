---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/import_rag_files"
lastmod: "2026-07-30T18:17:57+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# MCP 工具參考：aiplatform.googleapis.com Stay organized with collections Save and categorize content based on your preferences.



## Tool: `import_rag_files`

將檔案從 Cloud Storage 或 Google Drive 匯入 RagCorpus。這是長時間執行的作業。格式：'projects/{project\_id}/locations/{region}/ragCorpora/{rag\_corpus\_id}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `import_rag_files` MCP 工具。

| Curl 請求 |
| --- |
| ``` curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{   "method": "tools/call",   "params": {     "name": "import_rag_files",     "arguments": {       // provide these details according to the tool's MCP specification     }   },   "jsonrpc": "2.0",   "id": 1 }' ``` |

## 輸入結構描述

`VertexRagDataService.ImportRagFiles` 的請求訊息。

### ImportRagFilesRequest

| JSON 表示法 |
| --- |
| ``` {   "parent": string,   "importRagFilesConfig": {     object (ImportRagFilesConfig)   } } ``` |

| 欄位 | |
| --- | --- |
| `parent` | `string`  必填。要匯入檔案的 RagCorpus 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `importRagFilesConfig` | `object (ImportRagFilesConfig)`  必填。要同步並匯入 RagCorpus 的 RagFiles 設定。`VertexRagDataService.ImportRagFiles`。 |

### ImportRagFilesConfig

| JSON 表示法 |
| --- |
| ``` {   "ragFileTransformationConfig": {     object (RagFileTransformationConfig)   },   "ragFileParsingConfig": {     object (RagFileParsingConfig)   },   "maxEmbeddingRequestsPerMin": integer,   "rebuildAnnIndex": boolean,    // Union field import_source can be only one of the following:   "gcsSource": {     object (GcsSource)   },   "googleDriveSource": {     object (GoogleDriveSource)   },   "slackSource": {     object (SlackSource)   },   "jiraSource": {     object (JiraSource)   },   "sharePointSources": {     object (SharePointSources)   }   // End of list of possible types for union field import_source.    // Union field partial_failure_sink can be only one of the following:   "partialFailureGcsSink": {     object (GcsDestination)   },   "partialFailureBigquerySink": {     object (BigQueryDestination)   }   // End of list of possible types for union field partial_failure_sink.    // Union field import_result_sink can be only one of the following:   "importResultGcsSink": {     object (GcsDestination)   },   "importResultBigquerySink": {     object (BigQueryDestination)   }   // End of list of possible types for union field import_result_sink. } ``` |

| 欄位 | |
| --- | --- |
| `ragFileTransformationConfig` | `object (RagFileTransformationConfig)`  指定 RagFiles 的轉換設定。 |
| `ragFileParsingConfig` | `object (RagFileParsingConfig)`  選填。指定 RagFiles 的剖析設定。如果未設定此欄位，RAG 會使用預設剖析器。 |
| `maxEmbeddingRequestsPerMin` | `integer`  選填。此工作可向語料庫上指定的內嵌模型發出的每分鐘查詢次數上限。此值僅適用於此工作，不會與其他匯入工作共用。請參閱專案的 Quotas 頁面，在此設定適當的值。如果未指定，將使用預設值 1,000 QPM。 |
| `rebuildAnnIndex` | `boolean`  重建 ANN 索引，以提升匯入資料的召回率。僅適用於在 RagManagedDb 上執行且 `retrieval_strategy` 設為 `ANN` 的 RagCorpora。重建時會使用 RagCorpus 上現有的 ANN 設定。如要變更 ANN 設定，請使用 UpdateRagCorpus API。預設值為 false，也就是不會重建索引。 |
| Union field `import_source`。匯入的來源。`import_source` 只能是下列其中一項： | |
| `gcsSource` | `object (GcsSource)`  Google Cloud Storage 位置。支援匯入個別檔案以及整個 Google Cloud Storage 目錄。範例格式：- `gs://bucket_name/my_directory/object_name/my_file.txt` - `gs://bucket_name/my_directory` |
| `googleDriveSource` | `object (GoogleDriveSource)`  Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。 |
| `slackSource` | `object (SlackSource)`  Slack 頻道及其對應的存取 token。 |
| `jiraSource` | `object (JiraSource)`  Jira 查詢及其對應的驗證。 |
| `sharePointSources` | `object (SharePointSources)`  SharePoint 來源。 |
| Union field `partial_failure_sink`。選填。如果提供，所有部分失敗都會寫入接收端。已淘汰。請改用 `import_result_sink`。`partial_failure_sink` 只能是下列其中一項： | |
| `partialFailureGcsSink (deprecated)` | `object (GcsDestination)`  此項目已淘汰！寫入部分失敗的 Cloud Storage 路徑。已淘汰。請改用 `import_result_gcs_sink`。 |
| `partialFailureBigquerySink (deprecated)` | `object (BigQueryDestination)`  此項目已淘汰！寫入部分失敗的 BigQuery 目的地。應為 BigQuery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。如果資料表不存在，會以預期的結構描述建立資料表。如果資料表已存在，會驗證結構描述，並將資料加入此現有資料表。已淘汰。請改用 `import_result_bq_sink`。 |
| Union field `import_result_sink`。選填。如果提供，所有成功匯入的檔案與所有部分失敗都會寫入接收端。`import_result_sink` 只能是下列其中一項： | |
| `importResultGcsSink` | `object (GcsDestination)`  寫入匯入結果的 Cloud Storage 路徑。 |
| `importResultBigquerySink` | `object (BigQueryDestination)`  寫入匯入結果的 BigQuery 目的地。應為 BigQuery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。如果資料表不存在，會以預期的結構描述建立資料表。如果資料表已存在，會驗證結構描述，並將資料加入此現有資料表。 |

### GcsSource

| JSON 表示法 |
| --- |
| ``` {   "uris": [     string   ] } ``` |

| 欄位 | |
| --- | --- |
| `uris[]` | `string`  必填。輸入檔案的 Google Cloud Storage URI。可包含萬用字元。關於萬用字元的詳細資訊，請參閱 <https://cloud.google.com/storage/docs/wildcards>。 |

### GoogleDriveSource

| JSON 表示法 |
| --- |
| ``` {   "resourceIds": [     {       object (ResourceId)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `resourceIds[]` | `object (ResourceId)`  必填。Google Drive 資源 ID。 |

### ResourceId

| JSON 表示法 |
| --- |
| ``` {   "resourceType": enum (ResourceType),   "resourceId": string } ``` |

| 欄位 | |
| --- | --- |
| `resourceType` | `enum (ResourceType)`  必填。Google Drive 資源的類型。 |
| `resourceId` | `string`  必填。Google Drive 資源的 ID。 |

### SlackSource

| JSON 表示法 |
| --- |
| ``` {   "channels": [     {       object (SlackChannels)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `channels[]` | `object (SlackChannels)`  必填。Slack 頻道。 |

### SlackChannels

| JSON 表示法 |
| --- |
| ``` {   "channels": [     {       object (SlackChannel)     }   ],   "apiKeyConfig": {     object (ApiKeyConfig)   } } ``` |

| 欄位 | |
| --- | --- |
| `channels[]` | `object (SlackChannel)`  必填。Slack 頻道 ID。 |
| `apiKeyConfig` | `object (ApiKeyConfig)`  必填。存放 Slack 頻道存取 token 的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}），該 token 可存取 Slack 頻道 ID。請參閱：<https://api.slack.com/tutorials/tracks/getting-a-token>。 |

### SlackChannel

| JSON 表示法 |
| --- |
| ``` {   "channelId": string,   "startTime": string,   "endTime": string } ``` |

| 欄位 | |
| --- | --- |
| `channelId` | `string`  必填。Slack 頻道 ID。 |
| `startTime` | `string (Timestamp format)`  選填。要匯入訊息的開始時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | `string (Timestamp format)`  選填。要匯入訊息的結束時間戳記。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |

### Timestamp

| JSON 表示法 |
| --- |
| ``` {   "seconds": string,   "nanos": integer } ``` |

| 欄位 | |
| --- | --- |
| `seconds` | `string (int64 format)`  代表自 Unix 紀元 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer`  奈秒解析度的非負秒數小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 至 999,999,999 之間（含）。 |

### ApiKeyConfig

| JSON 表示法 |
| --- |
| ``` {   "apiKeySecretVersion": string,   "apiKeyString": string } ``` |

| 欄位 | |
| --- | --- |
| `apiKeySecretVersion` | `string`  必填。存放 API 金鑰的 SecretManager 密鑰版本資源名稱。例如 projects/{project}/secrets/{secret}/versions/{version} |
| `apiKeyString` | `string`  API 金鑰字串。`api_key_secret_version` 或此欄位必須擇一設定。 |

### JiraSource

| JSON 表示法 |
| --- |
| ``` {   "jiraQueries": [     {       object (JiraQueries)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `jiraQueries[]` | `object (JiraQueries)`  必填。Jira 查詢。 |

### JiraQueries

| JSON 表示法 |
| --- |
| ``` {   "projects": [     string   ],   "customQueries": [     string   ],   "email": string,   "serverUri": string,   "apiKeyConfig": {     object (ApiKeyConfig)   } } ``` |

| 欄位 | |
| --- | --- |
| `projects[]` | `string`  要完整匯入的 Jira 專案清單。 |
| `customQueries[]` | `string`  要匯入的自訂 Jira 查詢清單。關於 JQL（Jira Query Language）的資訊，請參閱 <https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/> |
| `email` | `string`  必填。Jira 電子郵件地址。 |
| `serverUri` | `string`  必填。Jira 伺服器 URI。 |
| `apiKeyConfig` | `object (ApiKeyConfig)`  必填。存放 Jira API 金鑰的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}）。請參閱 [Manage API tokens for your Atlassian account](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/)。 |

### SharePointSources

| JSON 表示法 |
| --- |
| ``` {   "sharePointSources": [     {       object (SharePointSource)     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `sharePointSources[]` | `object (SharePointSource)`  SharePoint 來源。 |

### SharePointSource

| JSON 表示法 |
| --- |
| ``` {   "clientId": string,   "clientSecret": {     object (ApiKeyConfig)   },   "tenantId": string,   "sharepointSiteName": string,   "fileId": string,    // Union field folder_source can be only one of the following:   "sharepointFolderPath": string,   "sharepointFolderId": string   // End of list of possible types for union field folder_source.    // Union field drive_source can be only one of the following:   "driveName": string,   "driveId": string   // End of list of possible types for union field drive_source. } ``` |

| 欄位 | |
| --- | --- |
| `clientId` | `string`  在 Microsoft Azure Portal 註冊的應用程式的應用程式 ID。應用程式還必須設定 MS Graph 權限 "Files.ReadAll"、"Sites.ReadAll" 與 BrowserSiteLists.Read.All。 |
| `clientSecret` | `object (ApiKeyConfig)`  在 Azure 註冊的應用程式的應用程式密鑰。 |
| `tenantId` | `string`  Azure Active Directory 執行個體的唯一識別碼。 |
| `sharepointSiteName` | `string`  要下載的 SharePoint 網站名稱。可以是網站名稱或網站 ID。 |
| `fileId` | `string`  僅供輸出。SharePoint 檔案 ID。僅供輸出。 |
| Union field `folder_source`。SharePoint 資料夾來源。如果未提供，則使用 "root"。`folder_source` 只能是下列其中一項： | |
| `sharepointFolderPath` | `string`  要下載的 SharePoint 資料夾路徑。 |
| `sharepointFolderId` | `string`  要下載的 SharePoint 資料夾 ID。 |
| Union field `drive_source`。SharePoint 磁碟機來源。`drive_source` 只能是下列其中一項： | |
| `driveName` | `string`  要下載的磁碟機名稱。 |
| `driveId` | `string`  要下載的磁碟機 ID。 |

### GcsDestination

| JSON 表示法 |
| --- |
| ``` {   "outputUriPrefix": string } ``` |

| 欄位 | |
| --- | --- |
| `outputUriPrefix` | `string`  必填。輸出目錄的 Google Cloud Storage URI。如果 URI 結尾不是 '/'，會自動附加 '/'。如果目錄不存在，會建立該目錄。 |

### BigQueryDestination

| JSON 表示法 |
| --- |
| ``` {   "outputUri": string } ``` |

| 欄位 | |
| --- | --- |
| `outputUri` | `string`  必填。指向專案或資料表的 BigQuery URI，長度上限為 2000 個字元。僅指定專案時，會建立 Dataset 與 Table。指定完整資料表參照時，Dataset 必須存在，且資料表不得存在。接受的格式：   * BigQuery 路徑。例如：`bq://projectId` 或 `bq://projectId.bqDatasetId` 或 `bq://projectId.bqDatasetId.bqTableId`。 |

### RagFileTransformationConfig

| JSON 表示法 |
| --- |
| ``` {   "ragFileChunkingConfig": {     object (RagFileChunkingConfig)   } } ``` |

| 欄位 | |
| --- | --- |
| `ragFileChunkingConfig` | `object (RagFileChunkingConfig)`  指定 RagFiles 的區塊化設定。 |

### RagFileChunkingConfig

| JSON 表示法 |
| --- |
| ``` {    // Union field chunking_config can be only one of the following:   "fixedLengthChunking": {     object (FixedLengthChunking)   }   // End of list of possible types for union field chunking_config. } ``` |

| 欄位 | |
| --- | --- |
| Union field `chunking_config`。指定 RagFiles 的區塊化設定。`chunking_config` 只能是下列其中一項： | |
| `fixedLengthChunking` | `object (FixedLengthChunking)`  指定固定長度區塊化設定。 |

### FixedLengthChunking

| JSON 表示法 |
| --- |
| ``` {   "chunkSize": integer,   "chunkOverlap": integer } ``` |

| 欄位 | |
| --- | --- |
| `chunkSize` | `integer`  區塊的大小。 |
| `chunkOverlap` | `integer`  區塊之間的重疊部分。 |

### RagFileParsingConfig

| JSON 表示法 |
| --- |
| ``` {    // Union field parser can be only one of the following:   "layoutParser": {     object (LayoutParser)   },   "llmParser": {     object (LlmParser)   }   // End of list of possible types for union field parser. } ``` |

| 欄位 | |
| --- | --- |
| Union field `parser`。要用於 RagFiles 的剖析器。`parser` 只能是下列其中一項： | |
| `layoutParser` | `object (LayoutParser)`  要用於 RagFiles 的 Layout Parser。 |
| `llmParser` | `object (LlmParser)`  要用於 RagFiles 的 LLM Parser。 |

### LayoutParser

| JSON 表示法 |
| --- |
| ``` {   "processorName": string,   "maxParsingRequestsPerMin": integer } ``` |

| 欄位 | |
| --- | --- |
| `processorName` | `string`  Document AI 處理器或處理器版本的完整資源名稱。處理器必須是 `LAYOUT_PARSER_PROCESSOR` 類型。如果指定此欄位，`additional_config.parse_as_scanned_pdf` 欄位必須為 false。格式：\* `projects/{project_id}/locations/{location}/processors/{processor_id}` \* `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |
| `maxParsingRequestsPerMin` | `integer`  工作每分鐘可向 Document AI 處理器發出的請求數量上限。請參閱 <https://cloud.google.com/document-ai/quotas> 以及專案的 Quota 頁面，在此設定適當的值。如果未指定，將使用預設值 120 QPM。 |

### LlmParser

| JSON 表示法 |
| --- |
| ``` {   "modelName": string,   "maxParsingRequestsPerMin": integer,   "customParsingPrompt": string } ``` |

| 欄位 | |
| --- | --- |
| `modelName` | `string`  用於剖析的 LLM 模型名稱。格式：\* `projects/{project_id}/locations/{location}/publishers/{publisher}/models/{model}` |
| `maxParsingRequestsPerMin` | `integer`  工作每分鐘可向 LLM 模型發出的請求數量上限。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/quotas> 以及文件大小，在此設定適當的值。如果未指定，將使用預設值 5000 QPM。 |
| `customParsingPrompt` | `string`  用於剖析的提示詞。如果未指定，將使用預設提示詞。 |

### ResourceType

Google Drive 資源的類型。

| 列舉 | |
| --- | --- |
| `RESOURCE_TYPE_UNSPECIFIED` | 未指定資源類型。 |
| `RESOURCE_TYPE_FILE` | 檔案資源類型。 |
| `RESOURCE_TYPE_FOLDER` | 資料夾資源類型。 |

## 輸出結構描述

此資源代表長時間執行的作業，是網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
| --- |
| ``` {   "name": string,   "metadata": {     "@type": string,     field1: ...,     ...   },   "done": boolean,    // Union field result can be only one of the following:   "error": {     object (Status)   },   "response": {     "@type": string,     field1: ...,     ...   }   // End of list of possible types for union field result. } ``` |

| 欄位 | |
| --- | --- |
| `name` | `string`  伺服器指派的名稱，在原本傳回它的同一服務內才具有唯一性。若使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object`  與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。某些服務可能不會提供此類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean`  若值為 `false`，表示作業仍在進行中。若為 `true`，表示作業已完成，且 `error` 或 `response` 可用。 |
| Union field `result`。作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，`error` 與 `response` 皆未設定。如果 `done` == `true`，`error` 或 `response` 恰好只能設定其中一個。某些服務可能不會提供結果。`result` 只能是下列其中一項： | |
| `error` | `object (Status)`  作業在失敗或取消時的錯誤結果。 |
| `response` | `object`  作業正常成功的回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 為原始方法名稱。舉例來說，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
| --- |
| ``` {   "typeUrl": string,   "value": string } ``` |

| 欄位 | |
| --- | --- |
| `typeUrl` | `string`  可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (bytes format)`  保存 type\_url 所描述類型的 Protobuf 序列化內容。base64 編碼的字串。 |

### Status

| JSON 表示法 |
| --- |
| ``` {   "code": integer,   "message": string,   "details": [     {       "@type": string,       field1: ...,       ...     }   ] } ``` |

| 欄位 | |
| --- | --- |
| `code` | `integer`  狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string`  面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object`  攜帶錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### 工具註解

破壞性提示： ❌ | 冪等性提示： ❌ | 唯讀提示： ❌ | 開放世界提示： ❌




提供意見回饋
