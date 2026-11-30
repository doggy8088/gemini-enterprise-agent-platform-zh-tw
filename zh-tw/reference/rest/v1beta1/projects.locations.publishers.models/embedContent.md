---
title: "方法：projects.locations.publishers.models.embedContent"
original_title: "Method: projects.locations.publishers.models.embedContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.publishers.models.embedContent

使用多模態輸入嵌入內容。

### 端點

post `https://{service-endpoint}/v1beta1/{model}:embedContent`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`model` `string` 必填。要求提供預測服務的發布者模型名稱。格式： `projects/{project}/locations/{location}/publishers/*/models/*`

### 請求主體

請求主體包含下列結構的資料：
欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。要嵌入的內容。
`title
(deprecated)` `string` 選填。已淘汰：請改用 EmbedContentConfig.title。文字的標題。
`taskType
(deprecated)` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#EmbeddingTaskType`)`` 選填。已淘汰：請改用 EmbedContentConfig.task_type。嵌入的任務類型。
`outputDimensionality
(deprecated)` `integer` 選填。已淘汰：請改用 EmbedContentConfig.output_dimensionality。輸出嵌入的縮減維度。若有設定，輸出嵌入中多餘的值會從末端截斷。
`autoTruncate
(deprecated)` `boolean` 選填。已淘汰：請改用 EmbedContentConfig.auto_truncate。若輸入內容長於最大序列長度，是否靜默截斷。
`embedContentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#EmbedContentConfig`)`` 選填。models.embedContent 請求的設定。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#google.cloud.aiplatform.v1beta1.PredictionService.EmbedContent` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `embedding` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#Embedding`)`` 由輸入內容產生的嵌入。
`usageMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#UsageMetadata`)`` 關於回應的使用量中繼資料。
`truncated` `boolean` 輸入內容在產生嵌入前是否遭到截斷。

| JSON 表示法 |
|---|
| ``` { "embedding": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#Embedding`) }, "usageMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#UsageMetadata`) }, "truncated": boolean } ``` |

### IAM 權限

在 `model` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.predict`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## EmbeddingTaskType

表示嵌入將用於的下游任務。

| 列舉 ||
|---|---|
| `UNSPECIFIED` | 未設定的值，將預設為其他列舉值之一。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼檢索。 |

## EmbedContentConfig

models.embedContent API 的設定。
欄位 `title` `string` 選填。文字的標題。

僅適用於純文字嵌入模型。
`taskType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#EmbeddingTaskType`)`` 選填。嵌入的任務類型。

僅適用於純文字嵌入模型。
`autoTruncate` `boolean` 選填。若輸入內容長於最大序列長度，是否靜默截斷。

僅適用於純文字嵌入模型。
`outputDimensionality` `integer` 選填。輸出嵌入的縮減維度。若有設定，輸出嵌入中多餘的值會從末端截斷。
`documentOcr` `boolean` 選填。是否為文件內容啟用 OCR。
`audioTrackExtraction` `boolean` 選填。是否從影片內容擷取音訊。

| JSON 表示法 |
|---|
| ``` { "title": string, "taskType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#EmbeddingTaskType`), "autoTruncate": boolean, "outputDimensionality": integer, "documentOcr": boolean, "audioTrackExtraction": boolean } ``` |

## Embedding

表示嵌入的浮點數清單。
欄位 `values[]` `number` 嵌入向量值。

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

## UsageMetadata

關於內容生成請求與回應的使用量中繼資料。此訊息提供 token 使用量與其他相關指標的詳細明細。
欄位 `promptTokenCount` `integer` 提示詞中的 token 總數。包括請求中提供的任何文字、圖片或其他媒體。設定 `cachedContent` 時，也包括快取內容中的 token 數量。
`candidatesTokenCount` `integer` 生成候選回應中的 token 總數。
`totalTokenCount` `integer` 整個請求的 token 總數。此為 `promptTokenCount`、`candidatesTokenCount`、`toolUsePromptTokenCount` 與 `thoughtsTokenCount` 的總和。
`toolUsePromptTokenCount` `integer` 僅供輸出。工具執行結果中的 token 數量（若適用），這些結果會作為輸入回傳給模型。
`thoughtsTokenCount` `integer` 僅供輸出。屬於模型生成的「思考」輸出部分的 token 數量（若適用）。
`cachedContentTokenCount` `integer` 僅供輸出。此請求所用快取內容中的 token 數量。
`promptTokensDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`)`` 僅供輸出。提示詞中各模態 token 數量的詳細明細。
`cacheTokensDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`)`` 僅供輸出。快取內容中各模態 token 數量的詳細明細。
`candidatesTokensDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`)`` 僅供輸出。生成候選回應中各模態 token 數量的詳細明細。
`toolUsePromptTokensDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`)`` 僅供輸出。工具執行結果中各模態 token 數量的詳細明細，這些結果會作為輸入回傳給模型。
`trafficType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#TrafficType`)`` 僅供輸出。此請求的流量類型。

| JSON 表示法 |
|---|
| ``` { "promptTokenCount": integer, "candidatesTokenCount": integer, "totalTokenCount": integer, "toolUsePromptTokenCount": integer, "thoughtsTokenCount": integer, "cachedContentTokenCount": integer, "promptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`) } ], "cacheTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`) } ], "candidatesTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`) } ], "toolUsePromptTokensDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModalityTokenCount`) } ], "trafficType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/embedContent#TrafficType`) } ``` |

## TrafficType

處理此請求的流量類型，表示消耗哪種配額。

| 列舉 ||
|---|---|
| `TRAFFIC_TYPE_UNSPECIFIED` | 未指定的請求流量類型。 |
| `ON_DEMAND` | 隨用隨付流量的類型。 |
| `ON_DEMAND_PRIORITY` | 優先隨用隨付流量的類型。 |
| `ON_DEMAND_FLEX` | Flex 流量的類型。 |
| `PROVISIONED_THROUGHPUT` | 佈建輸送量流量的類型。 |