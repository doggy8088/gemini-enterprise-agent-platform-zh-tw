---
title: "方法：media.upload"
original_title: "Method: media.upload"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：media.upload

將檔案上傳至 RagCorpus。

### 端點

- 上傳 URI，適用於媒體上傳請求：  
post `https://{service-endpoint}/upload/v1beta1/{parent}/ragFiles:upload`
- 中繼資料 URI，適用於僅含中繼資料的請求：  
post `https://{service-endpoint}/v1beta1/{parent}/ragFiles:upload` 其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`parent` `string` 必填。要上傳檔案的 RagCorpus 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `ragFile` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`)`` 必填。要上傳的 RagFile。
`uploadRagFileConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#UploadRagFileConfig`)`` 必填。要上傳至 RagCorpus 的 RagFiles 的設定。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#google.cloud.aiplatform.v1beta1.VertexRagDataService.UploadRagFile`.

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload#google.cloud.aiplatform.v1beta1.VertexRagDataService.UploadRagFile` 的回應訊息。

若成功，回應主體包含具有以下結構的資料：
欄位 `result` `Union type` 上傳的結果。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`ragFile` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`)`` 已上傳至 RagCorpus 的 RagFile。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 處理 RagFile 時發生的錯誤。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // result "ragFile": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles#RagFile`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } // Union type } ``` |

### IAM 權限

需要在 `parent` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragFiles.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## UploadRagFileConfig

上傳 RagFile 的設定。
欄位 `ragFileChunkingConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileChunkingConfig`)``

> [!WARNING]
> This item is deprecated!

指定上傳 RagFile 後區塊的大小與重疊範圍。
欄位 `ragFileTransformationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileTransformationConfig`)`` 指定 RagFiles 的轉換設定。
`ragFileMetadataConfig
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig`)``

> [!WARNING]
> This item is deprecated!

選填。指定 RagFiles 的中繼資料設定。包括中繼資料結構描述與中繼資料的路徑。或者，也可以提供內嵌的中繼資料結構描述與中繼資料。已棄用：未使用。
`ragFileParsingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig`)`` 選填。指定 RagFiles 的剖析設定。若未設定此欄位，RAG 將使用預設剖析器。

| JSON 表示法 |
|---|
| ``` { "ragFileChunkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileChunkingConfig`) }, "ragFileTransformationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileTransformationConfig`) }, "ragFileMetadataConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileMetadataConfig`) }, "ragFileParsingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig`) } } ``` |