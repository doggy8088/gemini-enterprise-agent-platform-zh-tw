---
title: "方法：projects.locations.indexes.import"
original_title: "Method: projects.locations.indexes.import"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.indexes.import

從外部來源（例如 BigQuery）匯入 Index。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:import`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要匯入資料的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `isCompleteOverwrite` `boolean` 選填。如果為 true，則完全取代現有的索引資料。串流更新索引必須為 true。
`config` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#ConnectorConfig`)`` 必填。從外部來源匯入資料的設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要對 `name` 資源具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.update`

如需詳細資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ConnectorConfig

從外部來源匯入資料的設定。
欄位 `source` `Union type` 要匯入的資料來源。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `bigQuerySourceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#BigQuerySourceConfig`)`` 從 BigQuery 資料表匯入資料的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // source "bigQuerySourceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#BigQuerySourceConfig`) } // Union type } ``` |

## BigQuerySourceConfig

從 BigQuery 資料表匯入資料的設定。
欄位 `tablePath` `string` 必填。包含索引資料的 BigQuery 資料表路徑，格式為 `bq://<projectId>.<datasetId>.<table>`。
`datapointFieldMapping` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#DatapointFieldMapping`)`` 必填。將資料點欄位對應至 BigQuery 資料行名稱的對應關係。

| JSON 表示法 |
|---|
| ``` { "tablePath": string, "datapointFieldMapping": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#DatapointFieldMapping`) } } ``` |

## DatapointFieldMapping

將資料點欄位對應至直欄式資料來源的資料行名稱。
欄位 `idColumn` `string` 必填。包含每個資料點唯一識別碼的資料行。
`embeddingColumn` `string` 必填。包含每個資料點向量嵌入的資料行。
`restricts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#Restrict`)`` 選填。字串值的限制清單。
`numericRestricts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#NumericRestrict`)`` 選填。數值的限制清單。
`metadataColumns[]` `string` 選填。包含要納入索引的中繼資料的資料行清單。

| JSON 表示法 |
|---|
| ``` { "idColumn": string, "embeddingColumn": string, "restricts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#Restrict`) } ], "numericRestricts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#NumericRestrict`) } ], "metadataColumns": [ string ] } ``` |

## Restrict

字串值的限制條件。
欄位 `namespace` `string` 必填。索引中此限制的命名空間。
`allowColumn[]` `string` 選填。包含允許值的資料行。
`denyColumn[]` `string` 選填。包含拒絕值的資料行。

| JSON 表示法 |
|---|
| ``` { "namespace": string, "allowColumn": [ string ], "denyColumn": [ string ] } ``` |

## NumericRestrict

數值的限制條件。
欄位 `namespace` `string` 必填。此限制的命名空間。
`valueColumn` `string` 選填。包含數值的資料行。
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#ValueType`)`` 必填。此限制的數值類型。在命名空間內的所有資料點中必須一致。

| JSON 表示法 |
|---|
| ``` { "namespace": string, "valueColumn": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import#ValueType`) } ``` |

## ValueType

此限制的數值類型。

| 列舉 ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | 不應使用。 |
| `INT` | 代表 64 位元整數。 |
| `FLOAT` | 代表 32 位元浮點數。 |
| `DOUBLE` | 代表 64 位元浮點數。 |
