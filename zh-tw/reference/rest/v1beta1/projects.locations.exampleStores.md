---
title: "REST 資源：projects.locations.exampleStores"
original_title: "REST Resource: projects.locations.exampleStores"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores"
lastmod: "2026-06-09T17:56:40+00:00"
---

# REST 資源：projects.locations.exampleStores

## 資源：ExampleStore

代表用於管理與擷取範例的可執行服務。
欄位 `name` `string` 識別碼。ExampleStore 的資源名稱。此為唯一識別碼。格式：projects/{project}/locations/{location}/exampleStores/{exampleStore}
`displayName` `string` 必填。ExampleStore 的顯示名稱。
`description` `string` 選填。ExampleStore 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ExampleStore 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ExampleStore 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`exampleStoreConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores#ExampleStoreConfig`)`` 必填。Example Store 設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "exampleStoreConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores#ExampleStoreConfig`) } } ``` |

## ExampleStoreConfig

Example Store 的設定。
欄位 `vertexEmbeddingModel` `string` 必填。要用於向量嵌入的嵌入模型。不可變更。支援的模型：\* "text-embedding-005" \* "text-multilingual-embedding-002"

| JSON 表示法 |
|---|
| ``` { "vertexEmbeddingModel": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/create` | 建立 ExampleStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/delete` | 刪除 ExampleStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/fetchExamples` | 從 Example Store 取得範例。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/get` | 取得 ExampleStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/list` | 列出某個位置中的 ExampleStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/patch` | 更新 ExampleStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/removeExamples` | 從 Example Store 移除範例。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/searchExamples` | 依指定選取條件搜尋相似的範例。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/upsertExamples` | 在 Example Store 中建立或更新範例。 |
