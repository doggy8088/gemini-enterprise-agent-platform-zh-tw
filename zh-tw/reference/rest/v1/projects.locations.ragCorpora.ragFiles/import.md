---
title: "方法：projects.locations.ragCorpora.ragFiles.import"
original_title: "Method: projects.locations.ragCorpora.ragFiles.import"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**： projects.locations.ragCorpora.ragFiles.import

將檔案從 Google Cloud Storage 或 Google Drive 匯入 RagCorpus。

### 端點

post `https://{service-endpoint}/v1/{parent}/ragFiles:import`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要匯入檔案的 RagCorpus 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `importRagFilesConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#ImportRagFilesConfig`)`` 必填。要同步並匯入 RagCorpus 的 RagFiles 設定。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#google.cloud.aiplatform.v1.VertexRagDataService.ImportRagFiles`.

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragFiles.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ImportRagFilesConfig

匯入 RagFiles 的設定。
欄位 `ragFileTransformationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig`)`` 指定 RagFiles 的轉換設定。
`ragFileParsingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#RagFileParsingConfig`)`` 選填。指定 RagFiles 的剖析設定。若未設定此欄位，RAG 將使用預設剖析器。
`maxEmbeddingRequestsPerMin` `integer` 選填。此工作每分鐘可對語料庫上指定的 embedding 模型發出的查詢次數上限。此值僅適用於此工作，不與其他匯入工作共用。請參閱專案的「配額」頁面，在此設定適當的值。若未指定，將使用預設值 1,000 QPM。
`rebuildAnnIndex` `boolean` 重建 ANN 索引，以針對匯入的資料最佳化召回率。僅適用於在 RagManagedDb 上執行且 `retrieval_strategy` 設為 `ANN` 的 RagCorpora。重建時將使用 RagCorpus 上現有的 ANN 設定。若要變更 ANN 設定，請使用 UpdateRagCorpus API。

預設為 false，亦即不會重建索引。
`import_source` `Union type` 匯入來源。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GcsSource`)`` Google Cloud Storage 位置。支援匯入個別檔案以及整個 Google Cloud Storage 目錄。範例格式： - `gs://bucketName/my_directory/objectName/my_file.txt` - `gs://bucketName/my_directory`
`googleDriveSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`)`` Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。
`slackSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#SlackSource`)`` Slack 頻道及其對應的存取 token。
`jiraSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#JiraSource`)`` Jira 查詢及其對應的驗證。
`sharePointSources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#SharePointSources`)`` SharePoint 來源。
互斥欄位清單結束。 `partial_failure_sink` `Union type` 選填。若提供，所有部分失敗都會寫入此接收端。已淘汰。請改用 `import_result_sink`。 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `partialFailureGcsSink
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)``

> [!WARNING]
> This item is deprecated!

要用來寫入部分失敗的 Cloud Storage 路徑。已淘汰。請改用 `importResultGcsSink`。
`partialFailureBigquerySink
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`)``

> [!WARNING]
> This item is deprecated!

要用來寫入部分失敗的 BigQuery 目的地。應為 bigquery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。若資料表不存在，將會以預期的結構描述建立。若資料表已存在，將會驗證結構描述，並將資料加入此現有資料表。已淘汰。請改用 `import_result_bq_sink`。
互斥欄位清單結束。 `import_result_sink` `Union type` 選填。若提供，所有成功匯入的檔案以及所有部分失敗都會寫入此接收端。 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `importResultGcsSink` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 要用來寫入匯入結果的 Cloud Storage 路徑。
`importResultBigquerySink` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`)`` 要用來寫入匯入結果的 BigQuery 目的地。應為 bigquery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。若資料表不存在，將會以預期的結構描述建立。若資料表已存在，將會驗證結構描述，並將資料加入此現有資料表。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "ragFileTransformationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig`) }, "ragFileParsingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#RagFileParsingConfig`) }, "maxEmbeddingRequestsPerMin": integer, "rebuildAnnIndex": boolean, // import_source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GcsSource`) }, "googleDriveSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#GoogleDriveSource`) }, "slackSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#SlackSource`) }, "jiraSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#JiraSource`) }, "sharePointSources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles#SharePointSources`) } // Union type // partial_failure_sink "partialFailureGcsSink": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) }, "partialFailureBigquerySink": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`) } // Union type // import_result_sink "importResultGcsSink": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) }, "importResultBigquerySink": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination`) } // Union type } ``` |

## RagFileParsingConfig

指定 RagFiles 的剖析設定。
欄位 `parser` `Union type` 要用於 RagFiles 的剖析器。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `layoutParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#LayoutParser`)`` 要用於 RagFiles 的 Layout Parser。
`llmParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#LlmParser`)`` 要用於 RagFiles 的 LLM Parser。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // parser "layoutParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#LayoutParser`) }, "llmParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#LlmParser`) } // Union type } ``` |

## LayoutParser

Document AI Layout Parser 設定。
欄位 `processorName` `string` Document AI 處理器或處理器版本的完整資源名稱。處理器的類型必須為 `LAYOUT_PARSER_PROCESSOR`。若指定此欄位，`additionalConfig.parse_as_scanned_pdf` 欄位必須為 false。格式： \* `projects/{projectId}/locations/{location}/processors/{processorId}` \* `projects/{projectId}/locations/{location}/processors/{processorId}/processorVersions/{processor_version_id}`
`maxParsingRequestsPerMin` `integer` 此工作每分鐘可對 Document AI 處理器發出的請求次數上限。請參閱 <https://cloud.google.com/document-ai/quotas> 以及專案的「配額」頁面，在此設定適當的值。若未指定，將使用預設值 120 QPM。

| JSON 表示法 |
|---|
| ``` { "processorName": string, "maxParsingRequestsPerMin": integer } ``` |

## LlmParser

指定 RagFiles 的 LLM 剖析。
欄位 `modelName` `string` 用於剖析的 LLM 模型名稱。格式： \* `projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}`
`maxParsingRequestsPerMin` `integer` 此工作每分鐘可對 LLM 模型發出的請求次數上限。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/quotas> 並考量您的文件大小，在此設定適當的值。若未指定，將使用預設值 5000 QPM。
`customParsingPrompt` `string` 要用於剖析的提示詞。若未指定，將使用預設提示詞。

| JSON 表示法 |
|---|
| ``` { "modelName": string, "maxParsingRequestsPerMin": integer, "customParsingPrompt": string } ``` |