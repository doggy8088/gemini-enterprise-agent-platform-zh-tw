---
title: "REST 資源：projects.locations.metadataStores"
original_title: "REST Resource: projects.locations.metadataStores"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores"
lastmod: "2026-06-09T17:57:11+00:00"
---

# REST 資源：projects.locations.metadataStores

## 資源：MetadataStore

MetadataStore 的執行個體。包含一組可查詢的中繼資料。
欄位 `name` `string` 僅供輸出。MetadataStore 執行個體的資源名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 MetadataStore 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 MetadataStore 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` MetadataStore 的客戶自管加密金鑰規格。若設定此項目，此 MetadataStore 及其所有子資源都將使用此金鑰保護。
`description` `string` MetadataStore 的說明。
`state` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores#MetadataStoreState`)`` 僅供輸出。MetadataStore 的狀態資訊。
`dataplexConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores#DataplexConfig`)`` 選填。Dataplex 整合設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "description": string, "state": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores#MetadataStoreState`) }, "dataplexConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores#DataplexConfig`) } } ``` |

## MetadataStoreState

代表 MetadataStore 的狀態資訊。
欄位 `diskUtilizationBytes` `string (https://developers.google.com/discovery/v1/type-format format)` MetadataStore 的磁碟使用量（以位元組計）。

| JSON 表示法 |
|---|
| ``` { "diskUtilizationBytes": string } ``` |

## DataplexConfig

代表 Dataplex 整合設定。
欄位 `enabledPipelinesLineage` `boolean` 選填。是否已為 Vertex Pipelines 啟用資料血緣同步。

| JSON 表示法 |
|---|
| ``` { "enabledPipelinesLineage": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores/create` | 初始化 MetadataStore，包括資源配置。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores/delete` | 刪除單一 MetadataStore 及其所有子資源（構件、執行與情境）。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores/get` | 擷取指定的 MetadataStore。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores/list` | 列出某個位置中的 MetadataStore。 |
