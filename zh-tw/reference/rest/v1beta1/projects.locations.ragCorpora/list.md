---
title: "方法：projects.locations.ragCorpora.list"
original_title: "Method: projects.locations.ragCorpora.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.ragCorpora.list

列出 Location 中的 RagCorpora。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/ragCorpora`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints).

### 路徑參數

`parent` `string` 必填。 要從中列出 RagCorpora 的 Location 資源名稱。格式： `projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 選填。 標準清單頁面大小。最大值為 100。若未指定，將使用預設值 100。
`pageToken` `string` 選填。 標準清單頁面 token。通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagCorpora` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list#body.ListRagCorporaResponse.FIELDS.next_page_token` 取得。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagCorpora` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `ragCorpora[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagCorpus`)`` 所請求頁面中的 RagCorpora 清單。
`nextPageToken` `string` 用於擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list#body.QUERY_PARAMETERS.page_token` 以取得該頁面。

| JSON 表示法 |
|---|
| ``` { "ragCorpora": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#RagCorpus`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。