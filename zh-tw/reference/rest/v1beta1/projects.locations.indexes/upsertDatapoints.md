---
title: "方法：projects.locations.indexes.upsertDatapoints"
original_title: "Method: projects.locations.indexes.upsertDatapoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.indexes.upsertDatapoints

將資料點新增至 Index 或更新 Index 中的資料點。

### 端點

post `https://{service-endpoint}/v1beta1/{index}:upsertDatapoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`index` `string` 必填。要更新的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `datapoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#IndexDatapoint`)`` 要建立或更新的資料點清單。
`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。更新遮罩用於指定要覆寫資料點中哪些欄位。updateMask 中指定的欄位是相對於 datapoints 內每個 IndexDatapoint 的欄位，而非整個請求。

可更新的欄位：

- 使用 `all_restricts` 可同時更新 restricts 與 numericRestricts。

這是以逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `index` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.indexes.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## IndexDatapoint

Index 的資料點。
欄位 `datapointId` `string` 必填。資料點的唯一識別碼。
`featureVector[]` `number` 必填。密集索引用的特徵嵌入向量。數字陣列，長度為 \[NearestNeighborSearchConfig.dimensions\]。
`sparseEmbedding` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#SparseEmbedding`)`` 選填。稀疏索引用的特徵嵌入向量。
`restricts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#Restriction`)`` 選填。資料點的 Restrict 清單，用於執行「受限搜尋」，以布林規則篩選資料庫中符合比對資格的子集。此處使用類別 token。請參閱：<https://cloud.google.com/vertex-ai/docs/matching-engine/filtering>
`numericRestricts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#NumericRestriction`)`` 選填。資料點的 Restrict 清單，用於執行「受限搜尋」，以布林規則篩選資料庫中符合比對資格的子集。此處使用數值比較。
`crowdingTag` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#CrowdingTag`)`` 選填。資料點的 CrowdingTag，查詢時可設定每個群聚要傳回的鄰近資料點數量。
`embeddingMetadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。資料點額外中繼資料的鍵值對應。

| JSON 表示法 |
|---|
| ``` { "datapointId": string, "featureVector": [ number ], "sparseEmbedding": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#SparseEmbedding`) }, "restricts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#Restriction`) } ], "numericRestricts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#NumericRestriction`) } ], "crowdingTag": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#CrowdingTag`) }, "embeddingMetadata": { object } } ``` |

## SparseEmbedding

稀疏索引用的特徵嵌入向量。數字陣列，其值位於指定的維度中。
欄位 `values[]` `number` 必填。稀疏向量的嵌入值清單。
`dimensions[]` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。稀疏向量嵌入值的索引清單。

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "dimensions": [ string ] } ``` |

## Restriction

資料點的 Restriction，描述其來自數個屬性類別（命名空間）的屬性（token）。
欄位 `namespace` `string` 此限制的命名空間。例如：color。
`allowList[]` `string` 此命名空間中允許的屬性。例如：'red'
`denyList[]` `string` 此命名空間中拒絕的屬性。例如：'blue'

| JSON 表示法 |
|---|
| ``` { "namespace": string, "allowList": [ string ], "denyList": [ string ] } ``` |

## NumericRestriction

此欄位可讓限制以數值比較而非類別 token 為依據。
欄位 `namespace` `string` 此限制的命名空間。例如：cost。
`op` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#Operator`)`` 查詢時必須指定，資料點則不得指定。
`Value` `Union type` Value 的型別必須與具有相同命名空間名稱的所有資料點一致。此點會在執行階段驗證。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`valueInt` `string (https://developers.google.com/discovery/v1/type-format format)` 代表 64 位元整數。
`valueFloat` `number` 代表 32 位元浮點數。
`valueDouble` `number` 代表 64 位元浮點數。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "namespace": string, "op": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints#Operator`), // Value "valueInt": string, "valueFloat": number, "valueDouble": number // Union type } ``` |

## Operator

要使用的比較運算子。僅應為查詢指定；為資料點指定此運算子是錯誤的。

Operator 相對於查詢值欄位為 true 的資料點將列入允許清單。

| Enums ||
|---|---|
| `OPERATOR_UNSPECIFIED` | 列舉的預設值。 |
| `LESS` | 僅當資料點的值 \< 查詢值時，資料點才符合資格。 |
| `LESS_EQUAL` | 僅當資料點的值 \<= 查詢值時，資料點才符合資格。 |
| `EQUAL` | 僅當資料點的值 == 查詢值時，資料點才符合資格。 |
| `GREATER_EQUAL` | 僅當資料點的值 \>= 查詢值時，資料點才符合資格。 |
| `GREATER` | 僅當資料點的值 \> 查詢值時，資料點才符合資格。 |
| `NOT_EQUAL` | 僅當資料點的值 != 查詢值時，資料點才符合資格。 |

## CrowdingTag

群聚標籤是對最近鄰搜尋產生的鄰近清單所加的限制，要求傳回的 k 個鄰近資料點中，具有相同 crowdingAttribute 值的資料點不得超過某個值 k'。
欄位 `crowdingAttribute` `string` 用於群聚的屬性值。每個群聚屬性值要傳回的鄰近資料點數量上限（perCrowdingAttributeNumNeighbors）是依每次查詢設定。若 perCrowdingAttributeNumNeighbors 大於某次查詢要傳回的鄰近資料點總數，則會忽略此欄位。

| JSON 表示法 |
|---|
| ``` { "crowdingAttribute": string } ``` |
