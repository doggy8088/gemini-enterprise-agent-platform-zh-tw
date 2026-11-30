---
title: "REST 資源：projects.locations.metadataStores.metadataSchemas"
original_title: "REST Resource: projects.locations.metadataStores.metadataSchemas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas"
lastmod: "2026-06-09T17:56:17+00:00"
---

# REST 資源：projects.locations.metadataStores.metadataSchemas

## 資源：MetadataSchema

一般 MetadataSchema 的執行個體。
欄位 `name` `string` 僅供輸出。MetadataSchema 的資源名稱。
`schemaVersion` `string` MetadataSchema 的版本。版本的格式必須符合下列正規表示式：`^[0-9]+[.][0-9]+[.][0-9]+$`，如此便可排序／比較不同版本。範例：1.0.0、1.0.1 等。
`schema` `string` 必填。MetadataSchema 的原始 YAML 字串表示法。\[MetadataSchema.version\] 與 \[MetadataSchema.schema\] 中 `title` 所給的結構描述名稱之組合，在 MetadataStore 內必須是唯一的。

此結構描述定義為 OpenAPI 3.0.2 [MetadataSchema 物件](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schemaObject)
`schemaType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchemaType`)`` MetadataSchema 的類型。這是一個屬性，用於識別哪些中繼資料類型會使用此 MetadataSchema。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 MetadataSchema 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`description` `string` 中繼資料結構描述的說明

| JSON 表示法 |
|---|
| ``` { "name": string, "schemaVersion": string, "schema": string, "schemaType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchemaType`), "createTime": string, "description": string } ``` |

## MetadataSchemaType

描述 MetadataSchema 的類型。

| 列舉 ||
|---|---|
| `METADATA_SCHEMA_TYPE_UNSPECIFIED` | MetadataSchema 的未指定類型。 |
| `ARTIFACT_TYPE` | 表示 MetadataSchema 將由 Artifact 使用的類型。 |
| `EXECUTION_TYPE` | 表示 MetadataSchema 將由 Execution 使用的類型。 |
| `CONTEXT_TYPE` | 表示 MetadataSchema 將由 Context 使用的狀態。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/create` | 建立 MetadataSchema。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/get` | 擷取指定的 MetadataSchema。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/list` | 列出 MetadataSchema。 |
