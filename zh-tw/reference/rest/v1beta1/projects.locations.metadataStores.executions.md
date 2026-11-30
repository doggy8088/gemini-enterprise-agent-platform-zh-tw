---
title: "REST 資源：projects.locations.metadataStores.executions"
original_title: "REST Resource: projects.locations.metadataStores.executions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions"
lastmod: "2026-06-09T17:57:29+00:00"
---

# REST 資源：projects.locations.metadataStores.executions

## 資源：Execution

一般執行的執行個體。
欄位 `name` `string` 僅供輸出。Execution 的資源名稱。
`displayName` `string` 使用者提供的 Execution 顯示名稱。最多可有 128 個 Unicode 字元。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution.State`)`` Execution 的狀態。這是 Execution 的屬性，不代表或擷取任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。
`etag` `string` 用於執行一致的讀取-修改-寫入更新的 eTag。若未設定，將進行盲目「覆寫」更新。
`labels` `map (key: string, value: string)` 用於組織 Execution 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。一個 Execution 最多可關聯 64 個使用者標籤（系統標籤除外）。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Execution 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`schemaTitle` `string` 描述中繼資料的結構描述標題。

結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區內的結構描述。
`schemaVersion` `string` 要在 `schemaTitle` 中使用的結構描述版本。

結構描述標題與版本預期會在先前的 Create Schema 呼叫中註冊。兩者會一起用作唯一識別碼，以識別本機中繼資料存放區內的結構描述。
`metadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` Execution 的屬性。最上層中繼資料鍵的前後空格將會被修剪。此欄位的大小不應超過 200KB。
`description` `string` Execution 的說明

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution.State`), "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "schemaTitle": string, "schemaVersion": string, "metadata": { object }, "description": string } ``` |

### 狀態

描述 Execution 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | Execution 的未指定狀態。 |
| `NEW` | Execution 為新建。 |
| `RUNNING` | Execution 正在執行。 |
| `COMPLETE` | Execution 已完成執行。 |
| `FAILED` | Execution 已失敗。 |
| `CACHED` | Execution 透過快取命中完成。 |
| `CANCELLED` | Execution 已取消。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/addExecutionEvents` | 將事件新增至指定的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/create` | 建立與 MetadataStore 關聯的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/delete` | 刪除 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/get` | 擷取指定的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/list` | 列出 MetadataStore 中的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/patch` | 更新已儲存的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/purge` | 清除 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/queryExecutionInputsAndOutputs` | 取得此 Execution 的輸入與輸出 Artifact 集合，以 LineageSubgraph 形式表示，其中也包含 Execution 與連接事件。 |
