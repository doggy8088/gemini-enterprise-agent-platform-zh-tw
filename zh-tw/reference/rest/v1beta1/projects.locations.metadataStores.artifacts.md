---
title: "REST 資源：projects.locations.metadataStores.artifacts"
original_title: "REST Resource: projects.locations.metadataStores.artifacts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.metadataStores.artifacts

## 資源：Artifact

一般構件的執行個體。
欄位 `name` `string` 僅供輸出。Artifact 的資源名稱。
`displayName` `string` 使用者提供的 Artifact 顯示名稱。最多可有 128 個 Unicode 字元。
`uri` `string` 構件檔案的統一資源識別碼。若沒有實際的構件檔案，可為空。
`etag` `string` 用於執行一致的讀取-修改-寫入更新的 eTag。若未設定，將進行盲目「覆寫」更新。
`labels` `map (key: string, value: string)` 用於組織 Artifact 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。一個 Artifact 最多可關聯 64 個使用者標籤（系統標籤除外）。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Artifact 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact.State`)`` 此 Artifact 的狀態。這是 Artifact 的屬性，不代表或擷取任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。
`schemaTitle` `string` 描述中繼資料的結構描述標題。

結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區內的結構描述。
`schemaVersion` `string` 要在 schemaName 中使用的結構描述版本。

結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區內的結構描述。
`metadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Artifact 的屬性。最上層中繼資料鍵的前後空格將會被修剪。此欄位的大小不應超過 200KB。
`description` `string` Artifact 的說明

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "uri": string, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact.State`), "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

### 狀態

描述 Artifact 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | Artifact 的未指定狀態。 |
| `PENDING` | 供 Agent Platform Pipelines 等系統使用的狀態，表示此 Artifact 所代表的底層資料項目正在建立中。 |
| `LIVE` | 表示 Artifact 應存在，除非系統外部的某些因素將其刪除的狀態。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/create` | 建立與 MetadataStore 關聯的 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/delete` | 刪除 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/get` | 擷取指定的 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/list` | 列出 MetadataStore 中的 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/patch` | 更新已儲存的 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/purge` | 清除 Artifact。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/queryArtifactLineageSubgraph` | 擷取以透過事件邊連接的 Artifact 與執行表示的 Artifact 血緣，並以 LineageSubgraph 形式傳回。 |
