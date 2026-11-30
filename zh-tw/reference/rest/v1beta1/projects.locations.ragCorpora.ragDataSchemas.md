---
title: "REST 資源：projects.locations.ragCorpora.ragDataSchemas"
original_title: "REST Resource: projects.locations.ragCorpora.ragDataSchemas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas"
lastmod: "2026-06-09T17:57:29+00:00"
---

# REST 資源：projects.locations.ragCorpora.ragDataSchemas

## 資源：RagDataSchema

使用者指定中繼資料的結構描述。
欄位 `name` `string` 識別碼。資料結構描述的資源名稱，形式如下： `projects/{projectNumber}/locations/{location}/ragCorpora/{ragCorpus}/ragDataSchemas/{ragDataSchema}`，其中 {ragDataSchema} 部分應與下方的 `key` 欄位相同。
`key` `string` 必填。此資料結構描述的鍵。此鍵應與使用者指定中繼資料的鍵相符，且在語料庫內唯一。此值長度上限為 63 個字元，有效字元為 /\[a-z\]\[0-9\]-/。第一個字元必須是字母，最後一個字元可以是字母或數字。
`schemaDetails` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagMetadataSchemaDetails`)`` 對應至該鍵的結構描述詳細資料。

| JSON 表示法 |
|---|
| ``` { "name": string, "key": string, "schemaDetails": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagMetadataSchemaDetails`) } } ``` |

## RagMetadataSchemaDetails

資料結構描述詳細資料指出對應至使用者指定中繼資料之鍵的資料類型與資料結構。
欄位 `listConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#ListConfig`)`` List 資料類型的設定。
`type` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#DataType`)`` 中繼資料的類型。
`granularity` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#Granularity`)`` 與此 RagMetadataSchema 相關聯的粒度。
`searchStrategy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#SearchStrategy`)`` 此 `key` 之中繼資料值的搜尋策略。

| JSON 表示法 |
|---|
| ``` { "listConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#ListConfig`) }, "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#DataType`), "granularity": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#Granularity`), "searchStrategy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#SearchStrategy`) } } ``` |

## DataType

中繼資料的資料類型。

| 列舉 ||
|---|---|
| `DATA_TYPE_UNSPECIFIED` | 未指定的類型。 |
| `INTEGER` | 整數類型。 |
| `FLOAT` | 浮點數類型。 |
| `STRING` | 字串類型。 |
| `DATETIME` | 支援的格式： %Y-%m-%dT%H:%M:%E\*S%E\*z (absl::RFC3339_full) %Y-%m-%dT%H:%M:%E\*S %Y-%m-%dT%H:%M%E\*z %Y-%m-%dT%H:%M %Y-%m-%dT%H%E\*z %Y-%m-%dT%H %Y-%m-%d%E\*z %Y-%m-%d %Y-%m %Y |
| `BOOLEAN` | 布林值類型。 |
| `LIST` | 清單類型。- 清單中的每個元素必須具有完全相同的資料結構描述；否則即為無效的引數。- 元素不能是另一個清單（不允許清單中的清單）。 |

## ListConfig

List 資料類型的設定。
欄位 `valueSchema` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagMetadataSchemaDetails`)`` 清單中值的資料類型。

| JSON 表示法 |
|---|
| ``` { "valueSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#RagMetadataSchemaDetails`) } } ``` |

## Granularity

此 DataSchema 之下中繼資料的粒度。

| 列舉 ||
|---|---|
| `GRANULARITY_UNSPECIFIED` | 未指定的粒度。 |
| `GRANULARITY_FILE_LEVEL` | RagFile 層級的粒度。 |

## SearchStrategy

此 `key` 之中繼資料值的搜尋策略。
欄位 `searchStrategyType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#SearchStrategyType`)`` 要套用於中繼資料鍵的搜尋策略類型。

| JSON 表示法 |
|---|
| ``` { "searchStrategyType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas#SearchStrategyType`) } ``` |

## SearchStrategyType

要套用於中繼資料鍵的搜尋策略類型。

| 列舉 ||
|---|---|
| `SEARCH_STRATEGY_TYPE_UNSPECIFIED` | 未指定的搜尋策略類型。 |
| `NO_SEARCH` | 上述 `key` 的中繼資料值將無法搜尋。 |
| `EXACT_SEARCH` | 使用 `key` 搜尋時，值必須與已擷取的中繼資料值完全相符。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/batchCreate` | 批次建立一個或多個 RagDataSchemas |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/batchDelete` | 批次刪除一個或多個 RagDataSchemas |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/create` | 建立 RagDataSchema。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/delete` | 刪除 RagDataSchema。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/get` | 取得 RagDataSchema。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/list` | 列出某個位置中的 RagDataSchemas。 |