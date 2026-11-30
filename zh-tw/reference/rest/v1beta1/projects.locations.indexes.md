---
title: "REST 資源：projects.locations.indexes"
original_title: "REST Resource: projects.locations.indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes"
lastmod: "2026-06-09T17:56:40+00:00"
---

# REST 資源：projects.locations.indexes

## 資源：Index

一種資料庫項目的集合表示法，其組織方式可讓近似最近鄰（亦稱 ANN）演算法進行搜尋。
欄位 `name` `string` 僅供輸出。Index 的資源名稱。
`displayName` `string` 必填。Index 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` Index 的說明。
`metadataSchemaUri` `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述這個 Index 的其他資訊，且是該 Index 特有的。若 Index 沒有任何其他資訊，則不會設定。結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的不同，包括 URI 配置。輸出 URI 會指向使用者僅有讀取存取權的位置。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 關於 Index 的其他資訊；中繼資料的結構定義可在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index.FIELDS.metadata_schema_uri` 中找到。
`deployedIndexes[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#DeployedIndexRef`)`` 僅供輸出。指向由此 Index 建立的 DeployedIndexes 的指標。僅有在 Index 的所有 DeployedIndexes 都已先取消部署後，才能刪除該 Index。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，將執行盲目的 "overwrite" 更新。
`labels` `map (key: string, value: string)` 用於組織 Indexes 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Index 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Index 最近一次更新的時間戳記。這也包括對 Index 內容的任何更新。請注意，在此 Index 上執行的作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata#FIELDS.update_time` 可能會比此時間戳記的值稍晚，但這並不表示其結果尚未反映在 Index 中。任何在 Index 上已成功完成的作業結果都會反映在其中。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`indexStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#IndexStats`)`` 僅供輸出。索引資源的統計資料。
`indexUpdateMethod` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#IndexUpdateMethod`)`` 不可變更。此 Index 要使用的更新方法。若未設定，預設會使用 BATCH_UPDATE。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 不可變更。Index 的客戶自管加密金鑰規格。若設定此項目，此 Index 及其所有子資源都將由此金鑰保護。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "metadataSchemaUri": string, "metadata": value, "deployedIndexes": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#DeployedIndexRef`) } ], "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "indexStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#IndexStats`) }, "indexUpdateMethod": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#IndexUpdateMethod`), "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## DeployedIndexRef

指向 DeployedIndex。
欄位 `indexEndpoint` `string` 不可變更。IndexEndpoint 的資源名稱。
`deployedIndexId` `string` 不可變更。上述 IndexEndpoint 中 DeployedIndex 的 ID。
`displayName` `string` 僅供輸出。DeployedIndex 的顯示名稱。

| JSON 表示法 |
|---|
| ``` { "indexEndpoint": string, "deployedIndexId": string, "displayName": string } ``` |

## IndexStats

Index 的統計資料。
欄位 `vectorsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。Index 中密集向量的數量。
`sparseVectorsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。Index 中稀疏向量的數量。
`shardsCount` `integer` 僅供輸出。Index 中的分片數量。

| JSON 表示法 |
|---|
| ``` { "vectorsCount": string, "sparseVectorsCount": string, "shardsCount": integer } ``` |

## IndexUpdateMethod

Index 的更新方法。

| Enums ||
|---|---|
| `INDEX_UPDATE_METHOD_UNSPECIFIED` | 不應使用。 |
| `BATCH_UPDATE` | BatchUpdate：使用者可以呼叫 indexes.patch，搭配 Cloud Storage 上 Datapoints 的檔案進行更新。 |
| `STREAM_UPDATE` | StreamUpdate：使用者可以呼叫 indexes.upsertDatapoints/DeleteDatapoints 來更新 Index，更新將近乎即時地套用至對應的 DeployedIndexes。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/create` | 建立 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/delete` | 刪除 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/get` | 取得 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/import` | 從外部來源匯入 Index（例如 BigQuery）。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/list` | 列出 Location 中的 Indexes。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/patch` | 更新 Index。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/removeDatapoints` | 從 Index 移除 Datapoints。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/upsertDatapoints` | 將 Datapoints 新增／更新至 Index。 |
