---
title: "資源：RagMetadata"
original_title: "Resource: RagMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：RagMetadata

使用者提供給 RagFile 的中繼資料。
欄位 `name` `string` 識別碼。 RagMetadata 的資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}/ragMetadata/{ragMetadata}`
`userSpecifiedMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#UserSpecifiedMetadata`)`` 使用者提供的中繼資料。

| JSON 表示法 |
|---|
| ``` { "name": string, "userSpecifiedMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#UserSpecifiedMetadata`) } } ``` |

## UserSpecifiedMetadata

使用者提供的中繼資料。
欄位 `key` `string` 必填。 中繼資料的鍵。必須透過 CreateRagDataSchema 為鍵設定類型。
`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataValue`)`` 中繼資料的值。該值必須能依據資料結構描述轉換為對應的類型。

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataValue`) } } ``` |

## MetadataValue

中繼資料的值，包含資料結構描述中所有可用的類型。
欄位 `value` `Union type` 中繼資料的值。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `intValue` `string (https://developers.google.com/discovery/v1/type-format format)` int 類型中繼資料的值。
`floatValue` `number` float 類型中繼資料的值。
`strValue` `string` 字串類型中繼資料的值。
`datetimeValue` `string` 日期時間類型中繼資料的值。
`boolValue` `boolean` 布林值類型中繼資料的值。
`listValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataList`)`` 清單類型中繼資料的值。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // value "intValue": string, "floatValue": number, "strValue": string, "datetimeValue": string, "boolValue": boolean, "listValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataList`) } // Union type } ``` |

## MetadataList

中繼資料中的清單表示法。
欄位 `values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataValue`)`` `LIST` 資料類型中繼資料的值。

| JSON 表示法 |
|---|
| ``` { "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#MetadataValue`) } ] } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/batchCreate` | 批次建立一或多個 RagMetadata |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/batchDelete` | 批次刪除一或多個 RagMetadata。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/create` | 建立 RagMetadata。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/delete` | 刪除 RagMetadata。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/get` | 取得 RagMetadata。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/list` | 列出 RagFile 中的 RagMetadata。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/patch` | 更新 RagMetadata。 |