---
title: "REST 資源：projects.locations.metadataStores.contexts"
original_title: "REST Resource: projects.locations.metadataStores.contexts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts"
lastmod: "2026-06-09T17:56:17+00:00"
---

# REST 資源：projects.locations.metadataStores.contexts

## 資源：Context

一般 Context 的執行個體。
欄位 `name` `string` 不可變更。Context 的資源名稱。
`displayName` `string` 使用者提供的 Context 顯示名稱。最多可達 128 個 Unicode 字元。
`etag` `string` 用於執行一致的讀取-修改-寫入更新的 eTag。若未設定，會發生盲目的「覆寫」更新。
`labels` `map (key: string, value: string)` 用於整理 Context 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 Context 最多可關聯 64 個使用者標籤（不含系統標籤）。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Context 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`parentContexts[]` `string` 僅供輸出。此 Context 的父系 Context 資源名稱清單。一個 Context 最多可有 10 個 parentContexts。
`schemaTitle` `string` 描述中繼資料的結構描述標題。

結構描述標題與版本預期已在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。
`schemaVersion` `string` 要使用的 schemaName 中的結構描述版本。

結構描述標題與版本預期已在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區中的結構描述。
`metadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Context 的屬性。最上層中繼資料鍵的開頭與結尾空格將被修剪。此欄位的大小不應超過 200KB。
`description` `string` Context 的描述

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "parentContexts": [ string ], "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/addContextArtifactsAndExecutions` | 將一組 Artifacts 與 Executions 新增至 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/addContextChildren` | 將一組 Contexts 新增為父系 Context 的子系 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/create` | 建立與 MetadataStore 關聯的 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/delete` | 刪除已儲存的 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/get` | 擷取特定的 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/list` | 列出 MetadataStore 中的 Contexts。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/patch` | 更新已儲存的 Context。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/purge` | 清除 Contexts。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/queryContextLineageSubgraph` | 擷取指定 Context 內的 Artifacts 與 Executions，其透過 Event 邊連接並以 LineageSubgraph 傳回。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/removeContextChildren` | 從父系 Context 移除一組子系 Context。 |
