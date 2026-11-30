---
title: "RetrieveProfilesResponse"
original_title: "RetrieveProfilesResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveProfilesResponse"
lastmod: "2026-07-31T18:03:29+00:00"
---

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieveProfiles#google.cloud.aiplatform.v1beta1.MemoryBankService.RetrieveProfiles` 的回應訊息。
欄位 `profiles` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveProfilesResponse#MemoryProfile`))`` 已擷取的結構化設定檔，符合所請求範圍下的結構描述。鍵為設定檔所連結之結構描述的 ID，對應於 `SchemaConfig` 內、`StructuredMemoryCustomizationConfig` 之下所定義的 `schemaId`。

| JSON 表示法 |
|---|
| ``` { "profiles": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RetrieveProfilesResponse#MemoryProfile`) }, ... } } ``` |

## MemoryProfile

一段記憶設定檔。
欄位 `schemaId` `string` 表示結構描述的 ID。此 ID 對應於 `SchemaConfig` 內、`StructuredMemoryCustomizationConfig` 之下所定義的 `schemaId`。
`profile` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 表示設定檔資料。

| JSON 表示法 |
|---|
| ``` { "schemaId": string, "profile": { object } } ``` |
