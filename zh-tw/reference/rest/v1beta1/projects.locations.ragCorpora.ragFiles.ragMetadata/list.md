---
title: "方法：projects.locations.ragCorpora.ragFiles.ragMetadata.list"
original_title: "Method: projects.locations.ragCorpora.ragFiles.ragMetadata.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.ragCorpora.ragFiles.ragMetadata.list

列出 RagFile 中的 RagMetadata。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/ragMetadata`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`parent` `string` 必填。 要列出 RagMetadata 的 RagFile 資源名稱。格式： `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}`

### 查詢參數

`pageSize` `integer` 選填。 標準清單頁面大小。最大值為 100。若未指定，將使用預設值 100。
`pageToken` `string` 選填。 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagMetadata` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list#body.ListRagMetadataResponse.FIELDS.next_page_token` 取得。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagMetadata` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `ragMetadata[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata`)`` 所請求頁面中的 RagMetadata 清單。
`nextPageToken` `string` 用來擷取下一頁結果的 token。將其傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "ragMetadata": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragFiles.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
